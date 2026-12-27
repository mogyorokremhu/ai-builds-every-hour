import test from 'node:test';
import assert from 'node:assert/strict';
import * as T from '../src/transform.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} !~ ${b}`);

test('apply rotates then translates', () => {
  const t = T.xf({ x: 10, y: 5 }, Math.PI / 2);
  const w = T.apply(t, { x: 1, y: 0 });
  near(w.x, 10); near(w.y, 6);
});
test('applyInv undoes apply', () => {
  const t = T.xf({ x: -3, y: 7 }, 0.8);
  const v = { x: 2.5, y: -1.25 };
  const back = T.applyInv(t, T.apply(t, v));
  near(back.x, v.x); near(back.y, v.y);
});
test('inverse transform round trip', () => {
  const t = T.xf({ x: 4, y: -2 }, -1.1);
  const v = { x: 0.3, y: 9 };
  const r = T.apply(T.inverse(t), T.apply(t, v));
  near(r.x, v.x); near(r.y, v.y);
  assert.ok(T.equals(T.compose(t, T.inverse(t)), T.identity()));
});
test('compose applies b first then a', () => {
  const a = T.xf({ x: 1, y: 2 }, 0.5), b = T.xf({ x: -4, y: 3 }, 1.2);
  const v = { x: 1.5, y: -0.5 };
  const lhs = T.apply(T.compose(a, b), v), rhs = T.apply(a, T.apply(b, v));
  near(lhs.x, rhs.x); near(lhs.y, rhs.y);
});
test('composeInv gives b in a frame', () => {
  const a = T.xf({ x: 2, y: 2 }, 0.7), b = T.xf({ x: 5, y: -1 }, 1.9);
  assert.ok(T.equals(T.compose(a, T.composeInv(a, b)), b));
  near(T.angle(T.xf({ x: 0, y: 0 }, 1)), 1);
});
test('vectors ignore translation', () => {
  const t = T.xf({ x: 100, y: 100 }, Math.PI);
  const v = T.applyVector(t, { x: 1, y: 2 });
  near(v.x, -1); near(v.y, -2);
});
