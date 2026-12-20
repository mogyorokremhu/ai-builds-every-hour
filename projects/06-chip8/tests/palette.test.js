import test from 'node:test';
import assert from 'node:assert/strict';
import { Display } from '../src/display.js';
import { CanvasRenderer } from '../src/canvas-renderer.js';
import { PALETTES, makePalette, getPalette, colourRuns, colourHistogram } from '../src/palette.js';

function fakeCtx() {
  const calls = [];
  return { calls, fillStyle: '', fillRect(x, y, w, h) { calls.push([this.fillStyle, x, y, w, h]); } };
}

function demo() {
  const d = new Display();
  d.planes[0][0] = 1; d.planes[0][1] = 1; d.planes[1][1] = 1; d.planes[1][2] = 1;
  return d;
}

test('colour runs split by colour index', () => {
  const r = colourRuns(demo());
  assert.deepEqual(r[1], [{ x: 0, y: 0, w: 1 }]);
  assert.deepEqual(r[3], [{ x: 1, y: 0, w: 1 }]);
  assert.deepEqual(r[2], [{ x: 2, y: 0, w: 1 }]);
});

test('histogram counts indices', () => {
  const h = colourHistogram(demo());
  assert.deepEqual(h, [64 * 32 - 3, 1, 1, 1]);
});

test('palette validation', () => {
  assert.throws(() => makePalette(['#000000']), RangeError);
  assert.throws(() => makePalette(['#000', '#111111', '#222222', '#333333']), RangeError);
  assert.throws(() => getPalette('nope'), RangeError);
  assert.deepEqual(makePalette(['#ABCDEF', '#000000', '#111111', '#222222'])[0], '#abcdef');
  for (const n of Object.keys(PALETTES)) assert.equal(getPalette(n).length, 4);
});

test('renderer paints each colour with its palette entry', () => {
  const ctx = fakeCtx();
  const r = new CanvasRenderer(ctx, { scale: 2 });
  r.setPalette('sunset');
  assert.equal(r.render(demo()), true);
  const styles = ctx.calls.map((c) => c[0]);
  assert.deepEqual(styles, [PALETTES.sunset[0], PALETTES.sunset[1], PALETTES.sunset[2], PALETTES.sunset[3]]);
  r.setPalette(null);
  const ctx2 = ctx.calls.length;
  r.render(demo());
  assert.equal(ctx.calls[ctx2][0], r.colors.off);
});
