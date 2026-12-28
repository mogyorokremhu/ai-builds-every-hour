import test from 'node:test';
import assert from 'node:assert/strict';
import { createMouseJoint, setTarget, getTarget, dragDistance } from '../src/mouse_joint.js';
import { createJointList } from '../src/joint.js';
import { createBody, STATIC } from '../src/body.js';
import { circle } from '../src/shapes.js';

const ball = (x, y, o = {}) => createBody({ shapes: [circle(0.25)], position: { x, y }, ...o });

function step(L, bodies, dt, g = 0) {
  for (const b of bodies) if (b.invMass > 0) b.v.y += g * dt;
  L.solveVelocity(dt, 8);
  for (const b of bodies) { b.xf.p.x += b.v.x * dt; b.xf.p.y += b.v.y * dt; }
}

test('rejects static bodies and bad frequency', () => {
  const g = ball(0, 0, { type: STATIC }), s = ball(1, 1, { type: STATIC }), b = ball(1, 1);
  assert.throws(() => createMouseJoint(g, s, { x: 1, y: 1 }), RangeError);
  assert.throws(() => createMouseJoint(g, b, { x: 1, y: 1 }, { frequency: 0 }), RangeError);
});

test('pulls a body onto a displaced target', () => {
  const g = ball(0, 0, { type: STATIC }), b = ball(0, 0);
  const L = createJointList();
  const j = L.add(createMouseJoint(g, b, { x: 0, y: 0 }));
  setTarget(j, { x: 2, y: 1 });
  for (let i = 0; i < 300; i++) step(L, [g, b], 1 / 60);
  assert.ok(dragDistance(j) < 0.05, `dist ${dragDistance(j)}`);
  assert.ok(Math.abs(b.xf.p.x - 2) < 0.05 && Math.abs(b.xf.p.y - 1) < 0.05);
});

test('maxForce caps the pull speed', () => {
  const g = ball(0, 0, { type: STATIC }), a = ball(0, 0), b = ball(0, 0);
  const L = createJointList();
  const weak = L.add(createMouseJoint(g, a, { x: 0, y: 0 }, { maxForce: 1 / a.invMass }));
  const strong = L.add(createMouseJoint(g, b, { x: 0, y: 0 }, { maxForce: 100 / b.invMass }));
  setTarget(weak, { x: 5, y: 0 }); setTarget(strong, { x: 5, y: 0 });
  // Separate lists would be cleaner, but bodies are independent here.
  for (let i = 0; i < 30; i++) step(L, [g, a, b], 1 / 60);
  assert.ok(Math.abs(b.v.x) > Math.abs(a.v.x) * 5, `${a.v.x} vs ${b.v.x}`);
});

test('holds a body against gravity near the target', () => {
  const g = ball(0, 0, { type: STATIC }), b = ball(0, 0);
  const L = createJointList();
  const j = L.add(createMouseJoint(g, b, { x: 0, y: 0 }, { frequency: 8 }));
  for (let i = 0; i < 300; i++) step(L, [g, b], 1 / 60, -10);
  assert.ok(dragDistance(j) < 0.1, `sag ${dragDistance(j)}`);
});

test('setTarget updates and getTarget returns a copy', () => {
  const g = ball(0, 0, { type: STATIC }), b = ball(0, 0);
  const j = createMouseJoint(g, b, { x: 0, y: 0 });
  setTarget(j, { x: 3, y: 4 });
  const t = getTarget(j); t.x = 99;
  assert.deepEqual(getTarget(j), { x: 3, y: 4 });
});
