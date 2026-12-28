import test from 'node:test';
import assert from 'node:assert/strict';
import { buildContactConstraint, effectiveMass, pointVelocity } from '../src/contact_constraint.js';
import { createBody, STATIC } from '../src/body.js';
import { circle, box } from '../src/shapes.js';
import { circleCircle } from '../src/collide_circle.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} != ${b}`);

test('centre-line contact: effective mass is reduced mass', () => {
  const a = createBody({ position: { x: 0, y: 0 }, shapes: [circle(1)] });
  const b = createBody({ position: { x: 1.9, y: 0 }, shapes: [circle(1)] });
  const m = circleCircle({ x: 0, y: 0 }, 1, { x: 1.9, y: 0 }, 1);
  const c = buildContactConstraint(a, b, m);
  assert.equal(c.points.length, 1);
  near(c.points[0].normalMass, 1 / (a.invMass + b.invMass));
  near(c.points[0].separation, -0.1);
  assert.deepEqual(c.tangent, { x: -0, y: 1 });
});

test('static body gives other body full mass; both static gives zero', () => {
  const g = createBody({ type: STATIC, shapes: [box(5, 0.5)] });
  const d = createBody({ position: { x: 0, y: 1 }, shapes: [box(0.5)] });
  const n = { x: 0, y: 1 };
  near(effectiveMass(g, d, { x: 0, y: 0.5 }, { x: 0, y: -0.5 }, n), d.mass);
  const g2 = createBody({ type: STATIC });
  assert.equal(effectiveMass(g, g2, { x: 0, y: 0 }, { x: 0, y: 0 }, n), 0);
});

test('off-centre lever arm lowers effective mass; relVelN uses angular velocity', () => {
  const g = createBody({ type: STATIC });
  const d = createBody({ position: { x: 0, y: 1 }, angularVelocity: 2, shapes: [box(0.5)] });
  const rB = { x: 0.5, y: -0.5 };
  assert.ok(effectiveMass(g, d, { x: 0.5, y: 0.5 }, rB, { x: 0, y: 1 }) < d.mass);
  const v = pointVelocity(d, rB);
  near(v.x, 1); near(v.y, 1);
  const c = buildContactConstraint(g, d, { normal: { x: 0, y: 1 }, points: [{ point: { x: 0.5, y: 0.5 }, separation: 0 }] });
  near(c.points[0].relVelN, 1);
  assert.equal(c.points[0].normalImpulse, 0);
});
