import test from 'node:test';
import assert from 'node:assert/strict';
import { Camera } from '../src/camera.js';
import { createBody } from '../src/body.js';
import { circle } from '../src/shapes.js';
import { aabbRect, normalSegment, drawAABBs, drawContacts, drawDebug } from '../src/draw_debug.js';

function mockCtx() {
  const calls = [];
  return new Proxy({ calls }, {
    get: (t, k) => (k in t ? t[k] : (...a) => calls.push([k, ...a])),
    set: (t, k, v) => { calls.push(['set', k, v]); t[k] = v; return true; },
  });
}
const cam = () => new Camera({ width: 200, height: 200, zoom: 10 });
const ops = (c, n) => c.calls.filter((x) => x[0] === n);
const mk = (x) => createBody({ position: { x, y: 0 }, shapes: [circle(0.5)] });
const man = { normal: { x: 0, y: 1 }, points: [{ point: { x: 0, y: 0 } }, { point: { x: 1, y: 0 } }] };

test('aabbRect maps a world box to a screen rectangle', () => {
  const r = aabbRect(cam(), { min: { x: -1, y: -1 }, max: { x: 1, y: 1 } });
  assert.equal(r.w, 20); assert.equal(r.h, 20);
  assert.equal(r.x, 90); assert.equal(r.y, 90);
});

test('normalSegment has screen length = world length * zoom', () => {
  const s = normalSegment(cam(), { x: 0, y: 0 }, { x: 1, y: 0 }, 2);
  assert.ok(Math.abs(s.to.x - s.from.x - 20) < 1e-9);
  assert.ok(Math.abs(s.to.y - s.from.y) < 1e-9);
});

test('drawAABBs strokes one rect per body and greys sleepers', () => {
  const c = mockCtx();
  const a = mk(0), b = mk(3); b.isAwake = false;
  assert.equal(drawAABBs(c, cam(), [a, b]), 2);
  assert.equal(ops(c, 'strokeRect').length, 2);
  const colors = c.calls.filter((x) => x[0] === 'set' && x[1] === 'strokeStyle').map((x) => x[2]);
  assert.deepEqual(colors, ['#2a9d8f', '#8d99ae']);
});

test('drawContacts draws a dot and a normal per point', () => {
  const c = mockCtx();
  assert.equal(drawContacts(c, cam(), [man]), 2);
  assert.equal(ops(c, 'arc').length, 2);
  assert.equal(ops(c, 'lineTo').length, 2);
});

test('drawDebug respects flags', () => {
  const c = mockCtx();
  assert.deepEqual(drawDebug(c, cam(), [mk(0)], [man], { aabbs: false, contacts: true }), { aabbs: 0, contacts: 2 });
  assert.equal(ops(c, 'strokeRect').length, 0);
});
