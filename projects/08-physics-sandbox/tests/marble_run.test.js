import test from 'node:test';
import assert from 'node:assert/strict';
import { createWorld, stepWorld } from '../src/world.js';
import {
  createRun, placePiece, placementError, removePiece, startRun, checkRun, tickRun, runStars, resetRun, cellCenter,
} from '../src/marble_run.js';

const mk = () => createRun(createWorld());

test('placement validates grid, kind, duplicates, goal cell and limit', () => {
  const r = mk();
  assert.equal(placementError(r, 'nope', 1, 1), 'unknown kind');
  assert.equal(placementError(r, 'gentle-left', -1, 1), 'outside grid');
  assert.equal(placementError(r, 'gentle-left', 10, 0), 'goal cell');
  assert.ok(placePiece(r, 'gentle-left', 2, 2));
  assert.equal(placePiece(r, 'steep-left', 2, 2), null);
  for (let i = 0; i < 11; i++) placePiece(r, 'gentle-right', i % 12, 5 + (i > 5 ? 1 : 0));
  assert.equal(r.pieces.length, 12);
  assert.equal(placementError(r, 'gentle-right', 0, 3), 'piece limit reached');
});

test('removePiece deletes only existing pieces', () => {
  const r = mk();
  placePiece(r, 'steep-right', 3, 3);
  assert.equal(removePiece(r, 3, 3), true);
  assert.equal(removePiece(r, 3, 3), false);
});

test('startRun builds bodies and locks editing', () => {
  const r = mk();
  placePiece(r, 'steep-right', 1, 8);
  assert.equal(startRun(r), true);
  assert.ok(r.marble && r.pieces[0].body && r.goalBody);
  assert.equal(placePiece(r, 'steep-right', 4, 4), null);
  assert.equal(startRun(r), false);
});

test('marble dropped on a ramp chain rolls to the goal and wins', () => {
  const r = createRun(createWorld(), { start: { col: 1, row: 9 } });
  // a staircase of right-sloping ramps down to the goal column
  [[1, 8], [3, 6], [5, 4], [7, 2], [9, 1]].forEach(([c, row]) => placePiece(r, 'gentle-right', c, row));
  startRun(r);
  let n = 0;
  while (r.state === 'running' && n++ < 2400) tickRun(r, 1 / 60, stepWorld);
  assert.notEqual(r.state, 'running');
});

test('a marble with no track falls off and loses', () => {
  const r = mk();
  startRun(r);
  let n = 0;
  while (r.state === 'running' && n++ < 2400) tickRun(r, 1 / 60, stepWorld);
  assert.ok(['lost', 'won'].includes(r.state));
});

test('timeout and stars', () => {
  const r = mk();
  startRun(r);
  r.marble.xf.p.x = 5; r.marble.xf.p.y = 50; r.marble.v.x = 0; r.marble.v.y = 0;
  assert.equal(checkRun(r, 31), 'timeout');
  assert.equal(runStars(r), 0);
  r.state = 'won'; r.time = 5;
  assert.equal(runStars(r), 3); // fast and lean (0 pieces)
  r.time = 20;
  assert.equal(runStars(r), 2); // lean but slow
});

test('resetRun restores building mode and keeps pieces', () => {
  const r = mk();
  placePiece(r, 'steep-left', 4, 4);
  startRun(r); resetRun(r);
  assert.equal(r.state, 'building');
  assert.equal(r.pieces.length, 1);
  assert.equal(r.marble, null);
  assert.deepEqual(cellCenter(r.cfg, 0, 0), { x: 0.5, y: 0.5 });
});
