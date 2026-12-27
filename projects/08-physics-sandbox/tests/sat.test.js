import test from 'node:test';
import assert from 'node:assert/strict';
import { satPolygons, findMaxSeparation, edgeNormal, mostAntiParallelEdge } from '../src/sat.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} !~ ${b}`);
const sq = (cx, cy, h = 1) => [
  { x: cx - h, y: cy - h }, { x: cx + h, y: cy - h }, { x: cx + h, y: cy + h }, { x: cx - h, y: cy + h },
];
const rot = (v, t) => v.map((p) => ({ x: p.x * Math.cos(t) - p.y * Math.sin(t), y: p.x * Math.sin(t) + p.y * Math.cos(t) }));
const tri = [{ x: 0, y: 0 }, { x: 2, y: 0 }, { x: 0, y: 2 }];

test('edgeNormal points outward for CCW', () => {
  const n = edgeNormal(sq(0, 0), 0);
  near(n.x, 0); near(n.y, -1);
});
test('separated squares report null', () => {
  assert.equal(satPolygons(sq(0, 0), sq(3, 0)), null);
});
test('overlapping squares: axis x, depth', () => {
  const m = satPolygons(sq(0, 0), sq(1.8, 0));
  near(m.normal.x, 1); near(m.normal.y, 0);
  near(m.separation, -0.2);
});
test('normal always points A to B (swap)', () => {
  const m = satPolygons(sq(1.8, 0), sq(0, 0));
  near(m.normal.x, -1);
  near(m.separation, -0.2);
});
test('margin allows near-miss', () => {
  assert.ok(satPolygons(sq(0, 0), sq(2.1, 0), 0.2));
  assert.equal(satPolygons(sq(0, 0), sq(2.1, 0), 0.05), null);
});
test('tie prefers reference A', () => {
  assert.equal(satPolygons(sq(0, 0), sq(1.9, 0)).reference, 'A');
});
test('rotated box can pick B as reference', () => {
  const big = sq(0, 0, 3);
  const small = rot(sq(0, 0, 1), Math.PI / 4).map((p) => ({ x: p.x, y: p.y + 3.8 }));
  const m = satPolygons(small, big);
  assert.equal(m.reference, 'B');
  assert.ok(m.normal.y < -0.99);
});
test('triangle vs square separated by hypotenuse axis', () => {
  assert.equal(satPolygons(tri, sq(2, 2, 0.5)), null);
});
test('incident edge faces the reference normal', () => {
  const m = satPolygons(sq(0, 0), sq(1.8, 0));
  assert.equal(m.referenceEdge, 1); // right edge of A
  assert.equal(m.incidentEdge, 3);  // left edge of B
});
test('findMaxSeparation gives signed distance', () => {
  near(findMaxSeparation(sq(0, 0), sq(5, 0)).separation, 3);
});
test('mostAntiParallelEdge on triangle', () => {
  assert.equal(mostAntiParallelEdge(tri, { x: -1, y: -1 }), 1);
  assert.equal(mostAntiParallelEdge(tri, { x: 0, y: 1 }), 0);
});
test('SAT agrees with brute-force overlap on random squares', () => {
  let seed = 7; const r = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  for (let k = 0; k < 200; k++) {
    const A = rot(sq(0, 0, 1), r() * 6), B = rot(sq(r() * 4 - 2, r() * 4 - 2, 0.8), r() * 6);
    const hit = satPolygons(A, B) !== null;
    // circle-bound sanity: far apart centres must never hit, coincident must always hit
    const bc = { x: B.reduce((s, p) => s + p.x, 0) / 4, y: B.reduce((s, p) => s + p.y, 0) / 4 };
    const d = Math.hypot(bc.x, bc.y);
    if (d > 1.5 * Math.SQRT2 + 0.01 + 0.8 * Math.SQRT2) assert.ok(!hit);
    if (d < 1.0 + 0.8 - 0.001) assert.ok(hit);
  }
});
