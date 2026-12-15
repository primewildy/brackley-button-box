# Sim Button Box

A 3D-printed button box for sim racing in VR, with a push-to-talk button that talks to
[Claude Code](https://code.claude.com) so you can change settings by voice without taking
the headset off.

- 3×3 grid of buttons, spaced 25 mm apart with raised finger rings, so you can find them blind
- A square-guarded push-to-talk button and two rotary encoders across the top
- Clamps to any face of a 40×40 mm upright, with an M8 pivot to set the panel angle
- Pro Micro running QMK: buttons send F13–F24, so they never clash with game bindings
- Voice: hold PTT, speak, and a local Whisper model transcribes it, Claude Code makes the
  change, and the reply is read back to you in the headset

## Repository layout

| Folder | What's in it |
|---|---|
| [`cad/`](cad) | STL files to print, STEP for other CAD tools, SolidCraft source (`.sc`) |
| [`firmware/`](firmware) | QMK keyboard definition and a prebuilt `sim_buttonbox.hex` |
| [`voice/`](voice) | Push-to-talk helper for Windows (`claude_ptt.py`) and the assistant's `CLAUDE.md` |
| [`docs/`](docs) | Build, firmware and voice setup guides |

## Guides

1. [Build: parts, printing, assembly and wiring](docs/build.md)
2. [Firmware: building and flashing QMK](docs/firmware.md)
3. [Voice: push-to-talk to Claude Code](docs/voice.md)

## Key map

| Control | Key sent |
|---|---|
| Grid buttons 1–9 (top left to bottom right) | F13–F21 |
| Push-to-talk | F24 |
| Left encoder push / right encoder push | F22 / F23 |
| Left encoder turn | Volume down / up |
| Right encoder turn | Ctrl+F13 / Ctrl+F14 |

## License

MIT, see [LICENSE](LICENSE).
