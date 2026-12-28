import test from 'node:test';
import assert from 'node:assert/strict';
import { createRevoluteJoint, motorTorque } from '../src/revolute_joint.js';
import { createJointList } from '../src/joint.js';
import { createBody, STATIC } from '../src/body.js';
import { circle } from '../src/shapes.js';

const ball = (x, y, o = {}) => createBody({ shapes: [circle(0.25)], position: { x, y }, ...o });
function step(L, bodies, dt, g = -10) {
  for (const b of bodies) if (b.invMass > 0) { b.v.y += g * dt; }
  L.solveVelocity(dt, 10);
  for (const b of bodies) {
    b.xf.p.x += b.v.x * dt; b.xf.p.y += b.v.y * dt;
    if (b.invInertia > 0) b.xf.q = rotBy(b, b.w * dt);
  }
  L.solvePosition(5);
}
import { rot, angleOf } from '../src/rot2.js';
const rotBy = (b, d) => rot(angleOf(b.xf.q) + d);

test('rejects inverted limits', () => {
  const a = ball(0, 0, { type: STATIC }), b = ball(1, 0);
  assert.throws(() => createRevoluteJoint(a, b, a.xf.p, { lowerAngle: 1, upperAngle: 0 }), RangeError);
});

test('pin keeps the anchors together while a body swings', () => {
  const pivot = ball(0, 5, { type: STATIC });
  const bob = ball(2, 5);
  const L = createJointList();
  const j = L.add(createRevoluteJoint(pivot, bob, { x: 0, y: 5 }));
  for (let i = 0; i < 240; i++) step(L, [pivot, bob], 1 / 60);
  const dx = bob.xf.p.x, dy = bob.xf.p.y - 5;
  assert.ok(Math.abs(Math.hypot(dx, dy) - 2) < 0.05, `radius ${Math.hypot(dx, dy)}`);
  assert.ok(Math.abs(j.state.impulse.x) + Math.abs(j.state.impulse.y) > 0);
});

test('motor spins the free body to the target speed', () => {
  const a = ball(0, 0, { type: STATIC }), b = ball(0, 0);
  const L = createJointList();
  const j = L.add(createRevoluteJoint(a, b, { x: 0, y: 0 }, { enableMotor: true, motorSpeed: 3, maxMotorTorque: 100 }));
  for (let i = 0; i < 30; i++) step(L, [a, b], 1 / 60, 0);
  assert.ok(Math.abs(j.speed() - 3) < 1e-3, `speed ${j.speed()}`);
  assert.ok(Math.abs(motorTorque(j, 1 / 60)) <= 100 + 1e-9);
});

test('weak motor torque is clamped', () => {
  const a = ball(0, 0, { type: STATIC }), b = ball(0, 0);
  const L = createJointList();
  const j = L.add(createRevoluteJoint(a, b, { x: 0, y: 0 }, { enableMotor: true, motorSpeed: 100, maxMotorTorque: 0.01 }));
  for (let i = 0; i < 10; i++) step(L, [a, b], 1 / 60, 0);
  assert.ok(j.speed() < 1);
});

test('angle limit stops a motor-driven body', () => {
  const a = ball(0, 0, { type: STATIC }), b = ball(0, 0);
  const L = createJointList();
  const j = L.add(createRevoluteJoint(a, b, { x: 0, y: 0 }, {
    enableLimit: true, lowerAngle: -0.5, upperAngle: 0.5, enableMotor: true, motorSpeed: 2, maxMotorTorque: 5,
  }));
  for (let i = 0; i < 180; i++) step(L, [a, b], 1 / 60, 0);
  assert.ok(j.angle() <= 0.5 + 0.08, `angle ${j.angle()}`);
  assert.ok(j.angle() > 0.3);
});
