# Voice: push-to-talk to Claude Code

In VR you can't see a terminal, and the game has keyboard focus. Claude Code's own `/voice` mode
needs its terminal focused, so this helper runs in the background on the Windows PC instead:

1. **Hold PTT (F24).** A high beep plays and it records from your default mic (your headset mic in VR).
2. **Let go.** A lower beep plays, and [faster-whisper](https://github.com/SYSTRAN/faster-whisper)
   transcribes the speech on your own PC. Nothing goes to a cloud speech service.
3. The text goes to Claude Code in headless mode (`claude -p --resume`), continuing one ongoing conversation,
   so follow-ups like "a bit more" work.
4. The reply is read out by the Windows built-in voice.

- Press PTT while it's talking to stop the speech.
- Say **"new session"** on its own to start a fresh conversation.
- If it's still working on the last request, PTT gives a low "busy" beep.

## Setup (Windows)

1. Install [Claude Code](https://code.claude.com) natively on Windows and sign in: run `claude` in a terminal, then `/login`.
2. Install Python 3.11 or newer.
3. In the `voice` folder: `pip install -r requirements.txt`
4. Run it: `python claude_ptt.py`. The first run downloads the Whisper model, about 500 MB.
5. Once it works, start it with Windows: put a shortcut to `pythonw claude_ptt.py` in `shell:startup`.

An NVIDIA GPU is used automatically if CUDA is available; otherwise it runs on CPU. On a laptop CPU,
15 seconds of speech transcribes in about 2 seconds.

## Settings

At the top of [`claude_ptt.py`](../voice/claude_ptt.py):

| Setting | Default | Notes |
|---|---|---|
| `PTT_KEY` | `f24` | Must match the firmware |
| `MIC_DEVICE` | Windows default | Or part of a device name, e.g. `"Headset"` |
| `WHISPER_MODEL` | `small.en` | `base.en` is faster, `medium.en` more accurate |
| `EXTRA_DIRS` | `Documents\iRacing` | Folders Claude may edit without asking. Add each app's settings folder |

## Teaching it about your setup

[`voice/assistant/CLAUDE.md`](../voice/assistant/CLAUDE.md) is read at the start of every conversation. Put in:

- **Each app's settings location**, as exact paths and file names.
- **Which changes need a restart**, and which apps rewrite their settings on exit.
- **Anything that's off-limits.**

Its **`Vocabulary:` line** is also passed to Whisper so product names come out right, for example
"OpenKneeboard" instead of "open knee board". Keep it on one comma-separated line. It's re-read every time
you talk, so changes apply straight away.

## Permissions and safety

Claude runs with `--permission-mode acceptEdits --permission-prompts none`:

- It can edit files in its own folder and in `EXTRA_DIRS` without asking.
- Anything that would need approval is refused, and Claude tells you, rather than waiting on a prompt you can't see in VR.
- `CLAUDE.md` tells it to back up any file before changing it.

`--permission-prompts none` needs a recent Claude Code. If your version rejects it, update Claude Code,
or remove that option and rely on `acceptEdits` alone.

Claude Code's computer use (screen control) isn't available in the CLI on Windows, so this works through
settings files rather than clicking around the desktop. That suits VR anyway, since clicking would pull focus from the game.
