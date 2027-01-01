import test from 'node:test';
import assert from 'node:assert/strict';
import { rot, IDENTITY, angleOf, rotate, rotateInv, inverse, mul, mulInv, normalized, integrate, nlerp } from '../src/rot2.js';

const close = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} vs ${b}`);

test('rotate quarter turn and inverse round trip', () => {
  const r = rot(Math.PI / 2), v = rotate(r, { x: 1, y: 0 });
  close(v.x, 0); close(v.y, 1);
  const back = rotateInv(r, v);
  close(back.x, 1); close(back.y, 0);
});
test('angleOf recovers the angle', () => { close(angleOf(rot(1.2)), 1.2); close(angleOf(IDENTITY), 0); });
test('mul adds angles, mulInv subtracts', () => {
  close(angleOf(mul(rot(0.5), rot(0.7))), 1.2);
  close(angleOf(mulInv(rot(0.5), rot(1.2))), 0.7);
  close(angleOf(mul(rot(0.9), inverse(rot(0.9)))), 0);
});
test('normalized restores unit length', () => { const n = normalized({ s: 3, c: 4 }); close(Math.hypot(n.s, n.c), 1); });
test('integrate matches angle*dt for small steps and stays unit', () => {
  let r = rot(0);
  for (let i = 0; i < 1000; i++) r = integrate(r, 1, 0.001);
  close(angleOf(r), 1, 1e-3); close(Math.hypot(r.s, r.c), 1);
});
test('nlerp endpoints and midpoint', () => {
  close(angleOf(nlerp(rot(0), rot(1), 0)), 0); close(angleOf(nlerp(rot(0), rot(1), 1)), 1); close(angleOf(nlerp(rot(0), rot(1), 0.5)), 0.5, 1e-2);
});
