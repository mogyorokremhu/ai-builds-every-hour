import test from 'node:test';
import assert from 'node:assert/strict';
import { createDistanceJoint, stretch } from '../src/distance_joint.js';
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

test('rejects zero length and defaults to current distance', () => {
  const a = ball(0, 0), b = ball(3, 4);
  assert.throws(() => createDistanceJoint(a, b, a.xf.p, a.xf.p, { length: 0 }), RangeError);
  const j = createDistanceJoint(a, b, { x: 0, y: 0 }, { x: 3, y: 4 });
  assert.ok(Math.abs(j.restLength - 5) < 1e-12);
  assert.ok(Math.abs(stretch(j)) < 1e-12);
});

test('velocity solve removes relative velocity along the rod', () => {
  const a = ball(0, 0), b = ball(2, 0, { linearVelocity: { x: 5, y: 0 } });
  const L = createJointList();
  L.add(createDistanceJoint(a, b, a.xf.p, b.xf.p));
  L.solveVelocity(1 / 60, 10);
  assert.ok(Math.abs(b.v.x - a.v.x) < 1e-6);
  assert.ok(Math.abs(a.v.x - 2.5) < 1e-6); // momentum conserved between equal masses
});

test('pendulum keeps its length while swinging', () => {
  const pivot = ball(0, 5, { type: STATIC });
  const bob = ball(2, 5);
  const L = createJointList();
  const j = L.add(createDistanceJoint(pivot, bob, pivot.xf.p, bob.xf.p));
  for (let i = 0; i < 300; i++) step(L, [pivot, bob], 1 / 60);
  assert.ok(Math.abs(stretch(j)) < 0.02, `stretch ${stretch(j)}`);
  assert.ok(bob.xf.p.y < 5); // it fell
});

test('position solve pulls a displaced body back to the rod length', () => {
  const pivot = ball(0, 0, { type: STATIC });
  const bob = ball(3, 0);
  const j = createDistanceJoint(pivot, bob, pivot.xf.p, bob.xf.p, { length: 2 });
  const L = createJointList(); L.add(j);
  assert.equal(L.solvePosition(20), true);
  assert.ok(Math.abs(stretch(j)) < 0.005);
});

test('breakForce breaks an overloaded rod', () => {
  const pivot = ball(0, 5, { type: STATIC });
  const bob = ball(0, 3, { linearVelocity: { x: 0, y: -30 } });
  const L = createJointList();
  L.add(createDistanceJoint(pivot, bob, pivot.xf.p, bob.xf.p, { breakForce: 10 }));
  L.solveVelocity(1 / 60, 10);
  assert.equal(L.sweepBroken().length, 1);
});
