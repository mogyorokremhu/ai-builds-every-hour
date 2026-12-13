// Homebrew ROM 5: a hex-digit clock driven by the 60 Hz delay timer.
// It counts elapsed seconds (mod 256) and shows them as two hex digits, with a colon-like
// blinking dot that is on during the first half of every second. Each second is exactly 60
// timer ticks: the ROM loads DT with 30, waits for it to reach 0, flips the dot, and repeats.
// Registers: V6 seconds, V7 half-second phase (0/1), V8/V9 digit scratch, VA = 15 (nibble mask),
//            VB = 30 (ticks per half second), VE = 1.
export const CLOCK_TICKS_PER_HALF = 30;
export const CLOCK_X_HIGH = 20;
export const CLOCK_X_LOW = 30;
export const CLOCK_Y = 10;
export const CLOCK_DOT_X = 27;

export const CLOCK_SOURCE = `
; Hex clock — seconds elapsed as two hex digits, driven by the delay timer.
  ld va, 0x0F
  ld vb, ${CLOCK_TICKS_PER_HALF}
  ld ve, 1
  ld v6, 0
  ld v7, 0
tick:
  call show
  ld dt, vb              ; half a second
wait:
  ld v0, dt
  se v0, 0
  jp wait
  xor v7, ve             ; toggle the dot phase
  se v7, 0               ; phase back to 0 = a full second passed
  jp tick
  add v6, ve
  jp tick
show:
  cls
  ld v8, v6              ; high nibble
  shr v8
  shr v8
  shr v8
  shr v8
  ld f, v8
  ld v0, ${CLOCK_X_HIGH}
  ld v1, ${CLOCK_Y}
  drw v0, v1, 5
  ld v9, v6              ; low nibble
  and v9, va
  ld f, v9
  ld v0, ${CLOCK_X_LOW}
  drw v0, v1, 5
  se v7, 0               ; dot only in the first half-second (phase 0)
  ret
  ld i, dot
  ld v0, ${CLOCK_DOT_X}
  ld v1, ${CLOCK_Y + 2}
  drw v0, v1, 2
  ret
dot:
  db 0x80, 0x80
`;
