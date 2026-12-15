"""Push-to-talk to Claude Code from inside VR.

Hold F24 (the button box PTT key) and speak; release to send.
Speech is transcribed locally with faster-whisper, sent to a headless
Claude Code session (`claude -p --resume`), and the reply is read out
with the Windows built-in voice.

Say "new session" on its own to start a fresh conversation.
Press PTT while it is talking to cut the speech off.

Runs on Windows. See docs/voice.md for setup.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import threading
import time
import winsound
from pathlib import Path

import keyboard
import numpy as np
import sounddevice as sd
from faster_whisper import WhisperModel

# --- settings ---------------------------------------------------------------

PTT_KEY = "f24"
MIC_DEVICE = None            # None = Windows default mic; or part of the device name, e.g. "Headset"
WHISPER_MODEL = "small.en"   # "base.en" is faster, "medium.en" more accurate
SAMPLE_RATE = 16000
MIN_SECONDS = 0.4            # ignore accidental taps

HERE = Path(__file__).resolve().parent
WORKDIR = HERE / "assistant"                 # Claude runs here; holds CLAUDE.md
STATE_FILE = HERE / ".session_id"
DOCS = Path.home() / "Documents"
EXTRA_DIRS = [                               # folders Claude may edit without asking
    DOCS / "iRacing",
    # DOCS / "SimHub",                       # add more as needed
]

SYSTEM_PROMPT = (
    "The user is in VR, sim racing, and talks to you by voice. Your reply is "
    "read aloud by text-to-speech, so answer in one or two short plain "
    "sentences: no markdown, lists, code or file paths unless asked. "
    "Back up any file before you change it."
)

CLAUDE_TIMEOUT = 300  # seconds

DEFAULT_VOCAB = "iRacing, SimHub, OpenKneeboard, Crew Chief, Simagic"

def whisper_prompt() -> str:
    """Names Whisper should spell right, from the 'Vocabulary:' line in CLAUDE.md.

    Read on every transcription, so edits to CLAUDE.md apply without a restart.
    """
    vocab = DEFAULT_VOCAB
    try:
        for line in (WORKDIR / "CLAUDE.md").read_text(encoding="utf-8").splitlines():
            if line.lower().startswith("vocabulary:"):
                vocab = line.split(":", 1)[1].strip() or vocab
                break
    except OSError:
        pass
    return f"Sim racing settings. Terms: {vocab}."

# --- sounds -----------------------------------------------------------------

def beep(kind: str) -> None:
    tones = {"start": [(880, 60)], "stop": [(660, 60)],
             "busy": [(300, 120)], "error": [(300, 150), (250, 250)],
             "new": [(660, 60), (880, 60), (1100, 80)]}
    for freq, ms in tones[kind]:
        winsound.Beep(freq, ms)

# --- speech out -------------------------------------------------------------

_speaker: subprocess.Popen | None = None

def speak(text: str) -> None:
    global _speaker
    stop_speaking()
    ps = ("Add-Type -AssemblyName System.Speech;"
          "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer;"
          "$s.Speak([Console]::In.ReadToEnd())")
    _speaker = subprocess.Popen(
        ["powershell", "-NoProfile", "-Command", ps],
        stdin=subprocess.PIPE, text=True,
        creationflags=subprocess.CREATE_NO_WINDOW)
    _speaker.stdin.write(text)
    _speaker.stdin.close()

def stop_speaking() -> None:
    global _speaker
    if _speaker and _speaker.poll() is None:
        _speaker.kill()
    _speaker = None

# --- Claude -----------------------------------------------------------------

CLAUDE = shutil.which("claude")

def load_session() -> str | None:
    return STATE_FILE.read_text().strip() if STATE_FILE.exists() else None

def save_session(session_id: str | None) -> None:
    if session_id:
        STATE_FILE.write_text(session_id)
    elif STATE_FILE.exists():
        STATE_FILE.unlink()

def ask_claude(prompt: str) -> str:
    cmd = [CLAUDE, "-p", prompt,
           "--output-format", "json",
           "--permission-mode", "acceptEdits",
           "--permission-prompts", "none",
           "--append-system-prompt", SYSTEM_PROMPT]
    for d in EXTRA_DIRS:
        if d.exists():
            cmd += ["--add-dir", str(d)]
    session = load_session()
    if session:
        cmd += ["--resume", session]

    proc = subprocess.run(cmd, cwd=WORKDIR, capture_output=True, text=True,
                          timeout=CLAUDE_TIMEOUT, encoding="utf-8",
                          creationflags=subprocess.CREATE_NO_WINDOW)
    try:
        out = json.loads(proc.stdout)
    except json.JSONDecodeError:
        log(f"claude failed ({proc.returncode}): {proc.stderr.strip()[:500]}")
        if session:  # a stale session id is the usual cause; start fresh next time
            save_session(None)
        return "Sorry, Claude didn't answer. Try again."
    save_session(out.get("session_id"))
    return (out.get("result") or "Done.").strip()

# --- recording --------------------------------------------------------------

class Recorder:
    def __init__(self) -> None:
        self.frames: list[np.ndarray] = []
        self.stream: sd.InputStream | None = None

    def start(self) -> None:
        self.frames = []
        self.stream = sd.InputStream(samplerate=SAMPLE_RATE, channels=1,
                                     dtype="float32", device=MIC_DEVICE,
                                     callback=lambda d, *_: self.frames.append(d.copy()))
        self.stream.start()

    def stop(self) -> np.ndarray:
        if self.stream:
            self.stream.stop()
            self.stream.close()
            self.stream = None
        return np.concatenate(self.frames)[:, 0] if self.frames else np.zeros(0, "float32")

# --- main loop --------------------------------------------------------------

def log(msg: str) -> None:
    print(time.strftime("%H:%M:%S"), msg, flush=True)

class PushToTalk:
    def __init__(self, model: WhisperModel) -> None:
        self.model = model
        self.rec = Recorder()
        self.recording = False
        self.busy = threading.Lock()

    def on_press(self, _event) -> None:
        if self.recording:          # key repeat while held
            return
        stop_speaking()
        if self.busy.locked():
            beep("busy")
            return
        self.recording = True
        beep("start")
        self.rec.start()

    def on_release(self, _event) -> None:
        if not self.recording:
            return
        self.recording = False
        audio = self.rec.stop()
        beep("stop")
        if len(audio) < MIN_SECONDS * SAMPLE_RATE:
            return
        threading.Thread(target=self.handle, args=(audio,), daemon=True).start()

    def handle(self, audio: np.ndarray) -> None:
        with self.busy:
            try:
                segments, _ = self.model.transcribe(audio, language="en", vad_filter=True,
                                                      initial_prompt=whisper_prompt())
                text = " ".join(s.text for s in segments).strip()
                log(f"you: {text!r}")
                if not text:
                    return
                if text.lower().strip(" .!") == "new session":
                    save_session(None)
                    beep("new")
                    return
                reply = ask_claude(text)
                log(f"claude: {reply}")
                speak(reply)
            except Exception as exc:  # keep running whatever happens
                log(f"error: {exc!r}")
                beep("error")

def load_model() -> WhisperModel:
    try:
        return WhisperModel(WHISPER_MODEL, device="cuda", compute_type="float16")
    except Exception:
        log("CUDA not available, using CPU")
        return WhisperModel(WHISPER_MODEL, device="cpu", compute_type="int8")

def main() -> None:
    if not CLAUDE:
        sys.exit("claude not found on PATH; install Claude Code for Windows first")
    WORKDIR.mkdir(exist_ok=True)
    log(f"loading whisper {WHISPER_MODEL}...")
    ptt = PushToTalk(load_model())
    keyboard.on_press_key(PTT_KEY, ptt.on_press)
    keyboard.on_release_key(PTT_KEY, ptt.on_release)
    log(f"ready: hold {PTT_KEY.upper()} to talk to Claude (Ctrl+C to quit)")
    beep("new")
    keyboard.wait()

if __name__ == "__main__":
    main()
