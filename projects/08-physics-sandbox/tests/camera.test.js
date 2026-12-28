import test from 'node:test';
import assert from 'node:assert/strict';
import { Camera } from '../src/camera.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} !~ ${b}`);

test('center maps to viewport middle and y is flipped', () => {
  const c = new Camera({ width: 800, height: 600, center: { x: 2, y: 3 }, zoom: 10 });
  assert.deepEqual(c.worldToScreen({ x: 2, y: 3 }), { x: 400, y: 300 });
  const up = c.worldToScreen({ x: 2, y: 4 });
  assert.equal(up.y, 290);
});

test('round trip world -> screen -> world', () => {
  const c = new Camera({ zoom: 37, center: { x: -4, y: 9 } });
  const p = { x: 1.25, y: -7.5 };
  const q = c.screenToWorld(c.worldToScreen(p));
  near(q.x, p.x); near(q.y, p.y);
});

test('panByScreen drags the world with the pointer', () => {
  const c = new Camera({ zoom: 20 });
  const p = { x: 1, y: 1 };
  const before = c.worldToScreen(p);
  c.panByScreen(30, -10);
  const after = c.worldToScreen(p);
  near(after.x - before.x, 30); near(after.y - before.y, -10);
});

test('zoomAt keeps the anchor fixed and clamps', () => {
  const c = new Camera({ zoom: 20 });
  const anchor = { x: 100, y: 450 };
  const w = c.screenToWorld(anchor);
  c.zoomAt(2, anchor);
  near(c.zoom, 40);
  const s = c.worldToScreen(w);
  near(s.x, 100); near(s.y, 450);
  c.zoomAt(1e9);
  assert.equal(c.zoom, c.maxZoom);
  c.zoomAt(1e-12);
  assert.equal(c.zoom, c.minZoom);
});

test('visibleBounds, fit and isVisible', () => {
  const c = new Camera({ width: 200, height: 100, zoom: 10 });
  assert.deepEqual(c.visibleBounds(), { minX: -10, minY: -5, maxX: 10, maxY: 5 });
  c.fit(0, 0, 10, 10, 0);
  near(c.zoom, 10); near(c.center.x, 5); near(c.center.y, 5);
  assert.ok(c.isVisible({ x: 5, y: 5 }));
  assert.ok(!c.isVisible({ x: 50, y: 5 }, 1));
});
