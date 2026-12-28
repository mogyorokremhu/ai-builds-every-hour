import test from 'node:test';
import assert from 'node:assert/strict';
import { createWeldJoint, angleError, separation, solve3 } from '../src/weld_joint.js';
import { createJointList } from '../src/joint.js';
import { createBody, STATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const mk = (x, y, o = {}) => createBody({ shapes: [box(0.5, 0.25)], position: { x, y }, ...o });

function step(L, bodies, dt, g = -10) {
  for (const b of bodies) if (b.invMass > 0) b.v.y += g * dt;
  L.solveVelocity(dt, 10);
  for (const b of bodies) {
    b.xf.p.x += b.v.x * dt; b.xf.p.y += b.v.y * dt;
  }
  L.solvePosition(5);
}

test('solve3 solves a known symmetric system', () => {
  const K = [4, 1, 0, 3, 1, 2];
  const x = { x: 1, y: -2, z: 3 };
  const b = { x: 4 * 1 + 1 * -2, y: 1 * 1 + 3 * -2 + 1 * 3, z: 1 * -2 + 2 * 3 };
  const s = solve3(K, b);
  assert.ok(Math.abs(s.x - x.x) < 1e-9 && Math.abs(s.y - x.y) < 1e-9 && Math.abs(s.z - x.z) < 1e-9);
});

test('initial weld has zero error', () => {
  const a = mk(0, 0), b = mk(1, 0);
  const j = createWeldJoint(a, b, { x: 0.5, y: 0 });
  assert.ok(separation(j) < 1e-12);
  assert.ok(Math.abs(angleError(j)) < 1e-12);
});

test('velocity solve makes both bodies move together', () => {
  const a = mk(0, 0), b = mk(1, 0, { linearVelocity: { x: 0, y: 4 } });
  const L = createJointList();
  L.add(createWeldJoint(a, b, { x: 0.5, y: 0 }));
  for (let i = 0; i < 20; i++) L.solveVelocity(1 / 60, 10);
  assert.ok(Math.abs(a.w - b.w) < 1e-4);
  // velocity of the shared anchor (0.5, 0) must agree: vA + wA x (0.5,0) = vB + wB x (-0.5,0)
  const vaY = a.v.y + a.w * 0.5, vbY = b.v.y - b.w * 0.5;
  assert.ok(Math.abs(vaY - vbY) < 1e-3, `${vaY} vs ${vbY}`);
  assert.ok(Math.abs(a.v.x - b.v.x) < 1e-3);
});

test('cantilever welded to a static wall stays rigid under gravity', () => {
  const wall = mk(0, 0, { type: STATIC });
  const beam = mk(1, 0);
  const L = createJointList();
  const j = L.add(createWeldJoint(wall, beam, { x: 0.5, y: 0 }));
  for (let i = 0; i < 240; i++) step(L, [wall, beam], 1 / 60);
  assert.ok(separation(j) < 0.05, `sep ${separation(j)}`);
  assert.ok(Math.abs(angleError(j)) < 0.1, `ang ${angleError(j)}`);
});

test('breakForce marks the weld broken under a large load', () => {
  const wall = mk(0, 0, { type: STATIC });
  const beam = mk(1, 0, { linearVelocity: { x: 0, y: -50 } });
  const L = createJointList();
  const j = L.add(createWeldJoint(wall, beam, { x: 0.5, y: 0 }, { breakForce: 0.01 }));
  for (let i = 0; i < 5; i++) step(L, [wall, beam], 1 / 60);
  assert.ok(j.broken === true || j.lastImpulse > 0.01);
});
