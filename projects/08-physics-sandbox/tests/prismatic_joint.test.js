import test from 'node:test';
import assert from 'node:assert/strict';
import { createPrismaticJoint, translation, speed, configure } from '../src/prismatic_joint.js';
import { createJointList } from '../src/joint.js';
import { createBody, STATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const mk = (x, y, o = {}) => createBody({ shapes: [box(0.5, 0.25)], position: { x, y }, ...o });

function step(L, bodies, dt, g = 0) {
  for (const b of bodies) if (b.invMass > 0) b.v.y += g * dt;
  L.solveVelocity(dt, 10);
  for (const b of bodies) { b.xf.p.x += b.v.x * dt; b.xf.p.y += b.v.y * dt; }
  L.solvePosition(5);
}

test('initial translation is zero', () => {
  const a = mk(0, 0, { type: STATIC }), b = mk(0, 0);
  const j = createPrismaticJoint(a, b, { x: 0, y: 0 }, { x: 1, y: 0 });
  assert.ok(Math.abs(translation(j)) < 1e-12);
});

test('body slides freely along the axis but not across it', () => {
  const a = mk(0, 0, { type: STATIC }), b = mk(0, 0, { linearVelocity: { x: 2, y: 3 } });
  const L = createJointList(); const j = L.add(createPrismaticJoint(a, b, { x: 0, y: 0 }, { x: 1, y: 0 }));
  for (let i = 0; i < 60; i++) step(L, [a, b], 1 / 60);
  assert.ok(Math.abs(b.v.y) < 1e-3, `vy ${b.v.y}`);
  assert.ok(Math.abs(b.v.x - 2) < 1e-3);
  assert.ok(translation(j) > 1.9);
  assert.ok(Math.abs(b.xf.p.y) < 0.05);
});

test('gravity on a horizontal slider does not move it along the axis', () => {
  const a = mk(0, 0, { type: STATIC }), b = mk(0, 0);
  const L = createJointList(); const j = L.add(createPrismaticJoint(a, b, { x: 0, y: 0 }, { x: 1, y: 0 }));
  for (let i = 0; i < 120; i++) step(L, [a, b], 1 / 60, -10);
  assert.ok(Math.abs(translation(j)) < 0.02);
  assert.ok(Math.abs(b.xf.p.y) < 0.05);
});

test('motor reaches the target speed', () => {
  const a = mk(0, 0, { type: STATIC }), b = mk(0, 0);
  const L = createJointList();
  const j = L.add(createPrismaticJoint(a, b, { x: 0, y: 0 }, { x: 1, y: 0 }, { enableMotor: true, motorSpeed: 1.5, maxMotorForce: 1000 }));
  for (let i = 0; i < 30; i++) step(L, [a, b], 1 / 60);
  assert.ok(Math.abs(speed(j) - 1.5) < 1e-3, `${speed(j)}`);
});

test('upper limit stops the slider', () => {
  const a = mk(0, 0, { type: STATIC }), b = mk(0, 0, { linearVelocity: { x: 5, y: 0 } });
  const L = createJointList();
  const j = L.add(createPrismaticJoint(a, b, { x: 0, y: 0 }, { x: 1, y: 0 }, { enableLimit: true, lower: -1, upper: 1 }));
  for (let i = 0; i < 120; i++) step(L, [a, b], 1 / 60);
  assert.ok(translation(j) < 1.05, `t ${translation(j)}`);
  assert.ok(translation(j) > 0.9);
});

test('diagonal axis keeps motion on the diagonal; configure validates limits', () => {
  const a = mk(0, 0, { type: STATIC }), b = mk(0, 0, { linearVelocity: { x: 4, y: 0 } });
  const L = createJointList(); const j = L.add(createPrismaticJoint(a, b, { x: 0, y: 0 }, { x: 1, y: 1 }));
  for (let i = 0; i < 60; i++) step(L, [a, b], 1 / 60);
  assert.ok(Math.abs(b.v.x - b.v.y) < 1e-3, `${b.v.x} ${b.v.y}`);
  assert.throws(() => configure(j, { lower: 3, upper: 1 }), RangeError);
});
