import test from 'node:test';
import assert from 'node:assert/strict';
import { solveNormalOnce, solveNormals } from '../src/normal_solver.js';
import { buildContactConstraint, pointVelocity } from '../src/contact_constraint.js';
import { createBody, STATIC } from '../src/body.js';
import { circle, box } from '../src/shapes.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} != ${b}`);
const manifold = (pts) => ({ normal: { x: 0, y: 1 }, points: pts.map((x) => ({ point: { x, y: 0 }, separation: -0.01 })) });

test('falling box stops against static ground (inelastic)', () => {
  const g = createBody({ type: STATIC, shapes: [box(5, 0.5)] });
  const d = createBody({ position: { x: 0, y: 0.5 }, linearVelocity: { x: 0, y: -3 }, shapes: [box(0.5)] });
  const c = buildContactConstraint(g, d, manifold([-0.5, 0.5]));
  solveNormals([c], 20);
  near(d.v.y, 0, 1e-6);
  assert.ok(c.points.every((p) => p.normalImpulse >= 0));
  near(c.points[0].normalImpulse + c.points[1].normalImpulse, d.mass * 3, 1e-5);
});

test('separating bodies receive no pulling impulse', () => {
  const g = createBody({ type: STATIC, shapes: [box(5, 0.5)] });
  const d = createBody({ position: { x: 0, y: 0.5 }, linearVelocity: { x: 0, y: 2 }, shapes: [box(0.5)] });
  const c = buildContactConstraint(g, d, manifold([0]));
  solveNormalOnce(c);
  assert.equal(c.points[0].normalImpulse, 0);
  near(d.v.y, 2);
});

test('equal circles head-on exchange velocities-reduced-mass impulse', () => {
  const a = createBody({ position: { x: 0, y: 0 }, linearVelocity: { x: 0, y: 2 }, shapes: [circle(1)] });
  const b = createBody({ position: { x: 0, y: 2 }, linearVelocity: { x: 0, y: -2 }, shapes: [circle(1)] });
  const c = buildContactConstraint(a, b, { normal: { x: 0, y: 1 }, points: [{ point: { x: 0, y: 1 }, separation: 0 }] });
  solveNormalOnce(c);
  near(a.v.y, 0); near(b.v.y, 0);
  near(pointVelocity(a, c.points[0].rA).y, pointVelocity(b, c.points[0].rB).y);
});

test('bias target velocity and early convergence exit', () => {
  const g = createBody({ type: STATIC, shapes: [box(5, 0.5)] });
  const d = createBody({ position: { x: 0, y: 0.5 }, shapes: [box(0.5)] });
  const c = buildContactConstraint(g, d, manifold([0]));
  c.points[0].bias = 1.5;
  const used = solveNormals([c], 50);
  near(d.v.y, 1.5, 1e-9);
  assert.ok(used < 5);
});
