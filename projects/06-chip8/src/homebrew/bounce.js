// Homebrew ROM 1: a 4x4 ball bouncing around the 64x32 screen, written in the project's own assembler.
// Registers: V0/V1 = ball x/y, V2/V3 = x/y velocity (1 or 0xFF = -1), V4 = scratch, V5 = delay timer readback.
export const BOUNCE_X_MAX = 60; // 64 - ball width
export const BOUNCE_Y_MAX = 28; // 32 - ball height

export const BOUNCE_SOURCE = `
; Bouncing ball — erases and redraws a 4x4 sprite every 2 timer ticks.
  ld v0, 10
  ld v1, 5
  ld v2, 1
  ld v3, 1
  ld i, ball
  drw v0, v1, 4
main:
  ld i, ball
  drw v0, v1, 4        ; erase old position
  add v0, v2
  add v1, v3
  se v0, 0
  jp xedge
  call flipx
xedge:
  se v0, ${BOUNCE_X_MAX}
  jp ytop
  call flipx
ytop:
  se v1, 0
  jp ybottom
  call flipy
ybottom:
  se v1, ${BOUNCE_Y_MAX}
  jp paint
  call flipy
paint:
  ld i, ball
  drw v0, v1, 4
  ld v5, 2
  ld dt, v5
pause:
  ld v5, dt
  se v5, 0
  jp pause
  jp main
flipx:
  ld v4, 0
  sub v4, v2
  ld v2, v4
  ret
flipy:
  ld v4, 0
  sub v4, v3
  ld v3, v4
  ret
ball:
  db 0x60, 0xF0, 0xF0, 0x60
`;
