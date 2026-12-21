// Homebrew ROM 6: Breakout. Keys 4 / 6 move the paddle left / right. 3 rows x 8 bricks (24 total) sit at the top.
// The ball moves 1 px per frame; DRW's collision flag tells us when it touched something lit:
//   - at or below the paddle row it is the paddle (the hit side picks the horizontal direction),
//   - above it, it is a brick, which is erased by XOR-ing its 8x2 sprite at the grid-aligned cell.
// Missing the ball (reaching the bottom row) loses; breaking all bricks wins (VB = 1). Either way the number of
// bricks broken is shown as two digits in the centre and the ROM halts.
// Registers: V0/V1 ball x/y, V2/V3 ball velocity (1 or 0xFF), V4 paddle x, V6 = 1, V7/V8/V9 scratch,
//            VA bricks broken, VB won flag, VC = 0xFE (row mask), VD = 0xF8 (column mask), VE = 4, VF flag.
export const BREAKOUT_BRICKS = 24;
export const BREAKOUT_PADDLE_Y = 30;
export const BREAKOUT_PADDLE_W = 8;
export const BREAKOUT_PADDLE_START = 28;
export const BREAKOUT_BRICK_ROWS = [4, 6, 8];
export const BREAKOUT_KEYS = { left: 4, right: 6 };

export const BREAKOUT_SOURCE = `
; Breakout — clear 24 bricks without dropping the ball.
  ld v6, 1
  ld vc, 0xFE
  ld vd, 0xF8
  ld ve, 4
  ld va, 0
  ld vb, 0
  ld i, brick
  ld v9, ${BREAKOUT_BRICK_ROWS[0]}
rowl:
  ld v8, 0
coll:
  drw v8, v9, 2
  add v8, 8
  se v8, 64
  jp coll
  add v9, 2
  se v9, ${BREAKOUT_BRICK_ROWS[2] + 2}
  jp rowl
  ld v4, ${BREAKOUT_PADDLE_START}
  ld v7, ${BREAKOUT_PADDLE_Y}
  ld i, paddle
  drw v4, v7, 1
  ld v0, 32
  ld v1, 20
  ld v2, 1
  rnd v7, 1
  se v7, 0
  ld v2, 0xFF
  ld v3, 0xFF
  ld i, ball
  drw v0, v1, 1
frame:
  ld i, ball
  drw v0, v1, 1          ; erase ball
  ld v7, ${BREAKOUT_KEYS.left}
  sknp v7
  call left
  ld v7, ${BREAKOUT_KEYS.right}
  sknp v7
  call right
  add v0, v2
  add v1, v3
  se v0, 0
  jp chkr
  call flipx
chkr:
  se v0, 63
  jp chkt
  call flipx
chkt:
  se v1, 0
  jp chkb
  call flipy
chkb:
  se v1, 31
  jp paint
  jp over                ; fell past the paddle
paint:
  ld i, ball
  drw v0, v1, 1
  se vf, 1
  jp wait
  drw v0, v1, 1          ; touched something lit: lift the ball off again
  sne v1, ${BREAKOUT_PADDLE_Y}
  jp hitpad
  call flipy             ; a brick: erase its whole cell
  ld v7, v0
  and v7, vd
  ld v8, v1
  and v8, vc
  ld i, brick
  drw v7, v8, 2
  add va, 1
  ld i, ball
  drw v0, v1, 1
  se va, ${BREAKOUT_BRICKS}
  jp wait
  ld vb, 1
  jp over
hitpad:
  call flipy
  add v1, v3             ; back above the paddle
  ld v7, v0
  sub v7, v4
  sub v7, ve             ; VF = 1 on the right half of the paddle
  ld v2, 1
  se vf, 1
  ld v2, 0xFF
  ld i, ball
  drw v0, v1, 1
wait:
  ld v7, 2
  ld dt, v7
pause:
  ld v7, dt
  se v7, 0
  jp pause
  jp frame
over:
  cls
  ld i, buf
  ld b, va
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
left:
  se v4, 0
  jp leftgo
  ret
leftgo:
  ld i, paddle
  ld v7, ${BREAKOUT_PADDLE_Y}
  drw v4, v7, 1
  sub v4, v6
  drw v4, v7, 1
  ret
right:
  se v4, ${64 - BREAKOUT_PADDLE_W}
  jp rightgo
  ret
rightgo:
  ld i, paddle
  ld v7, ${BREAKOUT_PADDLE_Y}
  drw v4, v7, 1
  add v4, v6
  drw v4, v7, 1
  ret
flipx:
  ld v7, 0
  sub v7, v2
  ld v2, v7
  ret
flipy:
  ld v7, 0
  sub v7, v3
  ld v3, v7
  ret
brick:
  db 0x7E, 0x7E
paddle:
  db 0xFF
ball:
  db 0x80
buf:
  db 0, 0, 0
`;
