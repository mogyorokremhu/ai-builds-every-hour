import test from 'node:test';
import assert from 'node:assert/strict';
import { createRopeJoint, isTaut, ropeSlack } from '../src/rope_joint.js';
import { createJointList } from '../src/joint.js';
import { createBody, STATIC } from '../src/body.js';
import { circle } from '../src/shapes.js';

const ball = (x, y, o = {}) => createBody({ shapes: [circle(0.25)], position: { x, y }, ...o });

function step(L, bodies, dt, g = -10) {
  for (const b of bodies) if (b.invMass > 0) b.v.y += g * dt;
  L.solveVelocity(dt, 10);
  for (const b of bodies) { b.xf.p.x += b.v.x * dt; b.xf.p.y += b.v.y * dt; }
  L.solvePosition(5);
}

test('rejects non-positive maxLength', () => {
  const a = ball(0, 0), b = ball(1, 0);
  assert.throws(() => createRopeJoint(a, b, a.xf.p, b.xf.p, { maxLength: 0 }), RangeError);
});

test('slack rope does not interfere with free fall', () => {
  const pivot = ball(0, 10, { type: STATIC });
  const b = ball(0, 9);
  const L = createJointList();
  L.add(createRopeJoint(pivot, b, pivot.xf.p, b.xf.p, { maxLength: 5 }));
  for (let i = 0; i < 10; i++) step(L, [pivot, b], 1 / 60);
  assert.ok(Math.abs(b.v.y - (-10 * 10 / 60)) < 1e-6, `vy ${b.v.y}`);
});

test('falling body is stopped at max length', () => {
  const pivot = ball(0, 10, { type: STATIC });
  const b = ball(0, 9);
  const L = createJointList();
  const j = L.add(createRopeJoint(pivot, b, pivot.xf.p, b.xf.p, { maxLength: 3 }));
  for (let i = 0; i < 240; i++) step(L, [pivot, b], 1 / 60);
  assert.ok(ropeSlack(j) > -0.05, `slack ${ropeSlack(j)}`);
  assert.ok(isTaut(j));
  assert.ok(Math.abs(b.v.y) < 0.5);
});

test('rope never pushes: bodies can approach each other', () => {
  const a = ball(0, 0, { type: STATIC });
  const b = ball(2, 0, { linearVelocity: { x: -1, y: 0 } });
  const L = createJointList();
  L.add(createRopeJoint(a, b, a.xf.p, b.xf.p, { maxLength: 2 }));
  L.solveVelocity(1 / 60, 10);
  assert.ok(Math.abs(b.v.x + 1) < 1e-9);
});

test('pendulum on rope stays within length', () => {
  const pivot = ball(0, 5, { type: STATIC });
  const bob = ball(2, 5);
  const L = createJointList();
  const j = L.add(createRopeJoint(pivot, bob, pivot.xf.p, bob.xf.p));
  let worst = 0;
  for (let i = 0; i < 300; i++) { step(L, [pivot, bob], 1 / 60); worst = Math.max(worst, -ropeSlack(j)); }
  assert.ok(worst < 0.03, `overstretch ${worst}`);
});
