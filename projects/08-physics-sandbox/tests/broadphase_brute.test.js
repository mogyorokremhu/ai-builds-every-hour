import test from 'node:test';
import assert from 'node:assert/strict';
import { createWorld, addBody } from '../src/world.js';
import { createBody, STATIC, KINEMATIC } from '../src/body.js';
import { circle, box } from '../src/shapes.js';
import { findPairsBrute, worldPairsBrute, bodyAABB, canPair } from '../src/broadphase_brute.js';
import { fatten } from '../src/aabb.js';

const mk = (x, y, o = {}) => createBody({ position: { x, y }, shapes: [circle(1)], ...o });

test('overlapping circles pair, distant ones do not', () => {
  const w = createWorld();
  addBody(w, mk(0, 0)); addBody(w, mk(1.5, 0)); addBody(w, mk(10, 0));
  assert.deepEqual(worldPairsBrute(w), [[1, 2]]);
});
test('static-static and kinematic-static never pair', () => {
  const w = createWorld();
  addBody(w, mk(0, 0, { type: STATIC })); addBody(w, mk(0.5, 0, { type: STATIC }));
  addBody(w, mk(0.2, 0, { type: KINEMATIC }));
  assert.deepEqual(worldPairsBrute(w), []);
});
test('dynamic pairs with static', () => {
  const w = createWorld();
  addBody(w, mk(0, 0, { type: STATIC })); addBody(w, mk(1, 0));
  assert.deepEqual(worldPairsBrute(w), [[1, 2]]);
  assert.ok(canPair(w.bodies[0], w.bodies[1]));
});
test('multi-shape body AABB is the union', () => {
  const b = createBody({ shapes: [circle(1, { x: -3, y: 0 }), box(1, 1, { x: 3, y: 0 })] });
  const a = bodyAABB(b);
  assert.deepEqual([a.min.x, a.max.x], [-4, 4]);
});
test('custom fattened boxes add pairs; touching counts', () => {
  const w = createWorld();
  addBody(w, mk(0, 0)); addBody(w, mk(2, 0)); addBody(w, mk(4.5, 0));
  assert.deepEqual(worldPairsBrute(w), [[1, 2]]);
  assert.deepEqual(findPairsBrute(w.bodies, (b) => fatten(bodyAABB(b), 0.5)), [[1, 2], [2, 3]]);
});
test('bodies without shapes are skipped; output sorted', () => {
  const w = createWorld();
  addBody(w, createBody({})); addBody(w, mk(0, 0)); addBody(w, mk(0.1, 0));
  assert.deepEqual(findPairsBrute(w.bodies), [[2, 3]]);
});
