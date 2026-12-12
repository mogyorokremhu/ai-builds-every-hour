// Homebrew ROM 3: Snake on a 32x16 grid of 2x2-pixel cells. Keys 2/8/4/6 steer up/down/left/right.
// The body lives in a 32-entry ring buffer of (x, y) byte pairs; the snake grows by one cell per apple.
// Hitting a wall or yourself ends the game; reaching SNAKE_WIN_SCORE apples wins (a bar is drawn on row 0).
// Either way the final score digit is shown in the centre and the ROM halts.
// Registers: V0/V1 scratch (ring-buffer I/O), V2/V3 head x/y, V4/V5 dx/dy (2 or 0xFE = -2),
//            V6/V7 apple x/y, V8/V9 head/tail byte offsets into the ring, VA score, VB = 0x3F ring mask,
//            VC scratch/timer, VD scratch, VE = 2, VF collision flag.
// Collisions use DRW: drawing the head over a lit body pixel sets VF. The apple is erased first when eaten.
export const SNAKE_WIN_SCORE = 15; // 15 apples = 18 cells; also the largest hex digit the font can show
export const SNAKE_START = { x: 14, y: 16, length: 3 };
export const SNAKE_MOVE_TICKS = 6; // timer ticks (1/60 s) between moves
export const SNAKE_KEYS = { up: 2, down: 8, left: 4, right: 6 };

export const SNAKE_SOURCE = `
; Snake — eat apples, avoid walls and your own tail.
  ld vb, 0x3F
  ld ve, 2
  ld va, 0
  ld v9, 0
  ld v4, 2
  ld v5, 0
  ld v3, ${SNAKE_START.y}
  ld v2, ${SNAKE_START.x - 4}
  ld v8, 0
  call putseg
  ld v2, ${SNAKE_START.x - 2}
  ld v8, 2
  call putseg
  ld v2, ${SNAKE_START.x}
  ld v8, 4
  call putseg
  call newapple
frame:
  ld vc, ${SNAKE_KEYS.up}
  sknp vc
  call goup
  ld vc, ${SNAKE_KEYS.down}
  sknp vc
  call godown
  ld vc, ${SNAKE_KEYS.left}
  sknp vc
  call goleft
  ld vc, ${SNAKE_KEYS.right}
  sknp vc
  call goright
  add v2, v4
  add v3, v5
  ld vd, 0xC0            ; x outside 0..63 (including wrapped negatives) has a bit set in 0xC0
  ld v0, v2
  and v0, vd
  se v0, 0
  jp dead
  ld vd, 0xE0            ; y outside 0..31
  ld v0, v3
  and v0, vd
  se v0, 0
  jp dead
  se v2, v6
  jp plain
  se v3, v7
  jp plain
  add va, 1              ; ate the apple: keep the tail so the snake grows
  ld i, cell
  drw v6, v7, 2          ; erase the apple so the head draw only flags body hits
  call advance
  se vf, 0
  jp dead
  se va, ${SNAKE_WIN_SCORE}
  jp spawn
  jp win
spawn:
  call newapple
  jp wait
plain:
  ld i, ring             ; erase the tail cell, then step the tail forward
  add i, v9
  ld v1, [i]
  ld i, cell
  drw v0, v1, 2
  add v9, ve
  and v9, vb
  call advance
  se vf, 0
  jp dead
wait:
  ld vc, ${SNAKE_MOVE_TICKS}
  ld dt, vc
pause:
  ld vc, dt
  se vc, 0
  jp pause
  jp frame
advance:
  add v8, ve
  and v8, vb
  call putseg
  ret
putseg:                  ; record the head at offset V8 and draw it (VF = hit)
  ld v0, v2
  ld v1, v3
  ld i, ring
  add i, v8
  ld [i], v1
  ld i, cell
  drw v2, v3, 2
  ret
newapple:
  rnd v6, 0x3E
  rnd v7, 0x1E
  ld i, cell
  drw v6, v7, 2
  se vf, 0
  jp clash
  ret
clash:
  drw v6, v7, 2          ; landed on the snake: undo and roll again
  jp newapple
goup:
  se v5, 2
  jp doup
  ret
doup:
  ld v4, 0
  ld v5, 0xFE
  ret
godown:
  se v5, 0xFE
  jp dodown
  ret
dodown:
  ld v4, 0
  ld v5, 2
  ret
goleft:
  se v4, 2
  jp doleft
  ret
doleft:
  ld v4, 0xFE
  ld v5, 0
  ret
goright:
  se v4, 0xFE
  jp doright
  ret
doright:
  ld v4, 2
  ld v5, 0
  ret
win:
  cls
  ld v2, 0
  ld v3, 0
  ld i, bar
barloop:
  drw v2, v3, 1
  add v2, 8
  se v2, 64
  jp barloop
  jp score
dead:
  cls
score:
  ld v0, 28
  ld v1, 13
  ld f, va
  drw v0, v1, 5
done:
  jp done
cell:
  db 0xC0, 0xC0
bar:
  db 0xFF
ring:
  db 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
  db 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
  db 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
  db 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
`;
