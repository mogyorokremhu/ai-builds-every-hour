// Homebrew ROM 8: Maze, a "10 PRINT" style maze generator. The 64x32 screen is a 16x8 grid of 4x4 tiles; each tile
// is drawn as a random "\" or "/" diagonal (RND with mask 1 picks the sprite). Adjacent diagonals join into
// corridors and walls, so every press of a key (any of the 16) wipes the screen and grows a different maze.
// Registers: V0/V1 tile x/y in pixels, V2 random 0/1, V4 mazes generated so far (wraps at 256), V7 key from LD K.
export const MAZE_TILE = 4;
export const MAZE_COLS = 16;
export const MAZE_ROWS = 8;
/** Lit pixels in one finished maze: every tile has exactly 4. */
export const MAZE_PIXELS = MAZE_COLS * MAZE_ROWS * 4;

export const MAZE_SOURCE = `
; Maze — press any key for a new maze.
  ld v4, 0
newmaze:
  cls
  ld v1, 0
rowl:
  ld v0, 0
coll:
  rnd v2, 1
  ld i, backslash
  se v2, 0
  ld i, slash
  drw v0, v1, ${MAZE_TILE}
  add v0, ${MAZE_TILE}
  se v0, 64
  jp coll
  add v1, ${MAZE_TILE}
  se v1, 32
  jp rowl
  add v4, 1
  ld v7, k               ; wait for a key, then start over
  jp newmaze
backslash:
  db 0x80, 0x40, 0x20, 0x10
slash:
  db 0x10, 0x20, 0x40, 0x80
`;
