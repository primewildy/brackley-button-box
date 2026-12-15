# Build guide

## Parts

| Qty | Part | Notes |
|---|---|---|
| 1 | Pro Micro, ATmega32U4, USB-C | 37 × 18 mm board. A micro-USB board fits too, but its socket sits lower |
| 10 | 7 mm momentary push buttons | 6 mm caps, M7 threaded body, nut and washer |
| 2 | KY-040 rotary encoder modules | Includes push switch and pull-up resistors; 15 mm knobs |
| 4 | M3 heat-set inserts | Hole in the case is Ø4.2 × 7.5 mm; check your inserts' recommended hole |
| 4 | M3 × 8 screws | Lid to case |
| 4 | M5 × 20 bolts + nylocs | Clamp halves (socket or button head; see note on washers) |
| 1 | M8 × 35 bolt + 2 washers + nyloc | Panel pivot |
| — | Hookup wire, USB-C cable | |

## Printed parts

All in [`cad/`](../cad). The STLs are exported in their assembled positions; use your slicer's
"lay on face" or "drop to bed".

| File | Orientation | Notes |
|---|---|---|
| `button-box-case.stl` | Rim down, pivot ears up | No supports. Holds the Pro Micro cradle |
| `button-box-lid.stl` | Flat, rings up | No supports |
| `button-box-clamp-front.stl` | Standing on an end, tube axis vertical | Has the pivot tongue |
| `button-box-clamp-back.stl` | Standing on an end | |

PETG recommended. Use 4+ walls on the clamp parts, which take the load.

### Key dimensions

- Lid 106 × 110 × 3 mm. Button and encoder holes Ø7.3 mm (7 mm threads, allowing for printed holes coming out small)
- Case 30 mm tall, 27 mm clear inside
- Grid pitch 25 mm; finger rings Ø18 × 6 mm; PTT guard 22 mm square × 8 mm
- Clamp bore 40.6 mm square for 40 × 40 tube; pivot 60 mm out from the tube centre

## Assembly

1. **Inserts:** press the four M3 heat-set inserts into the case corner posts with a soldering iron.
2. **Buttons:** fit the push buttons through the lid from underneath; washer and nut on top, inside the rings.
   The square-guarded hole in the top row is push-to-talk.
3. **Encoders:** fit the two KY-040 modules in the outer holes of the top row; nut on top, knobs on.
4. **Wire it** as below, then flash and test before closing the case (see [firmware](firmware.md)).
5. **Pro Micro:** slide it into the cradle on the case floor, USB-C socket flush with the inside of the wall
   opening. A dab of hot glue or foam tape on the support strip stops it lifting.
6. **Close:** lid onto the case with four M3 × 8 screws.
7. **Clamp:** put the two halves around the upright (any face, any height) and tighten the four M5 bolts evenly.
   A full 10 mm washer touches the small chamfer at the flange root, so use a smaller washer or put the nut on that side.
8. **Pivot:** the clamp tongue goes between the case's two ears. M8 bolt through all three with a washer
   each side, set the angle, and tighten the nyloc firmly; friction holds the angle.
   Tilt the far edge up as much as you like; it only tilts about 5° the other way before touching the clamp.

## Wiring

Every button has one leg to its pin and the other to GND. No diodes or resistors are needed:
each switch has its own pin, and QMK turns on the chip's internal pull-ups.

| Input | Pro Micro pin (board label) | Sends |
|---|---|---|
| Grid 1 (top left) | D3 (TXO) | F13 |
| Grid 2 | D2 (RXI) | F14 |
| Grid 3 | D1 (2) | F15 |
| Grid 4 | D0 (3) | F16 |
| Grid 5 | D4 (4) | F17 |
| Grid 6 | C6 (5) | F18 |
| Grid 7 | D7 (6) | F19 |
| Grid 8 | E6 (7) | F20 |
| Grid 9 (bottom right) | B4 (8) | F21 |
| Push-to-talk | B5 (9) | F24 |
| Left encoder SW | B6 (10) | F22 |
| Right encoder SW | B2 (16) | F23 |
| Left encoder CLK / DT | F4 (A3) / F5 (A2) | Volume down / up |
| Right encoder CLK / DT | F6 (A1) / F7 (A0) | Ctrl+F13 / Ctrl+F14 |
| Both encoders + | VCC | |
| Both encoders GND, all button grounds | GND | |

Spare pins: B3 (14) and B1 (15).

Solder the wires to the Pro Micro before fitting it in the cradle; the cradle's side walls sit close to the edge pads.
If an encoder counts the wrong way, swap its `pin_a` and `pin_b` in `keyboard.json` instead of rewiring.
