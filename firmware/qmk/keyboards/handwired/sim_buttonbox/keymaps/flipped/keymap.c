// Sim button box mounted upside down (rotated 180 degrees), push-to-talk at the bottom.
//
// Same keys as the default keymap, as seen by the driver: grid F13-F21 from
// top left to bottom right, left encoder = volume (push F22), right encoder =
// Ctrl+F13 / Ctrl+F14 (push F23), PTT = F24.
//
// LAYOUT below is in the box's original orientation, so everything is reversed.
//
// Hold PTT while plugging in the USB cable to enter the bootloader.

#include QMK_KEYBOARD_H

const uint16_t PROGMEM keymaps[][MATRIX_ROWS][MATRIX_COLS] = {
    [0] = LAYOUT(
        KC_F23,  KC_F24,  KC_F22,
        KC_F21,  KC_F20,  KC_F19,
        KC_F18,  KC_F17,  KC_F16,
        KC_F15,  KC_F14,  KC_F13
    )
};

#if defined(ENCODER_MAP_ENABLE)
const uint16_t PROGMEM encoder_map[][NUM_ENCODERS][NUM_DIRECTIONS] = {
    [0] = {
        ENCODER_CCW_CW(LCTL(KC_F13), LCTL(KC_F14)),
        ENCODER_CCW_CW(KC_VOLD, KC_VOLU)
    }
};
#endif
