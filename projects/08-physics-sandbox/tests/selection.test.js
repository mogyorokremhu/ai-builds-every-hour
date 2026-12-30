import test from 'node:test';
import assert from 'node:assert/strict';
import { Selection, selectAt, bodyBounds, highlightRects, drawSelection } from '../src/selection.js';
import { createWorld, addBody, removeBody } from '../src/world.js';
import { createBody } from '../src/body.js';
import { circle, box } from '../src/shapes.js';
import { Camera } from '../src/camera.js';

function scene() {
  const w = createWorld();
  const cam = new Camera({ width: 800, height: 600, zoom: 50 });
  const a = addBody(w, createBody({ position: { x: -3, y: 0 }, shapes: [circle(1)] }));
  const b = addBody(w, createBody({ position: { x: 3, y: 0 }, shapes: [box(1, 0.5)] }));
  return { w, cam, a, b };
}

test('set/add/toggle/clear track ids and primary, events fire only on change', () => {
  const s = new Selection(); let n = 0; s.onChange(() => n++);
  s.set(1); s.set(1); assert.equal(n, 1);
  s.add(2); assert.deepEqual(s.list(), [1, 2]); assert.equal(s.primary, 2);
  s.toggle(2); assert.equal(s.primary, 1); s.clear(); s.clear();
  assert.equal(s.size, 0); assert.equal(n, 4);
});

test('selectAt replaces, toggles with additive, and clears on a miss', () => {
  const { w, cam, a, b } = scene();
  const s = new Selection();
  const pa = cam.worldToScreen({ x: -3, y: 0 }), pb = cam.worldToScreen({ x: 3, y: 0 });
  assert.equal(selectAt(s, w, cam, pa.x, pa.y), a);
  selectAt(s, w, cam, pb.x, pb.y, { additive: true });
  assert.deepEqual(s.list(), [a.id, b.id]);
  selectAt(s, w, cam, pa.x, pa.y, { additive: true });
  assert.deepEqual(s.list(), [b.id]);
  assert.equal(selectAt(s, w, cam, 5, 5), null); assert.equal(s.size, 0);
});

test('bodyBounds and highlightRects cover the body in screen space', () => {
  const { w, cam, a } = scene();
  const bb = bodyBounds(a);
  assert.ok(Math.abs(bb.max.x - bb.min.x - 2) < 1e-9);
  const s = new Selection(); s.set(a.id);
  const [r] = highlightRects(s, w, cam, 0);
  assert.ok(Math.abs(r.w - 100) < 1e-6 && Math.abs(r.h - 100) < 1e-6 && r.primary);
});

test('prune drops removed bodies and drawSelection strokes one rect per body', () => {
  const { w, cam, a, b } = scene();
  const s = new Selection(); s.add(a.id); s.add(b.id);
  removeBody(w, a); s.prune(w);
  assert.deepEqual(s.list(), [b.id]);
  let strokes = 0;
  const ctx = { save() {}, restore() {}, setLineDash() {}, strokeRect() { strokes++; } };
  drawSelection(ctx, s, w, cam);
  assert.equal(strokes, 1);
});
