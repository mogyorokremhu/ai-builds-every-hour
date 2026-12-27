import test from 'node:test';
import assert from 'node:assert/strict';
import * as B from '../src/aabb.js';
import * as T from '../src/transform.js';

test('constructor sorts corners', () => {
  const b = B.aabb(5, 4, 1, 2);
  assert.deepEqual(b, { min: { x: 1, y: 2 }, max: { x: 5, y: 4 } });
});
test('union and intersection', () => {
  const a = B.aabb(0, 0, 4, 4), b = B.aabb(2, 2, 6, 5);
  assert.deepEqual(B.union(a, b), B.aabb(0, 0, 6, 5));
  assert.deepEqual(B.intersection(a, b), B.aabb(2, 2, 4, 4));
  assert.equal(B.intersection(a, B.aabb(5, 5, 6, 6)), null);
});
test('overlap treats touching as overlapping', () => {
  assert.ok(B.overlaps(B.aabb(0, 0, 1, 1), B.aabb(1, 0, 2, 1)));
  assert.ok(!B.overlaps(B.aabb(0, 0, 1, 1), B.aabb(1.01, 0, 2, 1)));
});
test('contains box and point', () => {
  const a = B.aabb(0, 0, 10, 10);
  assert.ok(B.containsBox(a, B.aabb(1, 1, 9, 9)));
  assert.ok(!B.containsBox(a, B.aabb(1, 1, 11, 9)));
  assert.ok(B.containsPoint(a, { x: 10, y: 0 }));
  assert.ok(!B.containsPoint(a, { x: -1, y: 5 }));
});
test('fatten, perimeter, area, center', () => {
  const f = B.fatten(B.aabb(0, 0, 2, 4), 1);
  assert.deepEqual(f, B.aabb(-1, -1, 3, 5));
  assert.equal(B.perimeter(f), 20);
  assert.equal(B.area(f), 24);
  assert.deepEqual(B.center(f), { x: 1, y: 2 });
});
test('fromPoints and fromCenter', () => {
  assert.deepEqual(B.fromPoints([{ x: 1, y: 5 }, { x: -2, y: 3 }, { x: 0, y: 9 }]), B.aabb(-2, 3, 1, 9));
  assert.deepEqual(B.fromCenter({ x: 1, y: 1 }, 2, 1), B.aabb(-1, 0, 3, 2));
});
test('transformed box of a rotated square', () => {
  const t = T.xf({ x: 0, y: 0 }, Math.PI / 4);
  const r = B.transformed(B.aabb(-1, -1, 1, 1), t, T.apply);
  assert.ok(Math.abs(B.width(r) - 2 * Math.SQRT2) < 1e-9);
});
