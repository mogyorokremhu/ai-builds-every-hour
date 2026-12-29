import test from 'node:test';
import assert from 'node:assert/strict';
import { TrailStore, drawTrail, MotionBlur } from '../src/trails.js';

function mockCtx() {
  const calls = [];
  return new Proxy({ calls }, {
    get: (t, k) => (k in t ? t[k] : (...a) => calls.push([k, ...a])),
    set: (t, k, v) => { t[k] = v; return true; },
  });
}
const cam = { worldToScreen: (p) => ({ x: p.x * 10, y: p.y * 10 }) };

test('record caps length and skips tiny moves', () => {
  const s = new TrailStore(3, 0.1);
  for (let i = 0; i < 6; i++) s.record(1, i, 0);
  assert.equal(s.get(1).length, 3);
  assert.equal(s.get(1)[0].x, 3);
  assert.equal(s.record(1, 5.01, 0), false);
});

test('recordWorld records each body', () => {
  const s = new TrailStore();
  s.recordWorld({ bodies: [{ id: 1, position: { x: 0, y: 0 } }, { id: 2, position: { x: 1, y: 1 } }] });
  assert.equal(s.get(1).length, 1);
  assert.equal(s.get(2).length, 1);
});

test('toggle off clears and stops recording', () => {
  const s = new TrailStore();
  s.record(1, 0, 0);
  assert.equal(s.toggle(), false);
  assert.equal(s.get(1).length, 0);
  assert.equal(s.record(1, 5, 5), false);
});

test('drawTrail draws n-1 segments and restores alpha', () => {
  const ctx = mockCtx();
  ctx.globalAlpha = 1;
  const n = drawTrail(ctx, cam, [{ x: 0, y: 0 }, { x: 1, y: 0 }, { x: 2, y: 0 }]);
  assert.equal(n, 2);
  assert.equal(ctx.globalAlpha, 1);
  assert.equal(drawTrail(ctx, cam, [{ x: 0, y: 0 }]), 0);
});

test('motion blur alpha and beginFrame', () => {
  const m = new MotionBlur(0.4);
  assert.equal(m.clearAlpha(), 1);
  m.toggle();
  assert.ok(Math.abs(m.clearAlpha() - 0.6) < 1e-9);
  const ctx = mockCtx();
  ctx.globalAlpha = 1;
  m.beginFrame(ctx, 100, 50);
  assert.deepEqual(ctx.calls.at(-1), ['fillRect', 0, 0, 100, 50]);
  assert.equal(ctx.globalAlpha, 1);
});
