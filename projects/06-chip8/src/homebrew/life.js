// Homebrew ROM 9: Life, Conway's Game of Life on an 8x8 board with dead edges. The board lives in memory as a
// 10x10 byte array (a ring of always-dead border cells makes neighbour counting branch-free): CUR at 0x400, the next
// generation is built in NEXT at 0x480 and copied back. Cells are 3x3 pixel blocks on a 4px grid, centred on screen,
// and only cells that change are redrawn (DRW is an XOR). A glider starts; when the board stops changing, or on key A,
// a random soup is seeded (key A also works mid-run; any key restarts once the board is still).
// Registers: V0-V2 row loads, V3 neighbour count, V4 generation, V5/V6 cell x/y, V7 byte index of the cell,
// V9 old state, VA/VB pixel x/y, VC cells changed this generation, VD copy index.
export const LIFE_SIZE = 8;
export const LIFE_CUR = 0x400;
export const LIFE_NEXT = 0x480;
export const LIFE_STRIDE = 10;
export const LIFE_PIXEL_X = 16;
/** Glider cells as [x, y] on the 8x8 board. */
export const LIFE_GLIDER = [[1, 0], [2, 1], [0, 2], [1, 2], [2, 2]];

export const LIFE_SOURCE = `
; Life — Conway's Game of Life. Key A = new random soup.
CUR equ ${LIFE_CUR}
NEXT equ ${LIFE_NEXT}
  ld v4, 0
  cls
${LIFE_GLIDER.map(([x, y]) => `  ld v5, ${x}\n  ld v6, ${y}\n  call put`).join('\n')}
gen:
  ld vc, 0
  ld v6, 0
  ld v7, 11
rowl:
  ld v5, 0
coll:
  ld i, CUR-11            ; row above: V0..V2 = the three cells
  add i, v7
  ld v2, [i]
  ld v3, v0
  add v3, v1
  add v3, v2
  ld i, CUR-1             ; same row: V1 is the cell itself
  add i, v7
  ld v2, [i]
  ld v9, v1
  add v3, v0
  add v3, v2
  ld i, CUR+9             ; row below
  add i, v7
  ld v2, [i]
  add v3, v0
  add v3, v1
  add v3, v2
  ld v0, 0                ; alive next: 3 neighbours, or 2 and alive now
  sne v3, 3
  ld v0, 1
  sne v3, 2
  add v0, v9
  ld i, NEXT
  add i, v7
  ld [i], v0
  ld v1, v0
  xor v1, v9
  se v1, 0
  call chg
  add v7, 1
  add v5, 1
  se v5, ${LIFE_SIZE}
  jp coll
  add v7, 2
  add v6, 1
  se v6, ${LIFE_SIZE}
  jp rowl
  ld vd, 0
copy:
  ld i, NEXT
  add i, vd
  ld v0, [i]
  ld i, CUR
  add i, vd
  ld [i], v0
  add vd, 1
  se vd, 100
  jp copy
  add v4, 1
  ld v0, 4
  ld dt, v0
wait:
  ld v0, dt
  se v0, 0
  jp wait
  ld v0, 10
  sknp v0
  jp soup
  se vc, 0
  jp gen
  ld v0, k                ; the board is still: any key starts a new soup
soup:
  cls
  ld v6, 0
  ld v7, 11
srow:
  ld v5, 0
scol:
  rnd v0, 1
  ld i, CUR
  add i, v7
  ld [i], v0
  se v0, 1
  jp snext
  call plot
snext:
  add v7, 1
  add v5, 1
  se v5, ${LIFE_SIZE}
  jp scol
  add v7, 2
  add v6, 1
  se v6, ${LIFE_SIZE}
  jp srow
  jp gen
chg:
  add vc, 1
plot:                     ; toggle the block of cell (v5, v6)
  ld va, v5
  shl va
  shl va
  add va, ${LIFE_PIXEL_X}
  ld vb, v6
  shl vb
  shl vb
  ld i, block
  drw va, vb, 4
  ret
put:                      ; switch cell (v5, v6) on and draw it
  ld v7, v6
  add v7, 1
  shl v7
  ld ve, v7
  shl v7
  shl v7
  add v7, ve
  add v7, v5
  add v7, 1
  ld v0, 1
  ld i, CUR
  add i, v7
  ld [i], v0
  jp plot
block:
  db 0xE0, 0xE0, 0xE0, 0x00
`;
