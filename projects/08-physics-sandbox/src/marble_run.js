// Phase 19.3: marble run builder. Players place ramp pieces on a grid; the builder validates the layout
// (no overlaps, each ramp must slope downhill), builds static ramp bodies, drops a marble from the start
// and detects when it reaches the goal cup or falls off the course. Stepping is left to the caller.
import { addBody, removeBody } from './world.js';
import { createBody, DYNAMIC, STATIC } from './body.js';
import { box, circle } from './shapes.js';

export const RUN_DEFAULTS = Object.freeze({
  cell: 1,                 // grid cell size in metres
  cols: 12, rows: 10,      // grid size (row 0 is the bottom)
  rampLength: 1.8, rampThickness: 0.08,
  marbleRadius: 0.16,
  maxPieces: 12,
  goal: { col: 10, row: 0 }, start: { col: 1, row: 9 },
  timeLimit: 30,
});

/** Ramp kinds: angle in radians (positive slopes up to the right). "left" pieces carry the marble leftwards. */
export const RAMP_KINDS = Object.freeze({
  'steep-right': -0.6, 'gentle-right': -0.25, 'gentle-left': 0.25, 'steep-left': 0.6,
});

/** World-space centre of a grid cell. */
export const cellCenter = (cfg, col, row) => ({ x: (col + 0.5) * cfg.cell, y: (row + 0.5) * cfg.cell });

/** Create an empty run with no pieces. */
export function createRun(world, opts = {}) {
  const cfg = { ...RUN_DEFAULTS, ...opts };
  return { world, cfg, pieces: [], marble: null, state: 'building', time: 0, goalBody: null };
}

/** Why a piece cannot be placed at (col,row), or null if it is fine. */
export function placementError(run, kind, col, row) {
  const { cfg } = run;
  if (!(kind in RAMP_KINDS)) return 'unknown kind';
  if (run.state !== 'building') return 'run already started';
  if (col < 0 || row < 0 || col >= cfg.cols || row >= cfg.rows) return 'outside grid';
  if (run.pieces.length >= cfg.maxPieces) return 'piece limit reached';
  if (run.pieces.some((p) => p.col === col && p.row === row)) return 'cell occupied';
  if (col === cfg.goal.col && row === cfg.goal.row) return 'goal cell';
  return null;
}

/** Place a ramp piece. Returns the piece or null (see placementError for the reason). */
export function placePiece(run, kind, col, row) {
  if (placementError(run, kind, col, row)) return null;
  const piece = { kind, col, row, angle: RAMP_KINDS[kind], body: null };
  run.pieces.push(piece);
  return piece;
}

/** Remove the piece at a cell. Returns true if something was removed. */
export function removePiece(run, col, row) {
  if (run.state !== 'building') return false;
  const i = run.pieces.findIndex((p) => p.col === col && p.row === row);
  if (i < 0) return false;
  run.pieces.splice(i, 1);
  return true;
}

/** Build the static bodies (ramps, goal cup) and drop the marble at the start cell. */
export function startRun(run) {
  if (run.state !== 'building') return false;
  const { cfg, world } = run;
  for (const p of run.pieces) {
    const c = cellCenter(cfg, p.col, p.row);
    p.body = addBody(world, createBody({
      type: STATIC, position: c, angle: p.angle, shapes: [box(cfg.rampLength / 2, cfg.rampThickness)],
    }));
  }
  const g = cellCenter(cfg, cfg.goal.col, cfg.goal.row);
  run.goalBody = addBody(world, createBody({
    type: STATIC, position: { x: g.x, y: 0.05 }, shapes: [box(cfg.cell / 2, 0.05)],
  }));
  const s = cellCenter(cfg, cfg.start.col, cfg.start.row);
  run.marble = addBody(world, createBody({
    type: DYNAMIC, position: { x: s.x, y: s.y + 0.4 }, shapes: [circle(cfg.marbleRadius)], density: 2,
  }));
  run.state = 'running'; run.time = 0;
  return true;
}

/** Is the marble inside the goal cell? */
export function inGoal(run) {
  const p = run.marble.xf.p, { cfg } = run;
  return Math.floor(p.x / cfg.cell) === cfg.goal.col && p.y < (cfg.goal.row + 1) * cfg.cell;
}

/** Has the marble left the course (below the floor or outside the side walls)? */
export function outOfBounds(run) {
  const p = run.marble.xf.p, { cfg } = run;
  return p.y < -1 || p.x < -1 || p.x > cfg.cols * cfg.cell + 1;
}

/** Advance bookkeeping after the caller stepped the world by dt: win, fall-off and time-out detection. */
export function checkRun(run, dt) {
  if (run.state !== 'running') return run.state;
  run.time += dt;
  if (inGoal(run)) run.state = 'won';
  else if (outOfBounds(run)) run.state = 'lost';
  else if (run.time >= run.cfg.timeLimit) run.state = 'timeout';
  return run.state;
}

/** Star rating: 3 for a fast run with few pieces, 2 for a finish, 1 for a slow finish, 0 if not won. */
export function runStars(run) {
  if (run.state !== 'won') return 0;
  const fast = run.time <= run.cfg.timeLimit * 0.3, lean = run.pieces.length <= Math.ceil(run.cfg.maxPieces / 2);
  return fast && lean ? 3 : (fast || lean ? 2 : 1);
}

/** Reset back to building mode, removing the physical bodies but keeping the placed pieces. */
export function resetRun(run) {
  for (const p of run.pieces) { if (p.body) removeBody(run.world, p.body); p.body = null; }
  if (run.goalBody) removeBody(run.world, run.goalBody);
  if (run.marble) removeBody(run.world, run.marble);
  run.goalBody = null; run.marble = null; run.state = 'building'; run.time = 0;
}

/** Advance one frame with the caller's stepper and return the resulting state. */
export function tickRun(run, dt, stepFn) {
  if (run.state !== 'running') return run.state;
  stepFn(run.world, dt);
  return checkRun(run, dt);
}
