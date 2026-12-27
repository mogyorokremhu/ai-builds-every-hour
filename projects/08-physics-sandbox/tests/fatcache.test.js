import test from 'node:test';
import assert from 'node:assert/strict';
import { createWorld, addBody, removeBody } from '../src/world.js';
import { createBody } from '../src/body.js';
import { circle } from '../src/shapes.js';
import { createFatCache, refreshBody, refreshWorld, fatBox } from '../src/fatcache.js';
import { containsBox } from '../src/aabb.js';
import { bodyAABB } from '../src/broadphase_brute.js';

const mk = (x = 0) => createBody({ position: { x, y: 0 }, shapes: [circle(1)] });

test('first refresh creates a fat box containing the tight box', () => {
  const w = createWorld(), c = createFatCache(0.2);
  const b = addBody(w, mk());
  assert.equal(refreshBody(c, b), true);
  assert.ok(containsBox(fatBox(c, b), bodyAABB(b)));
  assert.ok(Math.abs(fatBox(c, b).max.x - 1.2) < 1e-9);
});
test('small motion keeps the cached box, big motion re-fattens', () => {
  const w = createWorld(), c = createFatCache(0.5);
  const b = addBody(w, mk());
  refreshBody(c, b);
  b.xf.p.x = 0.3;
  assert.equal(refreshBody(c, b), false);
  b.xf.p.x = 2;
  assert.equal(refreshBody(c, b), true);
  assert.equal(c.moves, 2);
});
test('velocity extends the fat box in the motion direction', () => {
  const w = createWorld(), c = createFatCache(0.1, 2);
  const b = addBody(w, createBody({ shapes: [circle(1)], linearVelocity: { x: 60, y: 0 } }));
  refreshBody(c, b, 1 / 60);
  const f = fatBox(c, b);
  assert.ok(Math.abs(f.max.x - 3.1) < 1e-9);
  assert.ok(Math.abs(f.min.x + 1.1) < 1e-9);
});
test('refreshWorld reports changes and drops removed bodies', () => {
  const w = createWorld(), c = createFatCache();
  const a = addBody(w, mk()), b = addBody(w, mk(5));
  assert.deepEqual(refreshWorld(c, w), [a.id, b.id]);
  assert.deepEqual(refreshWorld(c, w), []);
  removeBody(w, a);
  refreshWorld(c, w);
  assert.equal(c.boxes.size, 1);
});
