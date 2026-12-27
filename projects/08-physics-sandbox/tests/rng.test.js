import test from 'node:test';
import assert from 'node:assert/strict';
import * as R from '../src/rng.js';
import * as N from '../src/numeric.js';

test('mulberry32 is deterministic and in [0,1)', () => {
  const a = R.mulberry32(42), b = R.mulberry32(42);
  for (let i = 0; i < 100; i++) { const x = a(); assert.equal(x, b()); assert.ok(x >= 0 && x < 1); }
  assert.notEqual(R.mulberry32(1)(), R.mulberry32(2)());
});
test('range, int, pick bounds', () => {
  const r = R.mulberry32(7);
  for (let i = 0; i < 200; i++) {
    const f = R.range(r, -2, 3); assert.ok(f >= -2 && f < 3);
    const n = R.int(r, 1, 6); assert.ok(Number.isInteger(n) && n >= 1 && n <= 6);
    assert.ok(['a', 'b', 'c'].includes(R.pick(r, ['a', 'b', 'c'])));
  }
});
test('unitVector has length 1; pointIn inside box', () => {
  const r = R.mulberry32(9);
  const box = { min: { x: 0, y: 0 }, max: { x: 2, y: 4 } };
  for (let i = 0; i < 50; i++) {
    const v = R.unitVector(r); assert.ok(N.approx(Math.hypot(v.x, v.y), 1));
    const p = R.pointIn(r, box); assert.ok(p.x >= 0 && p.x < 2 && p.y >= 0 && p.y < 4);
  }
});
test('shuffle keeps elements', () => {
  const s = R.shuffle(R.mulberry32(3), [1, 2, 3, 4, 5, 6]);
  assert.deepEqual([...s].sort(), [1, 2, 3, 4, 5, 6]);
});
test('numeric helpers', () => {
  assert.equal(N.clamp(5, 0, 3), 3);
  assert.ok(N.approx(0.1 + 0.2, 0.3));
  assert.ok(N.approx(N.wrapAngle(3 * Math.PI), Math.PI));
  assert.ok(N.approx(N.wrapAngle(-Math.PI), Math.PI));
  assert.ok(N.approx(N.wrapAngle(0.5 + 4 * Math.PI), 0.5));
  assert.equal(N.smoothstep(0, 1, 0.5), 0.5);
  assert.equal(N.smoothstep(0, 1, -1), 0);
  assert.equal(N.approach(0, 10, 3), 3);
  assert.equal(N.approach(9, 10, 3), 10);
  assert.equal(N.invLerp(10, 20, 15), 0.5);
});
