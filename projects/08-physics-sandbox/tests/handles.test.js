import test from 'node:test';
import assert from 'node:assert/strict';
import { scaleShape, handleLayout, hitHandle, beginHandleDrag, updateHandleDrag, cancelHandleDrag, drawHandles } from '../src/handles.js';
import { createBody } from '../src/body.js';
import { circle, box } from '../src/shapes.js';
import { Camera } from '../src/camera.js';
import { angle } from '../src/transform.js';

const cam = new Camera({ width: 800, height: 600, zoom: 50 });
const mk = () => createBody({ position: { x: 1, y: 2 }, shapes: [box(1, 0.5)] });

test('scaleShape scales circle, box and polygon', () => {
  assert.equal(scaleShape(circle(1, { x: 1, y: 0 }), 2).r, 2);
  assert.equal(scaleShape(circle(1, { x: 1, y: 0 }), 2).center.x, 2);
  const b = scaleShape(box(1, 0.5), 3); assert.equal(b.hx, 3); assert.equal(b.hy, 1.5);
  assert.equal(scaleShape({ type: 'polygon', verts: [{ x: 1, y: 1 }] }, 2).verts[0].x, 2);
});

test('layout and hit testing find handles', () => {
  const b = mk(), l = handleLayout(b, cam);
  assert.equal(hitHandle(l, l.rotate.x, l.rotate.y), 'rotate');
  assert.equal(hitHandle(l, l.scale.ne.x, l.scale.ne.y), 'scale-ne');
  assert.equal(hitHandle(l, l.moveX.x + 2, l.moveX.y), 'move-x');
  assert.equal(hitHandle(l, l.origin.x, l.origin.y), 'move-xy');
  assert.equal(hitHandle(l, 0, 0), null);
});

test('axis-constrained move and grid snap', () => {
  const b = mk(), d = beginHandleDrag(b, 'move-x', { x: 1, y: 2 });
  updateHandleDrag(d, { x: 3, y: 9 }); assert.deepEqual(b.xf.p, { x: 3, y: 2 });
  const d2 = beginHandleDrag(b, 'move-xy', { x: 3, y: 2 });
  updateHandleDrag(d2, { x: 3.4, y: 2.6 }, { grid: 0.5 }); assert.deepEqual(b.xf.p, { x: 3.5, y: 2.5 });
});

test('rotate follows the pointer and snaps angle', () => {
  const b = mk(), d = beginHandleDrag(b, 'rotate', { x: 2, y: 2 });
  updateHandleDrag(d, { x: 1, y: 3 }); assert.ok(Math.abs(angle(b.xf) - Math.PI / 2) < 1e-9);
  updateHandleDrag(d, { x: 1.9, y: 2.8 }, { angleStep: Math.PI / 4 }); assert.ok(Math.abs(angle(b.xf) - Math.PI / 4) < 1e-9);
});

test('scale updates shapes and mass, cancel restores', () => {
  const b = mk(), m0 = b.mass, d = beginHandleDrag(b, 'scale-ne', { x: 2, y: 2 });
  updateHandleDrag(d, { x: 3, y: 2 });
  assert.ok(Math.abs(d.scale - 2) < 1e-9); assert.equal(b.shapes[0].shape.hx, 2);
  assert.ok(Math.abs(b.mass - 4 * m0) < 1e-9);
  cancelHandleDrag(d); assert.equal(b.shapes[0].shape.hx, 1); assert.equal(b.mass, m0); assert.deepEqual(b.xf.p, { x: 1, y: 2 });
});

test('drawHandles issues canvas calls', () => {
  let n = 0; const ctx = new Proxy({}, { get: () => () => { n++; } });
  drawHandles(ctx, handleLayout(mk(), cam)); assert.ok(n > 10);
});
