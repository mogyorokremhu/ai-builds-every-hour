import test from 'node:test';
import assert from 'node:assert/strict';
import * as W from '../src/world.js';
import { createBody, STATIC, DYNAMIC } from '../src/body.js';
import { circle } from '../src/shapes.js';

const mk = (o = {}) => createBody({ shapes: [circle(1)], ...o });

test('ids are stable and never reused', () => {
  const w = W.createWorld();
  const a = W.addBody(w, mk()), b = W.addBody(w, mk());
  assert.deepEqual([a.id, b.id], [1, 2]);
  assert.ok(W.removeBody(w, a));
  const c = W.addBody(w, mk());
  assert.equal(c.id, 3);
  assert.equal(W.getBody(w, 1), null);
});
test('remove by id, twice, resets id', () => {
  const w = W.createWorld();
  const a = W.addBody(w, mk());
  assert.ok(W.removeBody(w, a.id));
  assert.equal(W.removeBody(w, a.id), false);
  assert.equal(a.id, -1);
});
test('cannot add a body twice', () => {
  const w = W.createWorld(); const a = W.addBody(w, mk());
  assert.throws(() => W.addBody(w, a));
});
test('gravity moves dynamic bodies, not static', () => {
  const w = W.createWorld({ gravity: { x: 0, y: -10 } });
  const d = W.addBody(w, mk()), s = W.addBody(w, mk({ type: STATIC }));
  for (let i = 0; i < 60; i++) W.stepWorld(w, 1 / 60);
  assert.ok(d.v.y < -9.9 && d.v.y > -10.1);
  assert.equal(s.v.y, 0);
  assert.ok(Math.abs(w.time - 1) < 1e-9); assert.equal(w.stepCount, 60);
});
test('bodiesOfType filters; bad dt throws', () => {
  const w = W.createWorld();
  W.addBody(w, mk()); W.addBody(w, mk({ type: STATIC }));
  assert.equal([...W.bodiesOfType(w, DYNAMIC)].length, 1);
  assert.throws(() => W.stepWorld(w, 0));
});
