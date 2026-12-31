import test from 'node:test';
import assert from 'node:assert/strict';
import { createCloth, pinPoint, stepCloth, maxStretch, lowestY, clothKinetic, tearAt } from '../src/cloth.js';

test('grid has cols*rows points and four pinned corners', () => {
  const c = createCloth({ cols: 6, rows: 5 });
  assert.equal(c.pts.length, 30);
  assert.equal(c.pts.filter((p) => p.pinned).length, 4);
});
test('top pin mode pins one row', () => {
  const c = createCloth({ cols: 7, rows: 4, pins: 'top' });
  assert.equal(c.pts.filter((p) => p.pinned).length, 7);
});
test('rejects tiny grids', () => {
  assert.throws(() => createCloth({ cols: 1, rows: 4 }), RangeError);
});
test('pinned points never move', () => {
  const c = createCloth({ cols: 5, rows: 5 });
  const before = { x: c.pts[0].x, y: c.pts[0].y };
  for (let i = 0; i < 500; i++) stepCloth(c, 0.002);
  assert.equal(c.pts[0].x, before.x);
  assert.equal(c.pts[0].y, before.y);
});
test('cloth sags under gravity then settles', () => {
  const c = createCloth({ cols: 8, rows: 8, spacing: 0.2, y: 0 });
  const y0 = lowestY(c);
  for (let i = 0; i < 6000; i++) stepCloth(c, 0.001);
  assert.ok(lowestY(c) < y0);
  assert.ok(clothKinetic(c) < 0.05);
  assert.ok(maxStretch(c) < 1.5);
});
test('unpinning a corner lets it fall', () => {
  const c = createCloth({ cols: 4, rows: 4 });
  const p = c.pts[0], y0 = p.y;
  pinPoint(c, 0, 0, false);
  for (let i = 0; i < 300; i++) stepCloth(c, 0.002);
  assert.ok(p.y < y0);
  assert.throws(() => pinPoint(c, 9, 9), RangeError);
});
test('tearAt removes springs around a point', () => {
  const c = createCloth({ cols: 5, rows: 5 });
  const n = c.springs.length;
  const removed = tearAt(c, 2, 2);
  assert.ok(removed >= 8);
  assert.equal(c.springs.length, n - removed);
});
