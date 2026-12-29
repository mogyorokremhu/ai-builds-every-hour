import test from 'node:test';
import assert from 'node:assert/strict';
import { Camera } from '../src/camera.js';
import { canvasMetrics, resizeCanvas, beginFrame, createLoop } from '../src/render_loop.js';

test('canvasMetrics scales pixels by dpr and rejects bad ratios', () => {
  const m = canvasMetrics(400, 300, 2);
  assert.equal(m.pixelWidth, 800);
  assert.equal(m.pixelHeight, 600);
  assert.equal(m.scale, 2);
  assert.equal(canvasMetrics(400, 300, NaN).pixelWidth, 400);
  assert.equal(canvasMetrics(0, 0, 1).pixelWidth, 1);
});

test('canvasMetrics caps huge canvases and reduces the scale', () => {
  const m = canvasMetrics(3000, 1000, 3, 4096);
  assert.equal(m.pixelWidth, 4096);
  assert.ok(m.scale < 3);
  assert.ok(Math.abs(m.pixelHeight - 1000 * m.scale) <= 1);
});

test('resizeCanvas updates canvas, style and camera in CSS pixels', () => {
  const canvas = { width: 0, height: 0, style: {} };
  const cam = new Camera({ width: 10, height: 10 });
  resizeCanvas(canvas, cam, 320, 240, 1.5);
  assert.equal(canvas.width, 480);
  assert.equal(canvas.height, 360);
  assert.equal(canvas.style.width, '320px');
  assert.equal(cam.width, 320);
  assert.equal(cam.height, 240);
});

test('beginFrame sets the device transform and clears', () => {
  const calls = [];
  const ctx = new Proxy({}, { get: (_, k) => (...a) => calls.push([k, ...a]), set: (_, k, v) => { calls.push(['set', k, v]); return true; } });
  beginFrame(ctx, canvasMetrics(100, 50, 2), '#000');
  assert.deepEqual(calls[0], ['setTransform', 2, 0, 0, 2, 0, 0]);
  assert.deepEqual(calls.at(-1), ['fillRect', 0, 0, 100, 50]);
});

test('createLoop runs fixed steps and passes the leftover alpha', () => {
  let steps = 0;
  let alpha = -1;
  const loop = createLoop({ step: () => steps++, render: (a) => { alpha = a; }, dt: 0.1 });
  assert.equal(loop.tick(0), 0);
  assert.equal(loop.tick(0.25), 2);
  assert.equal(steps, 2);
  assert.ok(Math.abs(alpha - 0.5) < 1e-9);
  assert.equal(loop.frames, 2);
});

test('createLoop clamps long stalls to maxSteps', () => {
  let steps = 0;
  const loop = createLoop({ step: () => steps++, render: () => {}, dt: 0.1, maxSteps: 3 });
  loop.tick(0);
  assert.equal(loop.tick(100), 3);
});
