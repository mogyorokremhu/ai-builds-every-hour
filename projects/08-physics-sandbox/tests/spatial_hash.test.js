import test from 'node:test';
import assert from 'node:assert/strict';
import { createBody, STATIC } from '../src/body.js';
import { circle } from '../src/shapes.js';
import { findPairsBrute } from '../src/broadphase_brute.js';
import { createGrid, fillGrid, cellRange, findPairsGrid, suggestCellSize } from '../src/spatial_hash.js';
import { createWorld, addBody } from '../src/world.js';
import { mulberry32 } from '../src/rng.js';

const mk = (x, y, r = 1, type) => createBody({ position: { x, y }, shapes: [circle(r)], type });

function scene(n, seed, size = 20) {
  const r = mulberry32(seed), w = createWorld();
  for (let i = 0; i < n; i++) addBody(w, mk(r() * size, r() * size, 0.5 + r(), i % 7 === 0 ? STATIC : undefined));
  return w;
}

test('rejects non-positive cell size', () => {
  assert.throws(() => createGrid(0), RangeError);
});
test('cellRange handles negative coordinates', () => {
  const g = createGrid(2);
  assert.deepEqual(cellRange(g, { min: { x: -3, y: -1 }, max: { x: 1, y: 1 } }), [-2, 0, -1, 0]);
});
test('big body is registered in many cells', () => {
  const w = createWorld(); addBody(w, mk(0, 0, 5));
  const g = fillGrid(createGrid(2), w.bodies);
  assert.ok(g.cells.size >= 25);
});
test('pair spanning several shared cells is reported once', () => {
  const w = createWorld(); addBody(w, mk(0, 0, 4)); addBody(w, mk(1, 0, 4));
  assert.equal(findPairsGrid(w.bodies, 1).length, 1);
});
test('far apart bodies do not pair', () => {
  const w = createWorld(); addBody(w, mk(0, 0)); addBody(w, mk(50, 50));
  assert.deepEqual(findPairsGrid(w.bodies, 2), []);
});
test('same-cell but non-overlapping boxes are filtered', () => {
  const w = createWorld(); addBody(w, mk(0, 0, 0.2)); addBody(w, mk(3, 3, 0.2));
  assert.deepEqual(findPairsGrid(w.bodies, 100), []);
});
test('matches brute force across cell sizes and seeds', () => {
  for (let seed = 1; seed <= 6; seed++) {
    const w = scene(70, seed);
    for (const cs of [0.7, 2, 5, undefined]) {
      assert.deepEqual(findPairsGrid(w.bodies, cs), findPairsBrute(w.bodies));
    }
  }
});
test('suggestCellSize scales with body size', () => {
  const small = createWorld(); addBody(small, mk(0, 0, 0.5));
  const big = createWorld(); addBody(big, mk(0, 0, 3));
  assert.ok(suggestCellSize(big.bodies) > suggestCellSize(small.bodies));
});
