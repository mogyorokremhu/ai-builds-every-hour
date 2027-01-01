import test from 'node:test';
import assert from 'node:assert/strict';
import { clamp, approx, wrapAngle, smoothstep, lerp, invLerp, approach } from '../src/numeric.js';

test('clamp bounds', () => { assert.equal(clamp(5, 0, 3), 3); assert.equal(clamp(-1, 0, 3), 0); assert.equal(clamp(2, 0, 3), 2); });
test('approx is relative for large values', () => { assert.ok(approx(1e9, 1e9 + 0.5)); assert.ok(!approx(1, 1.001)); });
test('wrapAngle lands in (-pi, pi]', () => {
  for (const a of [0, 4, -4, 10, -10, Math.PI, -Math.PI, 7 * Math.PI]) {
    const w = wrapAngle(a);
    assert.ok(w > -Math.PI && w <= Math.PI + 1e-12, String(a));
    assert.ok(approx(Math.cos(w), Math.cos(a)) && approx(Math.sin(w), Math.sin(a)));
  }
});
test('smoothstep edges and midpoint', () => { assert.equal(smoothstep(0, 1, -1), 0); assert.equal(smoothstep(0, 1, 2), 1); assert.equal(smoothstep(0, 1, 0.5), 0.5); });
test('lerp and invLerp are inverses', () => { assert.equal(lerp(2, 6, 0.25), 3); assert.equal(invLerp(2, 6, 3), 0.25); });
test('approach never overshoots', () => { assert.equal(approach(0, 10, 3), 3); assert.equal(approach(9, 10, 3), 10); assert.equal(approach(0, -10, 4), -4); });
