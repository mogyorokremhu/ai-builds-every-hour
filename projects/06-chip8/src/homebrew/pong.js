// Homebrew ROM 2: one-player Pong. Keys 1 / 4 move the left paddle up / down; the right paddle is a slow AI.
// First side to PONG_WIN_SCORE points wins and the final score stays on screen (the ROM then halts).
// Registers: V0/V1 ball x/y, V2/V3 ball velocity (1 or 0xFF), V4/V5 left/right paddle y, V6 = 1, V8/V9 paddle x,
//            VA/VB scores (player/AI), VD = 0, VE AI throttle toggle, V7/VC scratch.
// Collisions use the DRW collision flag: a ball pixel landing on a lit paddle pixel sets VF.
export const PONG_WIN_SCORE = 5;
export const PONG_TOP = 6; // first playfield row (rows 0-4 hold the scoreboard)
export const PONG_BOTTOM = 31;
export const PADDLE_H = 6;
export const PADDLE_MIN_Y = PONG_TOP;
export const PADDLE_MAX_Y = 32 - PADDLE_H; // 26
export const LEFT_X = 2;
export const RIGHT_X = 61;

export const PONG_SOURCE = `
; Pong — player (left) vs AI (right), first to ${PONG_WIN_SCORE}.
  ld v6, 1
  ld v8, ${LEFT_X}
  ld v9, ${RIGHT_X}
  ld vd, 0
  ld ve, 0
  ld va, 0
  ld vb, 0
serve:
  cls
  call scoreboard
  ld v0, 32
  ld v1, 18
  ld v2, 1
  ld v3, 1
  rnd vc, 1
  se vc, 0
  ld v3, 0xFF
  ld v4, 13
  ld v5, 13
  ld i, paddle
  drw v8, v4, ${PADDLE_H}
  drw v9, v5, ${PADDLE_H}
  ld i, ball
  drw v0, v1, 1
frame:
  ld i, ball
  drw v0, v1, 1          ; erase ball
  ld i, paddle
  ld v7, 1
  sknp v7
  call up
  ld v7, 4
  sknp v7
  call down
  xor ve, v6             ; the AI only acts every other frame
  se ve, 1
  jp ballmove
  ld vc, v5
  add vc, 3
  ld v7, v1
  sub v7, vc             ; VF = 1 when the ball is at or below the paddle centre
  se vf, 1
  jp aiup
  call aidown
  jp ballmove
aiup:
  call aiupr
ballmove:
  ld i, ball
  add v0, v2
  add v1, v3
  se v1, ${PONG_TOP}
  jp ybot
  call flipy
ybot:
  se v1, ${PONG_BOTTOM}
  jp paint
  call flipy
paint:
  drw v0, v1, 1
  se vf, 1
  jp edges
  drw v0, v1, 1          ; ball hit a paddle: undo, bounce, step back out
  call flipx
  add v0, v2
  drw v0, v1, 1
edges:
  se v0, 0
  jp rside
  jp aiscores
rside:
  se v0, 63
  jp wait
  jp playerscores
wait:
  ld v7, 2
  ld dt, v7
pause:
  ld v7, dt
  se v7, 0
  jp pause
  jp frame
aiscores:
  add vb, 1
  jp scored
playerscores:
  add va, 1
scored:
  se va, ${PONG_WIN_SCORE}
  jp chkb
  jp over
chkb:
  se vb, ${PONG_WIN_SCORE}
  jp serve
over:
  cls
  call scoreboard
done:
  jp done
scoreboard:
  ld v7, 22
  ld f, va
  drw v7, vd, 5
  ld v7, 38
  ld f, vb
  drw v7, vd, 5
  ret
up:
  se v4, ${PADDLE_MIN_Y}
  jp upgo
  ret
upgo:
  drw v8, v4, ${PADDLE_H}
  sub v4, v6
  drw v8, v4, ${PADDLE_H}
  ret
down:
  se v4, ${PADDLE_MAX_Y}
  jp downgo
  ret
downgo:
  drw v8, v4, ${PADDLE_H}
  add v4, v6
  drw v8, v4, ${PADDLE_H}
  ret
aiupr:
  se v5, ${PADDLE_MIN_Y}
  jp aiupgo
  ret
aiupgo:
  drw v9, v5, ${PADDLE_H}
  sub v5, v6
  drw v9, v5, ${PADDLE_H}
  ret
aidown:
  se v5, ${PADDLE_MAX_Y}
  jp aidowngo
  ret
aidowngo:
  drw v9, v5, ${PADDLE_H}
  add v5, v6
  drw v9, v5, ${PADDLE_H}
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
paddle:
  db 0x80, 0x80, 0x80, 0x80, 0x80, 0x80
ball:
  db 0x80
`;
