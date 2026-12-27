import test from 'node:test';
import assert from 'node:assert/strict';
import * as B from '../src/body.js';
import { box, circle } from '../src/shapes.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} !~ ${b}`);

test('dynamic box mass and inertia', () => {
  const b = B.createBody({ shapes: [box(1, 1)], density: 2 });
  near(b.mass, 8); near(b.invMass, 1 / 8);
  near(b.inertia, 8 * 8 / 12);
});
test('static and kinematic have zero inverse mass', () => {
  for (const type of [B.STATIC, B.KINEMATIC]) {
    const b = B.createBody({ type, shapes: [circle(1)] });
    assert.equal(b.invMass, 0); assert.equal(b.invInertia, 0);
  }
});
test('offset shape moves centre of mass, inertia taken about it', () => {
  const b = B.createBody({ shapes: [circle(1, { x: 3, y: 0 })] });
  near(b.localCenter.x, 3);
  near(b.inertia, 0.5 * b.mass);
});
test('fixedRotation removes angular response', () => {
  const b = B.createBody({ shapes: [box(1)], fixedRotation: true });
  assert.equal(b.invInertia, 0);
});
test('impulse at offset point spins the body', () => {
  const b = B.createBody({ shapes: [box(1)] });
  B.applyImpulse(b, { x: 0, y: 1 }, { x: 1, y: 0 });
  near(b.v.y, 1 / b.mass); assert.ok(b.w > 0);
});
test('static ignores impulses; pointVelocity includes spin', () => {
  const s = B.createBody({ type: B.STATIC, shapes: [box(1)] });
  B.applyImpulse(s, { x: 5, y: 5 }); assert.equal(s.v.x, 0);
  const d = B.createBody({ shapes: [box(1)], angularVelocity: 2 });
  const pv = B.pointVelocity(d, { x: 1, y: 0 });
  near(pv.x, 0); near(pv.y, 2);
});
test('setType static zeroes velocity', () => {
  const b = B.createBody({ shapes: [box(1)], linearVelocity: { x: 1, y: 1 } });
  B.setType(b, B.STATIC); assert.equal(b.v.x, 0); assert.equal(b.invMass, 0);
});
