import test from 'node:test';
import assert from 'node:assert/strict';
import { DrawPolygonTool, canAppend, drawPolygonPreview } from '../src/draw_polygon.js';
import { Camera } from '../src/camera.js';

const square = (t) => { for (const p of [[0, 0], [2, 0], [2, 2], [0, 2]]) t.click({ x: p[0], y: p[1] }); };

test('canAppend accepts convex growth and rejects dents', () => {
  const pts = [{ x: 0, y: 0 }, { x: 4, y: 0 }, { x: 4, y: 4 }];
  assert.ok(canAppend(pts, { x: 0, y: 4 }));
  assert.ok(!canAppend(pts, { x: 3, y: 1 }));
  assert.ok(!canAppend([{ x: 0, y: 0 }, { x: 1, y: 0 }], { x: 2, y: 0 }));
});

test('clicks snap to the grid and build a square body at its centroid', () => {
  const t = new DrawPolygonTool({ grid: 0.5 });
  assert.deepEqual(t.click({ x: 0.1, y: 0.2 }), { status: 'added', count: 1 });
  t.click({ x: 2.1, y: -0.1 }); t.click({ x: 1.9, y: 2.2 }); t.click({ x: 0.2, y: 1.9 });
  assert.deepEqual(t.points[1], { x: 2, y: 0 });
  const r = t.click({ x: 0.1, y: 0.1 }); // near first vertex closes
  assert.equal(r.status, 'closed');
  assert.ok(Math.abs(r.body.xf.p.x - 1) < 1e-9 && Math.abs(r.body.xf.p.y - 1) < 1e-9);
  assert.equal(r.body.shapes[0].shape.verts.length, 4);
  assert.equal(t.points.length, 0);
});

test('non-convex, duplicate and overflow clicks are rejected with reasons', () => {
  const t = new DrawPolygonTool({ grid: 0, maxVerts: 4 });
  for (const p of [[0, 0], [4, 0], [4, 4]]) t.click({ x: p[0], y: p[1] });
  assert.equal(t.click({ x: 3, y: 1 }).reason, 'not-convex');
  assert.equal(t.click({ x: 4, y: 4 }).reason, 'duplicate');
  assert.equal(t.click({ x: 0, y: 4 }).status, 'added');
  assert.equal(t.click({ x: -1, y: 2 }).reason, 'too-many');
});

test('undo, cancel and finish validation', () => {
  const t = new DrawPolygonTool();
  assert.equal(t.finish().reason, 'too-few');
  square(t);
  assert.deepEqual(t.undo(), { x: 0, y: 2 });
  assert.equal(t.points.length, 3);
  t.cancel(); assert.equal(t.points.length, 0);
  const s = new DrawPolygonTool({ grid: 0, minArea: 1 });
  for (const p of [[0, 0], [0.5, 0], [0, 0.5]]) s.click({ x: p[0], y: p[1] });
  assert.equal(s.finish().reason, 'too-small');
});

test('finish can make a static body and preview flags invalid hover', () => {
  const t = new DrawPolygonTool(); square(t);
  t.move({ x: 1, y: 1 });
  assert.equal(t.preview().valid, false);
  t.move({ x: -0.5, y: 1 });
  assert.equal(t.preview().valid, true);
  const r = t.finish({ type: 'static' });
  assert.equal(r.body.type, 'static');
});

test('drawPolygonPreview strokes with the camera', () => {
  const t = new DrawPolygonTool(); t.click({ x: 0, y: 0 }); t.click({ x: 2, y: 0 }); t.move({ x: 2, y: 2 });
  const calls = [];
  const ctx = new Proxy({}, { get: (_, k) => (...a) => calls.push(k), set: () => true });
  drawPolygonPreview(ctx, t, new Camera({ width: 800, height: 600, zoom: 50 }));
  assert.ok(calls.includes('stroke') && calls.includes('fillRect'));
});
