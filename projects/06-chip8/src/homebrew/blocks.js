// Homebrew ROM 7: Blocks, a Tetris-style falling-block game. Keys 4 / 6 move the piece left / right (2 px per press),
// key 5 swaps it to the next of four shapes (O, I, T, L; "rotate" for a game with no rotation tables).
// Pieces are 4 rows tall and appear at a random multiple of 8 px along the top. Every 4th frame the piece drops 1 px.
// A piece comes to rest when drawing it one row lower reports a collision (DRW's VF) with the floor line or with a
// piece below; the next piece then spawns. Moves, rotations and drops that collide are undone by XOR-ing them away.
// If a fresh piece collides the moment it spawns the stack has reached the top: the game ends and the number of
// pieces placed is shown as two digits and the ROM halts. (There is no line clearing: the display cannot be read back
// except through collisions, so a full row cannot be detected cheaply.)
// Registers: V0/V1 piece x/y, V2 shape offset (0,4,8,12), V4 pieces placed, V6 = 1, V9/VA previous x/shape (to undo),
//            VB gravity counter, VD = 12 (shape mask), V7/V8 scratch, VF collision flag.
export const BLOCKS_FLOOR_Y = 31;
export const BLOCKS_KEYS = { left: 4, rotate: 5, right: 6 };
export const BLOCKS_GRAVITY_FRAMES = 4;
/** Lit pixels of each shape in shape order (O, I, T, L). */
export const BLOCKS_SHAPE_PIXELS = [16, 8, 16, 16];

export const BLOCKS_SOURCE = `
; Blocks — stack falling pieces as high as you can.
  ld v6, 1
  ld vd, 12
  ld v4, 0
  ld vb, 0
  ld i, floor
  ld v7, 0
  ld v8, ${BLOCKS_FLOOR_Y}
floorl:
  drw v7, v8, 1
  add v7, 8
  se v7, 64
  jp floorl
spawn:
  ld vb, 0
  rnd v0, 56
  ld v1, 0
  rnd v2, 12
  call drawp
  se vf, 0
  jp over                ; no room for the new piece
frame:
  ld v9, v0
  ld va, v2
  call drawp             ; lift the piece off
  ld v7, ${BLOCKS_KEYS.left}
  sknp v7
  call left
  ld v7, ${BLOCKS_KEYS.right}
  sknp v7
  call right
  ld v7, ${BLOCKS_KEYS.rotate}
  sknp v7
  call rotate
  call drawp
  se vf, 0
  call undo              ; the new position was blocked
  add vb, 1
  se vb, ${BLOCKS_GRAVITY_FRAMES}
  jp wait
  ld vb, 0
  call drawp
  add v1, v6
  call drawp
  se vf, 0
  jp land
wait:
  ld v7, 2
  ld dt, v7
pause:
  ld v7, dt
  se v7, 0
  jp pause
  jp frame
land:
  call drawp             ; lift the colliding draw (XOR undoes it exactly)
  sub v1, v6
  call drawp             ; the piece rests one row higher
  add v4, 1
  jp spawn
over:
  cls
  ld i, buf
  ld b, v4
  ld v2, [i]
  ld v7, 26
  ld v8, 13
  ld f, v1
  drw v7, v8, 5
  ld v7, 34
  ld f, v2
  drw v7, v8, 5
done:
  jp done
drawp:
  ld i, shapes
  add i, v2
  drw v0, v1, 4
  ret
undo:
  call drawp             ; remove the blocked piece, restore x and shape, draw it back
  ld v0, v9
  ld v2, va
  call drawp
  ret
left:
  se v0, 0
  jp leftgo
  ret
leftgo:
  ld v7, 2
  sub v0, v7
  ret
right:
  se v0, 56
  jp rightgo
  ret
rightgo:
  add v0, 2
  ret
rotate:
  add v2, 4
  and v2, vd
  ret
shapes:
  db 0x3C, 0x3C, 0x3C, 0x3C
  db 0x30, 0x30, 0x30, 0x30
  db 0xFC, 0xFC, 0x30, 0x30
  db 0xC0, 0xC0, 0xFC, 0xFC
floor:
  db 0xFF
buf:
  db 0, 0, 0
`;
