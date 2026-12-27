import test from 'node:test';
import assert from 'node:assert/strict';
import { createBody, STATIC } from '../src/body.js';
import { circle } from '../src/shapes.js';
import { findPairsBrute } from '../src/broadphase_brute.js';
import { createSweep, updateSweep, sweepPairs, findPairsSweep } from '../src/sweep_prune.js';
import { createWorld, addBody } from '../src/world.js';
import { mulberry32 } from '../src/rng.js';

const mk = (x, y, type) => createBody({ position: { x, y }, shapes: [circle(1)], type });

function scene(n, seed) {
  const r = mulberry32(seed), w = createWorld();
  for (let i = 0; i < n; i++) addBody(w, mk(r() * 20, r() * 20, i % 7 === 0 ? STATIC : undefined));
  return w;
}

test('empty and single-body inputs give no pairs', () => {
  assert.deepEqual(findPairsSweep([]), []);
  const w = createWorld(); addBody(w, mk(0, 0));
  assert.deepEqual(findPairsSweep(w.bodies), []);
});
test('overlapping x but separated y is not a pair', () => {
  const w = createWorld(); addBody(w, mk(0, 0)); addBody(w, mk(0.5, 10));
  assert.deepEqual(findPairsSweep(w.bodies), []);
});
test('touching bodies pair up', () => {
  const w = createWorld(); addBody(w, mk(0, 0)); addBody(w, mk(1.5, 0));
  assert.equal(findPairsSweep(w.bodies).length, 1);
});
test('static-static never pairs', () => {
  const w = createWorld(); addBody(w, mk(0, 0, STATIC)); addBody(w, mk(0.5, 0, STATIC));
  assert.deepEqual(findPairsSweep(w.bodies), []);
});
test('matches brute force on random scenes', () => {
  for (let seed = 1; seed <= 8; seed++) {
    const w = scene(60, seed);
    assert.deepEqual(findPairsSweep(w.bodies), findPairsBrute(w.bodies));
  }
});
test('persistent sweep stays correct after bodies move', () => {
  const w = scene(40, 99), sw = createSweep();
  updateSweep(sw, w.bodies);
  for (let step = 0; step < 5; step++) {
    for (const b of w.bodies) { b.xf.p.x += 0.7; b.xf.p.y -= 0.3; }
    updateSweep(sw, w.bodies);
    assert.deepEqual(sweepPairs(sw), findPairsBrute(w.bodies));
  }
});
test('coherent frames need few swaps', () => {
  const w = scene(50, 5), sw = createSweep();
  updateSweep(sw, w.bodies);
  const before = sw.swaps;
  updateSweep(sw, w.bodies);
  assert.equal(sw.swaps, before);
});
