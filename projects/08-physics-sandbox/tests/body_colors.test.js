import test from 'node:test';
import assert from 'node:assert/strict';
import { Camera } from '../src/camera.js';
import { circle } from '../src/shapes.js';
import { createBody } from '../src/body.js';
import { bodyStyle, mix, parseHex, toHex, drawColoredBody, PALETTE } from '../src/body_colors.js';

test('hex parse/format roundtrip and mix', () => {
  assert.deepEqual(parseHex('#ff8000'), [255, 128, 0]);
  assert.equal(toHex([255, 128, 0]), '#ff8000');
  assert.equal(mix('#000000', '#ffffff', 0.5), '#808080');
  assert.throws(() => parseHex('red'));
});

test('palette differs per body type', () => {
  const s = createBody({ type: 'static', shapes: [circle(1)] });
  const d = createBody({ type: 'dynamic', shapes: [circle(1)] });
  assert.equal(bodyStyle(s).fill, PALETTE.static.fill);
  assert.equal(bodyStyle(d).fill, PALETTE.dynamic.fill);
});

test('sleeping body is dimmed and desaturated', () => {
  const d = createBody({ type: 'dynamic', shapes: [circle(1)] });
  const awake = bodyStyle(d);
  d.awake = false;
  const asleep = bodyStyle(d);
  assert.notEqual(asleep.fill, awake.fill);
  assert.ok(asleep.alpha < awake.alpha);
});

test('drawColoredBody paints with the computed fill', () => {
  const sets = [];
  const ctx = new Proxy({}, { get: () => () => {}, set: (t, k, v) => { sets.push([k, v]); return true; } });
  const d = createBody({ type: 'kinematic', shapes: [circle(1)] });
  drawColoredBody(ctx, new Camera({ width: 100, height: 100, zoom: 10 }), d);
  assert.ok(sets.some(([k, v]) => k === 'fillStyle' && v === PALETTE.kinematic.fill));
});
