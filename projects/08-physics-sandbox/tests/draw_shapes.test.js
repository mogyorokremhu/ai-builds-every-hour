import test from 'node:test';
import assert from 'node:assert/strict';
import { Camera } from '../src/camera.js';
import { xf } from '../src/transform.js';
import { circle, box } from '../src/shapes.js';
import { createBody } from '../src/body.js';
import { drawShape, drawBody, outline, style } from '../src/draw_shapes.js';

function mockCtx() {
  const calls = [];
  return new Proxy({ calls }, {
    get: (t, k) => (k in t ? t[k] : (...a) => calls.push([k, ...a])),
    set: (t, k, v) => { calls.push(['set', k, v]); t[k] = v; return true; },
  });
}
const cam = () => new Camera({ width: 200, height: 200, zoom: 10 });
const ops = (c, n) => c.calls.filter((x) => x[0] === n);

test('circle draws an arc at the screen position with scaled radius', () => {
  const c = mockCtx();
  drawShape(c, cam(), circle(2), xf({ x: 1, y: 1 }, 0));
  const [, x, y, r] = ops(c, 'arc')[0];
  assert.deepEqual([x, y, r], [110, 90, 20]);
  assert.equal(ops(c, 'fill').length, 1);
});

test('circle radius line follows body rotation', () => {
  const c = mockCtx();
  drawShape(c, cam(), circle(1), xf({ x: 0, y: 0 }, Math.PI / 2));
  const l = ops(c, 'lineTo')[0];
  assert.ok(Math.abs(l[1] - 100) < 1e-9 && Math.abs(l[2] - 90) < 1e-9);
});

test('box becomes a closed 4-point path', () => {
  const c = mockCtx();
  drawShape(c, cam(), box(1, 0.5), xf({ x: 0, y: 0 }, 0));
  assert.equal(ops(c, 'moveTo').length, 1);
  assert.equal(ops(c, 'lineTo').length, 3);
  assert.equal(ops(c, 'closePath').length, 1);
  assert.deepEqual(ops(c, 'moveTo')[0].slice(1), [90, 105]);
});

test('polygon outline is transformed to world space', () => {
  const pts = outline({ type: 'polygon', verts: [{ x: 0, y: 0 }, { x: 1, y: 0 }, { x: 0, y: 1 }] }, xf({ x: 5, y: 5 }, 0));
  assert.deepEqual(pts[1], { x: 6, y: 5 });
});

test('hatch pattern clips and strokes lines; none skips fill', () => {
  const h = mockCtx();
  drawShape(h, cam(), box(1), xf(), { pattern: 'hatch' });
  assert.equal(ops(h, 'clip').length, 1);
  assert.ok(ops(h, 'moveTo').length > 3);
  const n = mockCtx();
  drawShape(n, cam(), box(1), xf(), { pattern: 'none', lineWidth: 0 });
  assert.equal(ops(n, 'fill').length, 0);
  assert.equal(ops(n, 'stroke').length, 0);
});

test('drawBody draws each shape; style merges defaults; unknown shape throws', () => {
  const b = createBody({ shapes: [circle(1), box(1)] });
  const c = mockCtx();
  drawBody(c, cam(), b);
  assert.equal(ops(c, 'arc').length, 1);
  assert.equal(ops(c, 'closePath').length, 1);
  assert.equal(style({ fill: 'red' }).stroke, '#1d3557');
  assert.throws(() => drawShape(mockCtx(), cam(), { type: 'x' }, xf()), TypeError);
});
