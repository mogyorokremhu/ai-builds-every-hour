import test from 'node:test';
import assert from 'node:assert/strict';
import { makeView, worldToScreen, screenToWorld, zoomAt, pan, fitView, hitTest, MAX_ZOOM, MIN_ZOOM } from '../src/ui/viewport.js';
import { newGame } from '../src/core/state.js';
import { describeSystem } from '../src/ui/map.js';

test('world/screen conversions invert each other', () => {
  const v = makeView(2.5, 40, -10);
  const s = worldToScreen(v, 100, 50), w = screenToWorld(v, s.x, s.y);
  assert.ok(Math.abs(w.x - 100) < 1e-9 && Math.abs(w.y - 50) < 1e-9);
});

test('zoomAt keeps the anchor point fixed and clamps', () => {
  let v = makeView(1, 0, 0);
  const before = screenToWorld(v, 300, 200);
  v = zoomAt(v, 2, 300, 200);
  const after = screenToWorld(v, 300, 200);
  assert.ok(Math.abs(before.x - after.x) < 1e-9);
  assert.equal(zoomAt(v, 1000, 0, 0).scale, MAX_ZOOM);
  assert.equal(zoomAt(v, 1e-6, 0, 0).scale, MIN_ZOOM);
});

test('pan and fitView', () => {
  assert.deepEqual(pan(makeView(), 5, -3), { scale: 1, ox: 5, oy: -3 });
  const f = fitView(1000, 700, 800, 600, 0);
  assert.ok(f.scale <= 0.8 && f.ox >= 0 && f.oy >= 0);
});

test('hitTest finds the nearest system within radius', () => {
  const g = newGame('hit').galaxy, v = makeView();
  const s = g.systems[5];
  assert.equal(hitTest(v, g.systems, s.x + 2, s.y + 1).id, s.id);
  assert.equal(hitTest(v, g.systems, -500, -500), null);
});

test('describeSystem mentions faction and star', () => {
  const g = newGame('desc').galaxy;
  const d = describeSystem(g, g.systems[0]);
  assert.equal(d.title, g.systems[0].name);
  assert.match(d.lines[2], /Controlled by/);
});
