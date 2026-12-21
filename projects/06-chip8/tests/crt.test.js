import test from 'node:test';
import assert from 'node:assert/strict';
import { Display } from '../src/display.js';
import { CanvasRenderer } from '../src/canvas-renderer.js';
import { crtOptions, scanlineRects, vignetteStrips, glowRects, CrtEffect } from '../src/crt.js';

const fakeCtx = () => ({ calls: [], fillStyle: '', globalAlpha: 1, fillRect(...a) { this.calls.push([this.fillStyle, this.globalAlpha, ...a]); } });

test('options validate ranges', () => {
  assert.equal(crtOptions().scanlines, 0.35);
  assert.throws(() => crtOptions({ glow: 2 }), RangeError);
  assert.throws(() => crtOptions({ glowRadius: 1.5 }), RangeError);
  assert.throws(() => crtOptions({ scanlines: 'x' }), RangeError);
});

test('scanlines: one per cell row, inside the canvas', () => {
  const r = scanlineRects(640, 320, 10);
  assert.equal(r.length, 32);
  assert.ok(r.every((q) => q.w === 640 && q.h === 3 && q.y + q.h <= 320));
  assert.equal(r[0].y, 7);
});

test('vignette strengths fade towards the centre; zero gives nothing', () => {
  assert.deepEqual(vignetteStrips(640, 320, 0), []);
  const s = vignetteStrips(640, 320, 0.4);
  assert.equal(s.length, 16);
  assert.ok(s[0].alpha > s[12].alpha);
});

test('glow rects grow lit runs by the radius', () => {
  const d = new Display();
  d.pixels[5 * d.width + 3] = 1; d.pixels[5 * d.width + 4] = 1;
  const g = glowRects(d, 10, 1);
  assert.deepEqual(g, [{ x: 20, y: 40, w: 40, h: 30 }]);
  assert.deepEqual(glowRects(d, 10, 0), []);
});

test('CrtEffect overlays only when the frame repainted, and restores alpha', () => {
  const ctx = fakeCtx();
  const fx = new CrtEffect(new CanvasRenderer(ctx, { scale: 10 }));
  const d = new Display();
  d.pixels[0] = 1; d.dirty = true;
  assert.equal(fx.render(d), true);
  assert.equal(ctx.globalAlpha, 1);
  assert.ok(ctx.calls.some((c) => c[1] === 0.35), 'scanline alpha used');
  assert.equal(fx.overlays, 1);
  const n = ctx.calls.length;
  assert.equal(fx.render(d), false);
  assert.equal(ctx.calls.length, n);
});

test('disabling the effect draws the plain frame; re-enabling forces a repaint', () => {
  const ctx = fakeCtx();
  const fx = new CrtEffect(new CanvasRenderer(ctx));
  const d = new Display(); d.dirty = true;
  fx.setEnabled(false);
  fx.render(d);
  assert.equal(fx.overlays, 0);
  fx.setEnabled(true);
  assert.equal(fx.render(d), true);
  assert.equal(fx.overlays, 1);
});
