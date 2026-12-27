import test from 'node:test';
import assert from 'node:assert/strict';
import * as S from '../src/shapes.js';
import { xf } from '../src/transform.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} !~ ${b}`);

test('areas', () => {
  near(S.area(S.circle(2)), 4 * Math.PI);
  near(S.area(S.box(1, 2)), 8);
});
test('invalid sizes throw', () => {
  assert.throws(() => S.circle(0), RangeError);
  assert.throws(() => S.box(-1, 1), RangeError);
});
test('mass data and parallel axis', () => {
  const m = S.massData(S.box(1, 1), 2);
  near(m.mass, 8); near(m.inertia, 8 * 8 / 12);
  const off = S.massData(S.circle(1, { x: 3, y: 0 }), 1);
  near(off.inertia, Math.PI * (0.5 + 9));
});
test('box vertices ccw and rotated', () => {
  const v = S.boxVertices(S.box(1, 2));
  assert.deepEqual(v[0], { x: -1, y: -2 });
  const r = S.boxVertices(S.box(1, 1, { x: 0, y: 0 }, Math.PI / 2));
  near(r[0].x, 1); near(r[0].y, -1);
});
test('world AABB', () => {
  const a = S.computeAABB(S.box(1, 1), xf({ x: 5, y: 0 }, Math.PI / 4));
  near(a.max.x, 5 + Math.SQRT2); near(a.min.y, -Math.SQRT2);
  const c = S.computeAABB(S.circle(1), xf({ x: 1, y: 1 }));
  assert.deepEqual(c.min, { x: 0, y: 0 });
});
test('support and containsPoint', () => {
  const t = xf({ x: 0, y: 0 }, 0);
  assert.deepEqual(S.support(S.box(1, 1), t, { x: 1, y: 1 }), { x: 1, y: 1 });
  near(S.support(S.circle(2), t, { x: 0, y: 5 }).y, 2);
  assert.ok(S.containsPoint(S.box(1, 2), xf({ x: 0, y: 0 }, Math.PI / 2), { x: 1.9, y: 0 }));
  assert.ok(!S.containsPoint(S.circle(1), t, { x: 1, y: 1 }));
});
