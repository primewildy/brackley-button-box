# Firmware

The box runs [QMK](https://qmk.fm). The keyboard definition is in
[`firmware/qmk/keyboards/handwired/sim_buttonbox`](../firmware/qmk/keyboards/handwired/sim_buttonbox),
and a prebuilt [`firmware/sim_buttonbox.hex`](../firmware/sim_buttonbox.hex) of the default keymap is included.

## What it does

- Each switch has its own pin, so there's no key matrix and no ghosting. See the [wiring table](build.md#wiring).
- Buttons send F13–F24. Games rarely use these by default, so nothing clashes, and they can be bound in iRacing and SimHub.
- Encoders use QMK's encoder map: left is volume, right sends Ctrl+F13 / Ctrl+F14.
- Bootmagic is set to the push-to-talk key. **Hold PTT while plugging in the USB cable** to enter the
  bootloader, so you can reflash without opening the case.

## Flashing the prebuilt hex

The Pro Micro uses the Caterina bootloader.

- **Windows:** [QMK Toolbox](https://github.com/qmk/qmk_toolbox). Open the hex, tick Auto-Flash, then put
  the board in bootloader mode.
- **Linux:** `avrdude -p atmega32u4 -c avr109 -P /dev/ttyACM0 -U flash:w:sim_buttonbox.hex:i`
  run within 8 seconds of entering the bootloader (check the port with `ls /dev/ttyACM*`).

**Entering the bootloader:** the first time, short RST to GND twice quickly. The bootloader stays open
for about 8 seconds. After that, hold PTT while plugging in.

## Mounting it upside down

If you prefer push-to-talk at the bottom, mount the box rotated 180° and flash
[`firmware/sim_buttonbox_flipped.hex`](../firmware/sim_buttonbox_flipped.hex) instead (the `flipped` keymap).
The keys then read the same from the driver's side: F13 top left to F21 bottom right, volume on the left encoder.
The wiring doesn't change.

## Building from source

1. Set up QMK once: `python3 -m pip install --user qmk && qmk setup`
   (on Debian/Ubuntu you may also need `sudo apt install gcc-avr avr-libc avrdude`).
2. Link or copy the keyboard into your QMK tree:
   ```sh
   ln -s "$PWD/firmware/qmk/keyboards/handwired/sim_buttonbox" ~/qmk_firmware/keyboards/handwired/
   ```
3. Build: `qmk compile -kb handwired/sim_buttonbox -km default`
4. Flash: `qmk flash -kb handwired/sim_buttonbox -km default`, then enter the bootloader.

The default build uses about 14 KB of the 28 KB available.

## Changing the keys

Edit [`keymap.c`](../firmware/qmk/keyboards/handwired/sim_buttonbox/keymaps/default/keymap.c).
`LAYOUT(...)` lists the keys in panel order: top row (left encoder push, PTT, right encoder push),
then the grid row by row. If you move PTT off F24, change `PTT_KEY` in `voice/claude_ptt.py` to match.

If a game won't accept F13–F24, QMK can present the buttons as joystick buttons instead
(`JOYSTICK_ENABLE = yes` and `JS_*` keycodes). Keep PTT as F24 so the voice helper still sees it.

## Testing

Before closing the case, check every key at a key-tester website, and in iRacing's Controls screen.
