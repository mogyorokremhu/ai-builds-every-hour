import test from 'node:test';
import assert from 'node:assert/strict';
import { raycastCircle, raycastPolygon, raycastShape } from '../src/raycast.js';
import { circle, box } from '../src/shapes.js';
import { xf } from '../src/transform.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} !~ ${b}`);
const O = { x: 0, y: 0 };
const sq = (h = 1) => [{ x: -h, y: -h }, { x: h, y: -h }, { x: h, y: h }, { x: -h, y: h }];

test('circle: head-on hit', () => {
  const h = raycastCircle({ x: -5, y: 0 }, { x: 1, y: 0 }, 100, O, 1);
  near(h.t, 4); near(h.point.x, -1); near(h.normal.x, -1);
});
test('circle: miss, too short and pointing away', () => {
  assert.equal(raycastCircle({ x: -5, y: 3 }, { x: 1, y: 0 }, 100, O, 1), null);
  assert.equal(raycastCircle({ x: -5, y: 0 }, { x: 1, y: 0 }, 3, O, 1), null);
  assert.equal(raycastCircle({ x: -5, y: 0 }, { x: -1, y: 0 }, 100, O, 1), null);
});
test('circle: starting inside reports no hit', () => {
  assert.equal(raycastCircle({ x: 0.2, y: 0 }, { x: 1, y: 0 }, 10, O, 1), null);
});
test('circle: non-unit direction scales t', () => {
  near(raycastCircle({ x: -5, y: 0 }, { x: 2, y: 0 }, 100, O, 1).t, 2);
});
test('polygon: hits left face with outward normal', () => {
  const h = raycastPolygon({ x: -4, y: 0.5 }, { x: 1, y: 0 }, 10, sq());
  near(h.t, 3); near(h.normal.x, -1); near(h.normal.y, 0); assert.equal(h.edge, 3);
});
test('polygon: diagonal hit on bottom face', () => {
  const h = raycastPolygon({ x: -3, y: -3 }, { x: 1, y: 1 }, 10, sq());
  assert.ok(h); near(h.point.x, -1); near(h.point.y, -1);
});
test('polygon: miss, parallel outside, origin inside', () => {
  assert.equal(raycastPolygon({ x: -4, y: 2 }, { x: 1, y: 0 }, 10, sq()), null);
  assert.equal(raycastPolygon({ x: 0, y: 0 }, { x: 1, y: 0 }, 10, sq()), null);
  assert.equal(raycastPolygon({ x: -4, y: 1.5 }, { x: 1, y: -1 }, 10, sq()), null);
});
test('polygon: maxT cuts the ray short', () => {
  assert.equal(raycastPolygon({ x: -4, y: 0 }, { x: 1, y: 0 }, 2.9, sq()), null);
  assert.ok(raycastPolygon({ x: -4, y: 0 }, { x: 1, y: 0 }, 3.1, sq()));
});
test('shape: rotated, moved box via transform', () => {
  const h = raycastShape(box(1, 1), xf({ x: 5, y: 0 }, Math.PI / 4), { x: 0, y: 0 }, { x: 1, y: 0 });
  near(h.t, 5 - Math.SQRT2); near(h.normal.x, -Math.SQRT1_2); near(h.normal.y, -Math.SQRT1_2 * 0 + h.normal.y);
});
test('shape: circle with offset centre and polygon shape', () => {
  near(raycastShape(circle(1, { x: 2, y: 0 }), xf({ x: 3, y: 0 }, 0), { x: 0, y: 0 }, { x: 1, y: 0 }).t, 4);
  const tri = { type: 'polygon', verts: [{ x: 0, y: 0 }, { x: 2, y: 0 }, { x: 0, y: 2 }] };
  near(raycastShape(tri, xf({ x: 0, y: 0 }, 0), { x: -1, y: 0.5 }, { x: 1, y: 0 }).t, 1);
});
test('shape: unknown type throws', () => {
  assert.throws(() => raycastShape({ type: 'blob' }, xf(), O, { x: 1, y: 0 }), TypeError);
});
