import test from 'node:test';
import assert from 'node:assert/strict';
import { pickAtScreen, HoverTracker, screenToWorldPoint } from '../src/picking.js';
import { createWorld, addBody } from '../src/world.js';
import { createBody, STATIC } from '../src/body.js';
import { circle, box } from '../src/shapes.js';
import { Camera } from '../src/camera.js';

function scene() {
  const w = createWorld();
  const cam = new Camera({ width: 800, height: 600, zoom: 50 });
  const ground = addBody(w, createBody({ type: STATIC, position: { x: 0, y: 0 }, shapes: [box(10, 1)] }));
  const ball = addBody(w, createBody({ position: { x: 3, y: 0 }, shapes: [circle(1)] }));
  return { w, cam, ground, ball };
}
const toScreen = (cam, p) => cam.worldToScreen(p);

test('screenToWorldPoint inverts worldToScreen', () => {
  const { cam } = scene();
  const s = toScreen(cam, { x: 2, y: -1 });
  const p = screenToWorldPoint(cam, s.x, s.y);
  assert.ok(Math.abs(p.x - 2) < 1e-9 && Math.abs(p.y + 1) < 1e-9);
});

test('pickAtScreen finds body and local anchor', () => {
  const { w, cam, ball } = scene();
  const s = toScreen(cam, { x: 3.5, y: 0.25 });
  const hit = pickAtScreen(w, cam, s.x, s.y);
  assert.equal(hit.body, ball);
  assert.ok(Math.abs(hit.local.x - 0.5) < 1e-9 && Math.abs(hit.local.y - 0.25) < 1e-9);
});

test('skipStatic ignores the ground; empty space gives null', () => {
  const { w, cam, ground } = scene();
  const s = toScreen(cam, { x: -5, y: 0 });
  assert.equal(pickAtScreen(w, cam, s.x, s.y).body, ground);
  assert.equal(pickAtScreen(w, cam, s.x, s.y, { skipStatic: true }), null);
  const far = toScreen(cam, { x: 0, y: 8 });
  assert.equal(pickAtScreen(w, cam, far.x, far.y), null);
});

test('HoverTracker reports changes only', () => {
  const { w, cam, ball } = scene();
  const h = new HoverTracker({ skipStatic: true });
  const on = toScreen(cam, { x: 3, y: 0 });
  assert.deepEqual([h.update(w, cam, on.x, on.y).changed, h.hovered === ball], [true, true]);
  assert.equal(h.update(w, cam, on.x + 1, on.y).changed, false);
  const off = toScreen(cam, { x: -5, y: 0 });
  assert.equal(h.update(w, cam, off.x, off.y).changed, true);
  assert.equal(h.clear(), false);
});
