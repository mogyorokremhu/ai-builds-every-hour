import test from 'node:test';
import assert from 'node:assert/strict';
import { FrameProfiler, drawProfiler } from '../src/frame_profiler.js';

function fake() { let t = 0; return { clock: () => t, adv: (d) => { t += d; } }; }

test('stage timings and total are recorded', () => {
  const c = fake(); const p = new FrameProfiler({ clock: c.clock });
  p.beginFrame();
  p.begin('broad'); c.adv(2); p.end('broad');
  p.begin('solve'); c.adv(5); p.end('solve');
  const f = p.endFrame();
  assert.equal(f.broad, 2); assert.equal(f.solve, 5); assert.equal(f.total, 7);
});

test('measure returns the function result and accumulates repeats', () => {
  const c = fake(); const p = new FrameProfiler({ clock: c.clock });
  p.beginFrame();
  assert.equal(p.measure('a', () => { c.adv(1); return 42; }), 42);
  p.measure('a', () => c.adv(3));
  assert.equal(p.endFrame().a, 4);
});

test('window drops old frames and report sorts by cost', () => {
  const c = fake(); const p = new FrameProfiler({ clock: c.clock, window: 2 });
  for (const [a, b] of [[9, 9], [1, 3], [1, 3]]) {
    p.beginFrame(); p.measure('a', () => c.adv(a)); p.measure('b', () => c.adv(b)); p.endFrame();
  }
  assert.equal(p.frames.length, 2);
  const r = p.report();
  assert.equal(r[0].name, 'b'); assert.equal(r[0].avg, 3); assert.equal(r[0].share, 0.75);
});

test('end without begin is harmless and drawProfiler returns segments', () => {
  const c = fake(); const p = new FrameProfiler({ clock: c.clock });
  assert.equal(p.end('x'), 0);
  p.beginFrame(); p.measure('a', () => c.adv(1)); p.measure('b', () => c.adv(3)); p.endFrame();
  const ctx = { fillRect() {}, fillText() {}, set fillStyle(v) {}, set font(v) {} };
  const segs = drawProfiler(ctx, p, 0, 0, 100);
  assert.equal(segs.length, 2); assert.equal(segs[0].w, 75);
});
