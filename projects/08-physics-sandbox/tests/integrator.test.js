import test from 'node:test';
import assert from 'node:assert/strict';
import { createBody, STATIC, KINEMATIC, applyForce, worldCenter } from '../src/body.js';
import { box, circle } from '../src/shapes.js';
import { step, integrateVelocity } from '../src/integrator.js';
import { angle } from '../src/transform.js';

const near = (a, b, e = 1e-6) => assert.ok(Math.abs(a - b) < e, `${a} !~ ${b}`);
const g = { x: 0, y: -10 };

test('free fall uses new velocity for position (semi-implicit)', () => {
  const b = createBody({ shapes: [circle(1)] });
  step(b, 0.1, g);
  near(b.v.y, -1); near(b.xf.p.y, -0.1);
});
test('free fall approximates analytic solution', () => {
  const b = createBody({ shapes: [circle(1)] });
  for (let i = 0; i < 600; i++) step(b, 1 / 60, g);
  near(b.xf.p.y, -0.5 * 10 * 100, 10);
});
test('static bodies do not move; kinematic moves without gravity', () => {
  const s = createBody({ type: STATIC, shapes: [box(1, 1)] });
  step(s, 1, g); assert.equal(s.xf.p.y, 0);
  const k = createBody({ type: KINEMATIC, linearVelocity: { x: 2, y: 0 }, angularVelocity: 1 });
  for (let i = 0; i < 50; i++) step(k, 0.01, g);
  near(k.xf.p.x, 1); near(k.v.y, 0); near(angle(k.xf), 0.5, 1e-2);
});
test('force accumulates then clears', () => {
  const b = createBody({ shapes: [box(1, 1)], density: 1 }); // mass 4
  applyForce(b, { x: 8, y: 0 });
  step(b, 1, { x: 0, y: 0 });
  near(b.v.x, 2); assert.equal(b.force.x, 0);
});
test('linear damping slows velocity, gravityScale scales gravity', () => {
  const b = createBody({ linearVelocity: { x: 10, y: 0 }, linearDamping: 1 });
  integrateVelocity(b, 1, { x: 0, y: 0 }); near(b.v.x, 5);
  const f = createBody({ gravityScale: 0 }); step(f, 1, g); near(f.v.y, 0);
});
test('off-centre mass: spinning body rotates about centre of mass', () => {
  const b = createBody({ shapes: [circle(1, { x: 2, y: 0 })], angularVelocity: 1 });
  const c0 = worldCenter(b);
  for (let i = 0; i < 100; i++) step(b, 0.01, { x: 0, y: 0 });
  const c1 = worldCenter(b);
  near(c1.x, c0.x, 1e-6); near(c1.y, c0.y, 1e-6);
});
