import test from 'node:test';
import assert from 'node:assert/strict';
import { Camera } from '../src/camera.js';
import { niceSpacing, gridLines, drawGrid } from '../src/draw_grid.js';

function mockCtx() {
  const calls = [];
  return new Proxy({ calls }, {
    get: (t, k) => (k in t ? t[k] : (...a) => calls.push([k, ...a])),
    set: (t, k, v) => { calls.push(['set', k, v]); t[k] = v; return true; },
  });
}

test('niceSpacing returns 1/2/5 x 10^k and respects the pixel minimum', () => {
  assert.equal(niceSpacing(50), 0.5);
  assert.equal(niceSpacing(10), 2);
  assert.equal(niceSpacing(1000), 0.02);
  for (const z of [1, 3, 7, 50, 333]) assert.ok(niceSpacing(z) * z >= 20 - 1e-9);
});

test('gridLines covers the range and marks every 5th line major', () => {
  const l = gridLines(-1.2, 5.1, 1);
  assert.deepEqual(l.map((x) => x.value), [-1, 0, 1, 2, 3, 4, 5]);
  assert.deepEqual(l.filter((x) => x.major).map((x) => x.value), [0, 5]);
});

test('drawGrid strokes lines and the axes in axis color', () => {
  const c = mockCtx();
  const step = drawGrid(c, new Camera({ width: 200, height: 200, zoom: 10 }));
  assert.equal(step, 2);
  assert.ok(c.calls.filter((x) => x[0] === 'stroke').length > 10);
  assert.ok(c.calls.some((x) => x[0] === 'set' && x[1] === 'strokeStyle' && x[2] === '#8a93a6'));
});

test('drawGrid skips axes when off or out of view', () => {
  const c = mockCtx();
  drawGrid(c, new Camera({ width: 200, height: 200, zoom: 10 }), { showAxes: false });
  assert.ok(!c.calls.some((x) => x[0] === 'set' && x[2] === '#8a93a6'));
  const d = mockCtx();
  drawGrid(d, new Camera({ width: 200, height: 200, zoom: 10, center: { x: 100, y: 100 } }));
  assert.ok(!d.calls.some((x) => x[0] === 'set' && x[2] === '#8a93a6'));
});
