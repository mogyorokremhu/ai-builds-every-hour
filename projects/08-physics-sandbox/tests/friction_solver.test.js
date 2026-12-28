import test from 'node:test';
import assert from 'node:assert/strict';
import { combineFriction, bodyFriction, setContactFriction, solveFrictionOnce } from '../src/friction_solver.js';
import { solveNormalOnce } from '../src/normal_solver.js';
import { buildContactConstraint } from '../src/contact_constraint.js';
import { createBody, STATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} != ${b}`);
const setup = (vx, mu) => {
  const g = createBody({ type: STATIC, shapes: [box(5, 0.5)] });
  const d = createBody({ position: { x: 0, y: 0.5 }, linearVelocity: { x: vx, y: -1 }, shapes: [box(0.5)] });
  const c = buildContactConstraint(g, d, { normal: { x: 0, y: 1 }, points: [{ point: { x: 0, y: 0 }, separation: 0 }] });
  c.friction = mu;
  return { d, c };
};

test('combineFriction is geometric mean and zero-safe', () => {
  near(combineFriction(0.4, 0.9), 0.6);
  assert.equal(combineFriction(0, 0.9), 0);
  assert.equal(combineFriction(-1, 0.9), 0);
});

test('bodyFriction falls back to default; setContactFriction combines', () => {
  const a = createBody({ shapes: [box(1)] });
  a.friction = 0.2;
  const b = createBody({ shapes: [box(1)] });
  assert.equal(bodyFriction(a), 0.2);
  assert.equal(bodyFriction(b), 0.5);
  const c = { bodyA: a, bodyB: b };
  near(setContactFriction(c), Math.sqrt(0.1));
});

test('high friction stops sliding, tangent impulse clamped by cone', () => {
  const { d, c } = setup(0.2, 1);
  solveNormalOnce(c); // normal impulse = m * 1 at one point
  solveFrictionOnce(c);
  assert.ok(Math.abs(c.points[0].tangentImpulse) <= c.points[0].normalImpulse + 1e-12);
  assert.ok(Math.abs(d.v.x) < 0.2);
});

test('low friction only slows: impulse hits the cone limit', () => {
  const { c, d } = setup(5, 0.1);
  solveNormalOnce(c);
  solveFrictionOnce(c);
  near(Math.abs(c.points[0].tangentImpulse), 0.1 * c.points[0].normalImpulse);
  assert.ok(d.v.x > 4 && d.v.x < 5);
});

test('zero friction applies no tangent impulse', () => {
  const { c, d } = setup(3, 0);
  solveNormalOnce(c);
  solveFrictionOnce(c);
  assert.equal(c.points[0].tangentImpulse, 0);
  near(d.v.x, 3);
});
