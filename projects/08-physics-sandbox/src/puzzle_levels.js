// Phase 19.4: physics puzzle levels with goals. A level is data: a static setup, a budget of pieces the
// player may drop, and a goal (ball in a zone, object kept above a line, or tower height). The puzzle
// object builds the level, tracks the player's pieces and evaluates the goal each frame.
import { addBody } from './world.js';
import { createBody, DYNAMIC, STATIC } from './body.js';
import { box, circle } from './shapes.js';

/** Goal kinds: evaluate(puzzle) -> true when satisfied this frame. */
export const GOAL_KINDS = Object.freeze({
  'reach-zone': (pz, g) => {
    const p = pz.targets[g.target].xf.p;
    return p.x >= g.zone.x0 && p.x <= g.zone.x1 && p.y >= g.zone.y0 && p.y <= g.zone.y1;
  },
  'stay-above': (pz, g) => pz.targets[g.target].xf.p.y >= g.y,
  'tower-height': (pz, g) => Math.max(...pz.pieces.map((b) => b.xf.p.y), 0) >= g.height,
});

/** The built-in levels. `statics` are [x, y, halfW, halfH, angle]; `targets` are named dynamic circles. */
export const LEVELS = Object.freeze([
  {
    id: 'drop-in-cup', name: 'Drop in the cup', budget: 2, holdSeconds: 1, timeLimit: 15,
    statics: [[5, 0, 6, 0.2, 0], [7, 0.5, 0.1, 0.5, 0], [9, 0.5, 0.1, 0.5, 0]],
    targets: { ball: { x: 2, y: 4, r: 0.25 } },
    goal: { kind: 'reach-zone', target: 'ball', zone: { x0: 7.3, x1: 8.7, y0: 0, y1: 1.2 } },
  },
  {
    id: 'hold-the-line', name: 'Hold the line', budget: 3, holdSeconds: 3, timeLimit: 10,
    statics: [[5, 0, 6, 0.2, 0]],
    targets: { ball: { x: 5, y: 3, r: 0.3 } },
    goal: { kind: 'stay-above', target: 'ball', y: 1.5 },
  },
  {
    id: 'sky-tower', name: 'Sky tower', budget: 6, holdSeconds: 2, timeLimit: 20,
    statics: [[5, 0, 4, 0.2, 0]],
    targets: {},
    goal: { kind: 'tower-height', height: 3 },
  },
]);

/** Build a puzzle from a level definition inside a world. */
export function createPuzzle(world, level) {
  const puzzle = { world, level, targets: {}, pieces: [], state: 'playing', time: 0, held: 0 };
  for (const [x, y, hw, hh, a] of level.statics) {
    addBody(world, createBody({ type: STATIC, position: { x, y }, angle: a, shapes: [box(hw, hh)] }));
  }
  for (const [name, t] of Object.entries(level.targets)) {
    puzzle.targets[name] = addBody(world, createBody({
      type: DYNAMIC, position: { x: t.x, y: t.y }, shapes: [circle(t.r)], density: 1,
    }));
  }
  return puzzle;
}

/** Pieces the player may still drop. */
export const piecesLeft = (pz) => pz.level.budget - pz.pieces.length;

/** Drop a crate at (x,y); returns the body or null when out of budget or the puzzle is over. */
export function dropPiece(pz, x, y, size = 0.4) {
  if (pz.state !== 'playing' || piecesLeft(pz) <= 0) return null;
  const b = addBody(pz.world, createBody({
    type: DYNAMIC, position: { x, y }, shapes: [box(size, size)], density: 1,
  }));
  pz.pieces.push(b);
  return b;
}

/** Advance bookkeeping after the world stepped dt. The goal must hold for `holdSeconds` in a row to win. */
export function checkPuzzle(pz, dt) {
  if (pz.state !== 'playing') return pz.state;
  pz.time += dt;
  const { goal, holdSeconds, timeLimit } = pz.level;
  if (GOAL_KINDS[goal.kind](pz, goal)) pz.held += dt; else pz.held = 0;
  if (pz.held >= holdSeconds) pz.state = 'solved';
  else if (pz.time >= timeLimit) pz.state = 'failed';
  return pz.state;
}

/** Stars: 3 when solved using at most half the budget, 2 when solved, 0 otherwise. */
export function puzzleStars(pz) {
  if (pz.state !== 'solved') return 0;
  return pz.pieces.length <= Math.ceil(pz.level.budget / 2) ? 3 : 2;
}
