# Brackley Button Box

A 3D-printed button box for sim racing in VR, with a push-to-talk button that talks to
[Claude Code](https://code.claude.com) so you can change settings by voice without taking
the headset off.

- 3×3 grid of buttons, spaced 25 mm apart with raised finger rings, so you can find them blind
- A square-guarded push-to-talk button and two rotary encoders across the top
- Mounts on 40-series aluminium extrusion, or clamps to 40×40 mm steel box section,
  with an M4 pivot to set the panel angle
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

## Parts list

| Qty | Part |
|---|---|
| 1 | Pro Micro (ATmega32U4), USB-C, 37 × 18 mm |
| 10 | 7 mm momentary push buttons (M7 thread, 6 mm cap) |
| 2 | KY-040 rotary encoder modules with 15 mm knobs |
| 12 | M3 heat-set inserts + 12 M3 screws, 8–12 mm (lid, pivot bracket, tongue) |
| 1 | M4 × 35 bolt, 2 washers, nyloc (pivot) |
| | **Mount, one of:** |
| 4 | M4 × 25 bolts + washers + nylocs, for the steel tube clamp |
| 2 | M4 × 16 socket head bolts + M4 T-nuts (8 mm slot), for the extrusion mount |
| | Hookup wire, USB-C cable |

Printed parts: case, lid, pivot bracket, tongue, and either the two clamp halves or the extrusion mount.
Everything prints flat without supports (PETG or ABS).
Details in the [build guide](docs/build.md).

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

Prefer push-to-talk at the bottom? Mount the box upside down and use the
[flipped firmware](docs/firmware.md#mounting-it-upside-down).

## License

MIT, see [LICENSE](LICENSE).
