# Build guide

## Parts

| Qty | Part | Notes |
|---|---|---|
| 1 | Pro Micro, ATmega32U4, USB-C | 37 × 18 mm board. A micro-USB board fits too, but its socket sits lower |
| 10 | 7 mm momentary push buttons | 6 mm caps, M7 threaded body, nut and washer |
| 2 | KY-040 rotary encoder modules | Includes push switch and pull-up resistors; 15 mm knobs |
| 12 | M3 heat-set inserts | 4 in the case corners, 4 in the pivot bracket, 4 in the mount (clamp front or extrusion mount) for the tongue. Sized for M3 inserts 4 mm across × up to 6 mm long: holes are Ø3.8 mm, at least 7 mm deep. For fatter inserts, change the insert hole diameters in `button-box.sc` |
| 12 | M3 screws | 4 × M3 × 8 for the lid. 4 × M3 × 8 or longer through the case floor into the pivot bracket (its insert holes go right through, so a long screw just pokes out underneath). 4 × M3 × 10–12 through the tongue plate into the mount (6 mm plate, 7 mm deep insert holes) |
| 1 | M4 × 35 bolt + 2 washers + nyloc | Panel pivot (24.4 mm grip; M4 × 30 just reaches) |
| — | Hookup wire, USB-C cable | |

Plus, for **one** of the two mounts:

| Mount | Qty | Part |
|---|---|---|
| Steel tube clamp (40 × 40 box section) | 4 | M4 × 25 bolts + washers + nylocs. M4 × 20 just reaches |
| Aluminium extrusion (40-series, 8 mm slot) | 2 | M4 × 16 socket head bolts + 2 M4 T-nuts for 8 mm slot (drop-in or roll-in). Not longer: M4 × 20 can bottom out |

With the extrusion mount, check the bolt length against your T-nuts: the bolt passes through 5.5 mm
of plate under the head, and must not bottom out in the profile's slot.

## Printed parts

All in [`cad/`](../cad). The STLs are exported in their assembled positions; use your slicer's
"lay on face" or "drop to bed".

| File | Orientation | Notes |
|---|---|---|
| `button-box-case.stl` | Floor down, open top up | No supports. Holds the Pro Micro cradle |
| `button-box-pivot-bracket.stl` | Flat top face (the one with the insert holes) down, ears up | No supports |
| `button-box-lid.stl` | Flat, rings up | No supports |
| `button-box-tongue.stl` | Plate down, tongue pointing up | The pivot tongue, shared by both mounts |
| `button-box-clamp-front.stl` | Standing on an end, tube axis vertical | Steel tube mount, front half (tongue screws to it) |
| `button-box-clamp-back.stl` | Standing on an end | Steel tube mount, plain half |
| `button-box-extrusion-mount.stl` | Front face (counterbores and insert holes) down, rib up | Aluminium extrusion mount (instead of the clamp) |

Print the tongue, plus either the two clamp halves or the extrusion mount; the tongue screws to either.
The pivot ears and the tongue are separate parts held with heat-set inserts, so every part prints flat,
with no supports and no long bridges. That suits ABS with little part cooling as well as PETG.

PETG or ABS. Use 4+ walls and 40%+ infill on the tongue, pivot bracket and mount, which take the load.

### Key dimensions

- Lid 106 × 110 × 3 mm. Button and encoder holes Ø7.3 mm (7 mm threads, allowing for printed holes coming out small)
- Case 30 mm tall, 27 mm clear inside
- Grid pitch 25 mm; finger rings Ø18 × 6 mm; PTT guard 22 mm square × 8 mm
- Clamp bore 40.6 mm square for 40 × 40 tube; pivot 60 mm out from the tube centre

## Assembly

1. **Inserts:** with a soldering iron, press M3 heat-set inserts into the four case corner posts, the four holes in the
   top face of the pivot bracket, and the four holes in the front face of your mount (clamp front or extrusion mount).
   Then screw the bracket to the underside of the case: four M3 screws from inside the case, down through the floor.
2. **Buttons:** fit the push buttons through the lid from underneath; washer and nut on top, inside the rings.
   The square-guarded hole in the top row is push-to-talk.
3. **Encoders:** fit the two KY-040 modules in the outer holes of the top row; nut on top, knobs on.
4. **Wire it** as below, then flash and test before closing the case (see [firmware](firmware.md)).
5. **Pro Micro:** slide it into the cradle on the case floor, USB-C socket flush with the inside of the wall
   opening. A dab of hot glue or foam tape on the support strip stops it lifting.
6. **Close:** lid onto the case with four M3 × 8 screws.
7. **Mount**, one of:
   - **Steel tube clamp:** put the two halves around the 40 × 40 upright (any face, any height) and tighten the
     four M4 bolts evenly.
   - **Extrusion mount:** fit two M4 T-nuts in a slot of the profile, about 56 mm apart. The rib on the back of
     the mount sits in the slot so the mount can't twist. Bolt it on with the M4 socket heads in the counterbores,
     slide it to the height you want, and tighten. Works on any 40-series profile with an 8 mm slot, on any face.
   Then screw the tongue to the mount's front face with four M3 screws.
8. **Pivot:** the tongue goes between the pivot bracket's two ears. M4 bolt through all three with a washer
   each side, set the angle, and tighten the nyloc firmly; friction holds the angle. All bolt holes are Ø4.4–4.5 mm for M4.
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
