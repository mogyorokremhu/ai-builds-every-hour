// Homebrew ROM 4: Lights-out on a 4x4 board. Keypad keys 0-F map straight onto the 16 cells
// (key n = row n>>2, column n&3), so the physical keypad layout is the board.
// Pressing a key flips that cell and its orthogonal neighbours. Turn every light off to win;
// the number of moves (mod 16) is then shown as a hex digit on the right and the ROM halts.
// The start position is scrambled with random presses, so it is always solvable (and never already solved).
// Rendering trick: an unlit cell is an 8x6 outline; flipping it XOR-draws a solid 8x6 block over it,
// leaving only the 6x4 inner block (lit). Drawing the block again restores the outline.
// Registers: V2 pressed/target key, V3 column, V5 cell being flipped, V6/V7 cell x/y, V8/V9 scratch,
//            VA moves, VB = 3 (column mask), VC scratch, VD = 4, VE = 1.
export const LIGHTS_CELLS = 16;
export const LIGHTS_BOARD_X = 12; // left edge of column 0
export const LIGHTS_PITCH_X = 10;
export const LIGHTS_PITCH_Y = 8;
export const LIGHTS_SCRAMBLE_PRESSES = 6;

/** Cell indices flipped by pressing `key` (the cell itself plus in-bounds orthogonal neighbours). */
export function lightsNeighbours(key) {
  const out = [key];
  if ((key & 3) !== 0) out.push(key - 1);
  if ((key & 3) !== 3) out.push(key + 1);
  if (key >= 4) out.push(key - 4);
  if (key < 12) out.push(key + 4);
  return out;
}

const xs = Array.from({ length: 16 }, (_, i) => LIGHTS_BOARD_X + (i & 3) * LIGHTS_PITCH_X);
const ys = Array.from({ length: 16 }, (_, i) => (i >> 2) * LIGHTS_PITCH_Y);
const hex = (a) => a.map((n) => '0x' + n.toString(16).padStart(2, '0')).join(', ');

export const LIGHTS_SOURCE = `
; Lights-out 4x4 — keys 0-F toggle a cell and its neighbours.
  ld vb, 3
  ld vd, 4
  ld ve, 1
  ld va, 0
  ld v5, 0
outline:                 ; draw all 16 unlit cells
  call drawcell
  add v5, ve
  se v5, 16
  jp outline
scramble:
  ld vc, ${LIGHTS_SCRAMBLE_PRESSES}
scrloop:
  rnd v2, 0x0F
  call press
  sub vc, ve
  se vc, 0
  jp scrloop
  call solved            ; V9 = 0 when every light is off
  se v9, 0
  jp play
  jp scramble
play:
  ld va, 0
next:
  ld v2, k
  call press
  add va, ve
release:
  sknp v2
  jp release
  call solved
  se v9, 0
  jp next
  ld v0, 54              ; won: show the move count (mod 16)
  ld v1, 12
  ld v6, va
  ld vc, 0x0F
  and v6, vc
  ld f, v6
  drw v0, v1, 5
done:
  jp done
press:                   ; flip cell V2 and its in-bounds neighbours
  ld v5, v2
  call flip
  ld v3, v2
  and v3, vb
  se v3, 0
  call left
  ld v3, v2
  and v3, vb
  se v3, 3
  call right
  ld v5, v2
  sub v5, vd
  se vf, 1
  jp skipup
  call flip
skipup:
  ld v5, 11
  sub v5, v2
  se vf, 1
  jp skipdown
  ld v5, v2
  add v5, vd
  call flip
skipdown:
  ret
left:
  ld v5, v2
  sub v5, ve
  call flip
  ret
right:
  ld v5, v2
  add v5, ve
  call flip
  ret
flip:                    ; toggle board[V5] and XOR-draw the solid block
  ld i, board
  add i, v5
  ld v0, [i]
  xor v0, ve
  ld i, board
  add i, v5
  ld [i], v0
  call locate
  ld i, solid
  drw v6, v7, 6
  ret
drawcell:                ; draw the outline of cell V5 (initial board only)
  call locate
  ld i, outline_sprite
  drw v6, v7, 6
  ret
locate:                  ; V6/V7 = pixel position of cell V5
  ld i, xtab
  add i, v5
  ld v0, [i]
  ld v6, v0
  ld i, ytab
  add i, v5
  ld v0, [i]
  ld v7, v0
  ret
solved:                  ; V9 = OR of all cells
  ld v9, 0
  ld v8, 0
sumloop:
  ld i, board
  add i, v8
  ld v0, [i]
  or v9, v0
  add v8, ve
  se v8, 16
  jp sumloop
  ret
xtab:
  db ${hex(xs)}
ytab:
  db ${hex(ys)}
outline_sprite:
  db 0xFF, 0x81, 0x81, 0x81, 0x81, 0xFF
solid:
  db 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF
board:
  db 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
`;
