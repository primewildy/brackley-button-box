// Sim button box: 3x3 grid + push-to-talk + 2 encoders on a Pro Micro.
//
// Grid buttons send F13-F21 (bind them in iRacing / SimHub).
// PTT sends F24, which the claude_ptt.py helper on the PC listens for.
// Encoder pushes send F22 / F23.
// Left encoder = Windows volume; right encoder = Ctrl+F13 / Ctrl+F14
// (spare, e.g. bind to brake bias -/+ in iRacing).
//
// Hold PTT while plugging in the USB cable to enter the bootloader.

#include QMK_KEYBOARD_H

const uint16_t PROGMEM keymaps[][MATRIX_ROWS][MATRIX_COLS] = {
    [0] = LAYOUT(
        KC_F22,  KC_F24,  KC_F23,
        KC_F13,  KC_F14,  KC_F15,
        KC_F16,  KC_F17,  KC_F18,
        KC_F19,  KC_F20,  KC_F21
    )
};

#if defined(ENCODER_MAP_ENABLE)
const uint16_t PROGMEM encoder_map[][NUM_ENCODERS][NUM_DIRECTIONS] = {
    [0] = {
        ENCODER_CCW_CW(KC_VOLD, KC_VOLU),
        ENCODER_CCW_CW(LCTL(KC_F13), LCTL(KC_F14))
    }
};
#endif
