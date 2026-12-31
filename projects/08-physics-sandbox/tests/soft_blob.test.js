import test from 'node:test';
import assert from 'node:assert/strict';
import { createSoftBlob, stepSoftBlob, blobCenter, blobArea, blobKinetic } from '../src/soft_blob.js';

test('blob starts at rest with polygon area near pi r^2', () => {
  const b = createSoftBlob({ radius: 1, count: 24 });
  assert.equal(b.pts.length, 25);
  assert.ok(Math.abs(blobArea(b) - Math.PI) < 0.1);
  assert.equal(blobKinetic(b), 0);
});
test('zero gravity keeps shape stable', () => {
  const b = createSoftBlob({ count: 10 });
  const a0 = blobArea(b);
  for (let i = 0; i < 200; i++) stepSoftBlob(b, 0.002, { x: 0, y: 0 });
  assert.ok(Math.abs(blobArea(b) - a0) < 1e-6);
});
test('blob falls and rests on the floor', () => {
  const b = createSoftBlob({ y: 3, radius: 0.5, count: 12 });
  for (let i = 0; i < 6000; i++) stepSoftBlob(b, 0.001, { x: 0, y: -9.81 }, 0);
  const c = blobCenter(b);
  assert.ok(c.y > 0 && c.y < 1, `center y ${c.y}`);
  assert.ok(Math.min(...b.pts.map((p) => p.y)) >= 0);
  assert.ok(blobKinetic(b) < 0.5);
});
test('squashed blob springs back', () => {
  const b = createSoftBlob({ count: 12 });
  for (const p of b.pts) p.y *= 0.5;
  const squashed = blobArea(b);
  for (let i = 0; i < 4000; i++) stepSoftBlob(b, 0.001, { x: 0, y: 0 });
  assert.ok(blobArea(b) > squashed * 1.3);
});
test('rejects bad options', () => {
  assert.throws(() => createSoftBlob({ count: 2 }), RangeError);
  assert.throws(() => createSoftBlob({ radius: 0 }), RangeError);
});
