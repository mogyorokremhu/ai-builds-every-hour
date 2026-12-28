import test from 'node:test';
import assert from 'node:assert/strict';
import { pairKey, cacheImpulses, loadImpulses, applyWarmStart } from '../src/warm_start.js';
import { solveNormals } from '../src/normal_solver.js';
import { buildContactConstraint } from '../src/contact_constraint.js';
import { createBody, STATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const near = (a, b, e = 1e-6) => assert.ok(Math.abs(a - b) < e, `${a} != ${b}`);
const scene = () => {
  const g = createBody({ type: STATIC, shapes: [box(5, 0.5)] });
  const d = createBody({ position: { x: 0, y: 0.5 }, linearVelocity: { x: 0, y: -3 }, shapes: [box(0.5)] });
  g.id = 1; d.id = 2;
  const m = { normal: { x: 0, y: 1 }, points: [-0.5, 0.5].map((x, i) => ({ point: { x, y: 0 }, separation: -0.01, id: 10 + i })) };
  return { g, d, c: buildContactConstraint(g, d, m) };
};
// buildContactConstraint drops ids, so restore them like the world will
const withIds = (c) => { c.points.forEach((p, i) => (p.id = 10 + i)); return c; };

test('pairKey ignores order', () => {
  assert.equal(pairKey({ id: 1 }, { id: 2 }), pairKey({ id: 2 }, { id: 1 }));
});

test('cache then load restores scaled impulses by id', () => {
  const { c } = scene(); withIds(c);
  solveNormals([c], 20);
  const cache = cacheImpulses([c]);
  const s2 = scene(); withIds(s2.c);
  const r = loadImpulses([s2.c], cache, 0.5);
  assert.equal(r.matched, 2);
  near(s2.c.points[0].normalImpulse, c.points[0].normalImpulse * 0.5);
});

test('unmatched ids start at zero', () => {
  const { c } = scene(); withIds(c);
  c.points[0].normalImpulse = 4;
  const cache = cacheImpulses([c]);
  const s2 = scene(); s2.c.points.forEach((p, i) => (p.id = 99 + i));
  const r = loadImpulses([s2.c], cache);
  assert.deepEqual(r, { matched: 0, fresh: 2 });
  assert.equal(s2.c.points[0].normalImpulse, 0);
});

test('tangent impulse flips sign when body order flips', () => {
  const { c, g, d } = scene(); withIds(c);
  g.id = 2; d.id = 1; // A has the larger id when cached
  c.points[0].tangentImpulse = 2;
  const cache = cacheImpulses([c]);
  const s2 = scene(); withIds(s2.c); // now A has the smaller id
  loadImpulses([s2.c], cache, 1);
  near(s2.c.points[0].tangentImpulse, -2);
});

test('warm start applies impulses to velocities', () => {
  const { d, c } = scene();
  c.points.forEach((p) => (p.normalImpulse = d.mass * 1.5));
  applyWarmStart([c]);
  near(d.v.y, -3 + 3 * 1.0 * 1, 1e-6);
});

test('warm-started solve converges in fewer iterations', () => {
  const a = scene(); withIds(a.c);
  const cold = solveNormals([a.c], 50, 1e-9);
  const cache = cacheImpulses([a.c]);
  const b = scene(); withIds(b.c);
  loadImpulses([b.c], cache, 1);
  applyWarmStart([b.c]);
  b.d.v.y = -3; // new frame: same approach speed, but the stored impulse already cancels it
  const warm = solveNormals([b.c], 50, 1e-9);
  assert.ok(warm <= cold, `${warm} vs ${cold}`);
});
