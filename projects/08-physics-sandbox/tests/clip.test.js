import test from 'node:test';
import assert from 'node:assert/strict';
import { clipSegmentToPlane, collidePolygons } from '../src/clip.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} !~ ${b}`);
const sq = (cx, cy, h = 1) => [
  { x: cx - h, y: cy - h }, { x: cx + h, y: cy - h }, { x: cx + h, y: cy + h }, { x: cx - h, y: cy + h },
];

test('clipSegment keeps fully inside segment', () => {
  const r = clipSegmentToPlane([{ x: 0, y: 0 }, { x: 1, y: 0 }], { x: 1, y: 0 }, 5);
  assert.equal(r.length, 2);
});
test('clipSegment drops fully outside segment', () => {
  assert.equal(clipSegmentToPlane([{ x: 6, y: 0 }, { x: 7, y: 0 }], { x: 1, y: 0 }, 5).length, 0);
});
test('clipSegment cuts crossing segment at plane', () => {
  const r = clipSegmentToPlane([{ x: 0, y: 0 }, { x: 10, y: 0 }], { x: 1, y: 0 }, 5);
  assert.equal(r.length, 2);
  near(r[1].x, 5);
});
test('separated polygons give null', () => {
  assert.equal(collidePolygons(sq(0, 0), sq(5, 0)), null);
});
test('aligned squares: two points, depth 0.2', () => {
  const m = collidePolygons(sq(0, 0), sq(1.8, 0));
  assert.equal(m.points.length, 2);
  near(m.normal.x, 1);
  for (const p of m.points) near(p.separation, -0.2);
  const ys = m.points.map((p) => p.point.y).sort((a, b) => a - b);
  near(ys[0], -1); near(ys[1], 1);
});
test('offset square clips to overlap range', () => {
  const m = collidePolygons(sq(0, 0), sq(1.8, 1));
  assert.equal(m.points.length, 2);
  const ys = m.points.map((p) => p.point.y).sort((a, b) => a - b);
  near(ys[0], 0); near(ys[1], 1);
});
test('swap A/B mirrors the normal', () => {
  const m = collidePolygons(sq(1.8, 0), sq(0, 0));
  near(m.normal.x, -1);
  assert.equal(m.points.length, 2);
});
test('rotated box corner on a floor gives deep point only', () => {
  const floor = [{ x: -5, y: -1 }, { x: 5, y: -1 }, { x: 5, y: 0 }, { x: -5, y: 0 }];
  const d = Math.SQRT2 * 0.5; // diamond with half-diagonal
  const dia = [{ x: 0, y: -0.1 }, { x: d, y: d - 0.1 }, { x: 0, y: 2 * d - 0.1 }, { x: -d, y: d - 0.1 }];
  const m = collidePolygons(floor, dia);
  assert.ok(m.points.length >= 1);
  near(m.normal.y, 1);
  near(Math.min(...m.points.map((p) => p.separation)), -0.1);
});
test('margin keeps near-miss contact points', () => {
  const m = collidePolygons(sq(0, 0), sq(2.05, 0), 0.1);
  assert.equal(m.points.length, 2);
});
