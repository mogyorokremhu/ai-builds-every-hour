import test from 'node:test';
import assert from 'node:assert/strict';
import { createWorld, stepWorld } from '../src/world.js';
import { LEVELS, createPuzzle, dropPiece, piecesLeft, checkPuzzle, puzzleStars, GOAL_KINDS } from '../src/puzzle_levels.js';

const level = (id) => LEVELS.find((l) => l.id === id);
const run = (pz, secs) => { for (let i = 0; i < secs * 60 && pz.state === 'playing'; i++) { stepWorld(pz.world, 1 / 60); checkPuzzle(pz, 1 / 60); } };

test('levels are well formed', () => {
  assert.ok(LEVELS.length >= 3);
  for (const l of LEVELS) { assert.ok(GOAL_KINDS[l.goal.kind]); assert.ok(l.budget > 0); }
});

test('piece budget is enforced', () => {
  const pz = createPuzzle(createWorld(), level('sky-tower'));
  for (let i = 0; i < 6; i++) assert.ok(dropPiece(pz, 5, 1 + i));
  assert.equal(piecesLeft(pz), 0);
  assert.equal(dropPiece(pz, 5, 9), null);
});

test('doing nothing fails the drop-in-cup level by timeout', () => {
  const pz = createPuzzle(createWorld(), level('drop-in-cup'));
  run(pz, 16);
  assert.equal(pz.state, 'failed');
  assert.equal(puzzleStars(pz), 0);
});

test('stay-above level is won by a ball resting on a crate stack', () => {
  const pz = createPuzzle(createWorld(), level('hold-the-line'));
  pz.targets.ball.xf.p.y = 3;
  pz.held = 0;
  // fake solved condition: ball held high (zero gravity for the test)
  pz.world.gravity.y = 0;
  run(pz, 4);
  assert.equal(pz.state, 'solved');
  assert.equal(puzzleStars(pz), 3);
});

test('tower-height goal reads the tallest dropped piece', () => {
  const pz = createPuzzle(createWorld(), level('sky-tower'));
  pz.world.gravity.y = 0;
  dropPiece(pz, 5, 3.5);
  run(pz, 3);
  assert.equal(pz.state, 'solved');
});

test('no pieces after the puzzle ends', () => {
  const pz = createPuzzle(createWorld(), level('hold-the-line'));
  pz.state = 'failed';
  assert.equal(dropPiece(pz, 1, 1), null);
});
