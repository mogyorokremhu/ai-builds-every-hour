import test from 'node:test';
import assert from 'node:assert/strict';
import { circleCircle, collideBodyCircles } from '../src/collide_circle.js';
import { createBody, addShape } from '../src/body.js';
import { circle } from '../src/shapes.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} !~ ${b}`);

test('separated circles give no contact', () => {
  assert.equal(circleCircle({ x: 0, y: 0 }, 1, { x: 3, y: 0 }, 1).points.length, 0);
});
test('overlapping circles: normal A->B, negative separation', () => {
  const m = circleCircle({ x: 0, y: 0 }, 1, { x: 1.5, y: 0 }, 1);
  assert.equal(m.points.length, 1);
  assert.deepEqual(m.normal, { x: 1, y: 0 });
  near(m.points[0].separation, -0.5);
  near(m.points[0].point.x, 0.75);
});
test('touching circles have zero separation', () => {
  near(circleCircle({ x: 0, y: 0 }, 1, { x: 2, y: 0 }, 1).points[0].separation, 0);
});
test('margin keeps near-miss contacts with positive separation', () => {
  assert.equal(circleCircle({ x: 0, y: 0 }, 1, { x: 2.1, y: 0 }, 1).points.length, 0);
  const m = circleCircle({ x: 0, y: 0 }, 1, { x: 2.1, y: 0 }, 1, 0.2);
  near(m.points[0].separation, 0.1);
});
test('diagonal normal is unit length', () => {
  const m = circleCircle({ x: 0, y: 0 }, 3, { x: 3, y: 4 }, 2);
  near(Math.hypot(m.normal.x, m.normal.y), 1);
  near(m.normal.x, 0.6);
  near(m.points[0].separation, 0);
});
test('coincident centres fall back to +x normal', () => {
  const m = circleCircle({ x: 1, y: 1 }, 1, { x: 1, y: 1 }, 0.5);
  assert.deepEqual(m.normal, { x: 1, y: 0 });
  near(m.points[0].separation, -1.5);
});
test('swapping A and B flips the normal', () => {
  const a = circleCircle({ x: 0, y: 0 }, 1, { x: 1, y: 1 }, 1);
  const b = circleCircle({ x: 1, y: 1 }, 1, { x: 0, y: 0 }, 1);
  near(a.normal.x, -b.normal.x);
  near(a.normal.y, -b.normal.y);
  near(a.points[0].separation, b.points[0].separation);
});
test('body helper honours body position and local centre', () => {
  const a = createBody({ position: { x: 0, y: 0 } });
  const b = createBody({ position: { x: 2.5, y: 0 } });
  const sa = circle(1, { x: 1, y: 0 }), sb = circle(1, { x: -1, y: 0 });
  addShape(a, sa); addShape(b, sb);
  const m = collideBodyCircles(a, sa, b, sb);
  assert.equal(m.points.length, 1);
  near(m.points[0].separation, -1.5);
});
