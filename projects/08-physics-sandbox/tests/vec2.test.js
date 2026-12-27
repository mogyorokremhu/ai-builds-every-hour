import test from 'node:test';
import assert from 'node:assert/strict';
import * as V from '../src/vec2.js';
import * as R from '../src/rot2.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} !~ ${b}`);

test('basic arithmetic', () => {
  assert.deepEqual(V.add(V.vec(1, 2), V.vec(3, 4)), { x: 4, y: 6 });
  assert.deepEqual(V.sub(V.vec(1, 2), V.vec(3, 4)), { x: -2, y: -2 });
  assert.deepEqual(V.scale(V.vec(1, -2), 3), { x: 3, y: -6 });
  assert.equal(V.dot(V.vec(1, 2), V.vec(3, 4)), 11);
  assert.equal(V.cross(V.vec(1, 0), V.vec(0, 1)), 1);
});

test('scalar cross products', () => {
  assert.deepEqual(V.crossSV(2, V.vec(1, 0)), { x: -0, y: 2 });
  assert.deepEqual(V.crossVS(V.vec(1, 0), 2), { x: 0, y: -2 });
});

test('length, distance, normalize', () => {
  assert.equal(V.length(V.vec(3, 4)), 5);
  assert.equal(V.distance(V.vec(0, 0), V.vec(3, 4)), 5);
  near(V.length(V.normalize(V.vec(10, -7))), 1);
  assert.deepEqual(V.normalize(V.ZERO), { x: 0, y: 0 });
});

test('perp, lerp, project, reflect, clampLength', () => {
  assert.deepEqual(V.perp(V.vec(1, 0)), { x: -0, y: 1 });
  assert.deepEqual(V.lerp(V.vec(0, 0), V.vec(10, 20), 0.5), { x: 5, y: 10 });
  assert.deepEqual(V.project(V.vec(3, 4), V.vec(2, 0)), { x: 3, y: 0 });
  assert.deepEqual(V.reflect(V.vec(1, -1), V.vec(0, 1)), { x: 1, y: 1 });
  near(V.length(V.clampLength(V.vec(30, 40), 5)), 5);
  assert.deepEqual(V.clampLength(V.vec(1, 1), 5), { x: 1, y: 1 });
  assert.ok(V.equals(V.vec(1, 1), V.vec(1 + 1e-12, 1)));
});

test('rotation basics', () => {
  const r = R.rot(Math.PI / 2);
  const v = R.rotate(r, V.vec(1, 0));
  near(v.x, 0); near(v.y, 1);
  const back = R.rotateInv(r, v);
  near(back.x, 1); near(back.y, 0);
  near(R.angleOf(R.rot(1.2)), 1.2);
});

test('rotation composition and inverse', () => {
  const a = R.rot(0.7), b = R.rot(0.4);
  near(R.angleOf(R.mul(a, b)), 1.1);
  near(R.angleOf(R.mulInv(a, R.mul(a, b))), 0.4);
  near(R.angleOf(R.mul(a, R.inverse(a))), 0);
});

test('integrate stays unit length and tracks angle', () => {
  let r = R.IDENTITY;
  for (let i = 0; i < 6000; i++) r = R.integrate(r, 1, 1 / 600);
  near(Math.hypot(r.s, r.c), 1);
  near(R.angleOf(r), 10 - 4 * Math.PI, 0.01);
});

test('nlerp endpoints and midpoint', () => {
  const a = R.rot(0), b = R.rot(Math.PI / 2);
  near(R.angleOf(R.nlerp(a, b, 0)), 0);
  near(R.angleOf(R.nlerp(a, b, 1)), Math.PI / 2);
  near(R.angleOf(R.nlerp(a, b, 0.5)), Math.PI / 4);
});
