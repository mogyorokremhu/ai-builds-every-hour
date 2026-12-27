import test from 'node:test';
import assert from 'node:assert/strict';
import * as P from '../src/polygon.js';

const sq = [{ x: 0, y: 0 }, { x: 2, y: 0 }, { x: 2, y: 2 }, { x: 0, y: 2 }];

test('area, winding and centroid', () => {
  assert.equal(P.signedArea(sq), 4);
  assert.ok(P.isCCW(sq));
  assert.ok(!P.isCCW(sq.slice().reverse()));
  assert.deepEqual(P.toCCW(sq.slice().reverse()).length, 4);
  assert.deepEqual(P.centroid(sq), { x: 1, y: 1 });
});
test('convexity', () => {
  assert.ok(P.isConvex(sq));
  assert.ok(!P.isConvex([{ x: 0, y: 0 }, { x: 4, y: 0 }, { x: 1, y: 1 }, { x: 0, y: 4 }]));
});
test('convex hull drops interior and collinear points', () => {
  const h = P.convexHull([...sq, { x: 1, y: 1 }, { x: 1, y: 0 }]);
  assert.equal(h.length, 4);
  assert.equal(P.area(h), 4);
  assert.ok(P.isCCW(h));
});
test('contains', () => {
  assert.ok(P.contains(sq, { x: 1, y: 1 }));
  assert.ok(!P.contains(sq, { x: 3, y: 1 }));
});
