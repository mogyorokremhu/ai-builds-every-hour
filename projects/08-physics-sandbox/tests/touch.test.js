import test from 'node:test';
import assert from 'node:assert/strict';
import { createTouch, pointerDown, pointerMove, pointerUp, pollLongPress, applyPinch, applyPan, mobileLayout } from '../src/touch.js';
import { Camera } from '../src/camera.js';

test('short still press is a tap', () => {
  const t = createTouch();
  pointerDown(t, 1, 10, 10, 0);
  assert.deepEqual(pointerUp(t, 1, 100), [{ type: 'tap', x: 10, y: 10 }]);
});

test('slow press is not a tap; long press fires once', () => {
  const t = createTouch();
  pointerDown(t, 1, 5, 5, 0);
  assert.equal(pollLongPress(t, 300).length, 0);
  assert.equal(pollLongPress(t, 600)[0].type, 'longpress');
  assert.equal(pollLongPress(t, 700).length, 0);
  assert.equal(pointerUp(t, 1, 800).length, 0);
});

test('movement past slop becomes a drag with deltas', () => {
  const t = createTouch();
  pointerDown(t, 1, 0, 0, 0);
  assert.equal(pointerMove(t, 1, 3, 0, 10).length, 0);
  const ev = pointerMove(t, 1, 20, 5, 20);
  assert.equal(ev[0].type, 'drag'); assert.equal(ev[0].dx, 20);
  assert.equal(pointerUp(t, 1, 50)[0].type, 'dragend');
});

test('two fingers pinch and pan', () => {
  const t = createTouch();
  pointerDown(t, 1, 0, 0, 0); pointerDown(t, 2, 100, 0, 0);
  const ev = pointerMove(t, 2, 200, 0, 10);
  assert.equal(ev[0].scale, 2);
  assert.equal(ev[1].type, 'pan');
  assert.equal(pointerUp(t, 2, 20)[0].type, 'pinchend');
  assert.equal(pointerUp(t, 1, 30).length, 0);
});

test('applyPinch keeps focus point fixed and clamps zoom', () => {
  const cam = new Camera({ width: 800, height: 600, zoom: 50 });
  const focus = { x: 600, y: 200 };
  const w0 = cam.screenToWorld(focus);
  applyPinch(cam, { scale: 2, cx: focus.x, cy: focus.y });
  const w1 = cam.screenToWorld(focus);
  assert.equal(cam.zoom, 100);
  assert.ok(Math.abs(w0.x - w1.x) < 1e-9 && Math.abs(w0.y - w1.y) < 1e-9);
  applyPinch(cam, { scale: 1e6, cx: 0, cy: 0 });
  assert.equal(cam.zoom, cam.maxZoom);
});

test('applyPan moves the camera opposite the drag', () => {
  const cam = new Camera({ zoom: 10 });
  applyPan(cam, { dx: 50, dy: 20 });
  assert.equal(cam.center.x, -5); assert.equal(cam.center.y, 2);
});

test('mobileLayout picks toolbar side and touch target size', () => {
  const p = mobileLayout(390, 844);
  assert.equal(p.toolbar.side, 'bottom'); assert.equal(p.canvas.h + p.toolbar.h, 844);
  const l = mobileLayout(844, 390);
  assert.equal(l.toolbar.side, 'right'); assert.ok(l.toolbar.w >= 56);
  assert.ok(p.target >= 44 && p.buttons >= 1);
});
