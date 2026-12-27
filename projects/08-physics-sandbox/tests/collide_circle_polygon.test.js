import test from 'node:test';
import assert from 'node:assert/strict';
import { circlePolygon, flipManifold, collideBodyCirclePolygon, collideBodyPolygonCircle } from '../src/collide_circle_polygon.js';
import { createBody } from '../src/body.js';
import { circle, box } from '../src/shapes.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} !~ ${b}`);
const sq = [{ x: -1, y: -1 }, { x: 1, y: -1 }, { x: 1, y: 1 }, { x: -1, y: 1 }];

test('far circle: no contact', () => {
  assert.equal(circlePolygon({ x: 5, y: 0 }, 1, sq).points.length, 0);
});
test('face contact: circle right of square', () => {
  const m = circlePolygon({ x: 1.8, y: 0 }, 1, sq);
  assert.equal(m.points.length, 1);
  near(m.normal.x, -1); near(m.normal.y, 0);
  near(m.points[0].separation, -0.2);
  near(m.points[0].point.x, 0.9);
});
test('vertex contact: circle off the corner', () => {
  const m = circlePolygon({ x: 1.5, y: 1.5 }, 1, sq);
  const d = Math.SQRT2 * 0.5;
  near(m.points[0].separation, d - 1);
  near(m.normal.x, -Math.SQRT1_2); near(m.normal.y, -Math.SQRT1_2);
});
test('vertex region too far: no contact even if near the edge line', () => {
  assert.equal(circlePolygon({ x: 2.2, y: 2.2 }, 1, sq).points.length, 0);
});
test('centre inside polygon picks the closest face', () => {
  const m = circlePolygon({ x: 0.7, y: 0.1 }, 0.2, sq);
  near(m.normal.x, -1);
  near(m.points[0].separation, -0.5);
});
test('margin keeps near contact with positive separation', () => {
  assert.equal(circlePolygon({ x: 2.1, y: 0 }, 1, sq).points.length, 0);
  near(circlePolygon({ x: 2.1, y: 0 }, 1, sq, 0.2).points[0].separation, 0.1);
});
test('flipManifold reverses the normal', () => {
  const m = flipManifold(circlePolygon({ x: 1.8, y: 0 }, 1, sq));
  near(m.normal.x, 1);
});
test('body helpers agree and are mirror images', () => {
  const a = createBody({ position: { x: 1.8, y: 0 }, shapes: [circle(1)] });
  const b = createBody({ position: { x: 0, y: 0 }, shapes: [box(1, 1)] });
  const m1 = collideBodyCirclePolygon(a, a.shapes[0].shape, b, b.shapes[0].shape);
  const m2 = collideBodyPolygonCircle(b, b.shapes[0].shape, a, a.shapes[0].shape);
  near(m1.normal.x, -1); near(m2.normal.x, 1);
  near(m1.points[0].separation, m2.points[0].separation);
});
