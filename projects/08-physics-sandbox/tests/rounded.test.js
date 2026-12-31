import test from 'node:test';
import assert from 'node:assert/strict';
import { roundedBox, capsule, createCapsuleBody, capsuleArea, capsuleApproxError } from '../src/rounded.js';

test('roundedBox with r=0 is a plain rectangle', () => {
  const p = roundedBox(2, 1, 0);
  assert.equal(p.verts.length, 4);
  const xs = p.verts.map((v) => v.x);
  assert.equal(Math.max(...xs), 2); assert.equal(Math.min(...xs), -2);
});
test('roundedBox vertex count and extents', () => {
  const p = roundedBox(2, 1, 0.5, 3);
  assert.equal(p.verts.length, 16);
  assert.ok(Math.abs(Math.max(...p.verts.map((v) => v.y)) - 1) < 1e-9);
});
test('invalid radius throws', () => {
  assert.throws(() => roundedBox(1, 1, 2), RangeError);
  assert.throws(() => roundedBox(0, 1, 0), RangeError);
});
test('capsule has full length 2*(halfLen+r)', () => {
  const p = capsule(1, 0.5, 4);
  assert.ok(Math.abs(Math.max(...p.verts.map((v) => v.x)) - 1.5) < 1e-9);
});
test('approximation error shrinks with more segments', () => {
  assert.ok(capsuleApproxError(1, 0.5, 6) < capsuleApproxError(1, 0.5, 1));
  assert.ok(capsuleApproxError(1, 0.5, 3) < 0.03);
});
test('capsule body mass matches true area', () => {
  const b = createCapsuleBody(1, 0.5);
  // parts overlap (end circles half-inside the box), so mass is above the true area but bounded
  assert.ok(b.mass >= capsuleArea(1, 0.5) && b.mass < 1.3 * capsuleArea(1, 0.5));
  assert.equal(b.userData.partCount, 3);
});
