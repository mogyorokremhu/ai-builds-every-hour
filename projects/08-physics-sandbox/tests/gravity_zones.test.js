import test from 'node:test';
import assert from 'node:assert/strict';
import { gravityFromAngle, createField, addZone, removeZone, inZone, gravityAt, stepInField, fieldToJSON, fieldFromJSON } from '../src/gravity_zones.js';
import { createBody } from '../src/body.js';
import { box } from '../src/shapes.js';

const near = (a, b) => assert.ok(Math.abs(a - b) < 1e-9, `${a} vs ${b}`);

test('gravityFromAngle points along the angle', () => {
  const g = gravityFromAngle(10, 90); near(g.x, 0); near(g.y, 10);
  const h = gravityFromAngle(5, 0); near(h.x, 5); near(h.y, 0);
});

test('zones: containment, set vs add, removal', () => {
  const f = createField({ x: 0, y: 10 });
  const a = addZone(f, { shape: 'rect', x: 0, y: 0, w: 4, h: 4, gravity: { x: 0, y: -10 } });
  addZone(f, { shape: 'circle', x: 10, y: 0, r: 2, gravity: { x: 3, y: 0 }, mode: 'add' });
  assert.ok(inZone(f.zones[0], { x: 1.9, y: -1.9 }));
  assert.ok(!inZone(f.zones[0], { x: 2.1, y: 0 }));
  assert.deepEqual(gravityAt(f, { x: 0, y: 0 }), { x: 0, y: -10 });
  assert.deepEqual(gravityAt(f, { x: 10, y: 1 }), { x: 3, y: 10 });
  assert.deepEqual(gravityAt(f, { x: 50, y: 50 }), { x: 0, y: 10 });
  assert.ok(removeZone(f, a)); assert.ok(!removeZone(f, a));
  assert.deepEqual(gravityAt(f, { x: 0, y: 0 }), { x: 0, y: 10 });
});

test('body falls up inside a flipped zone and down outside', () => {
  const f = createField({ x: 0, y: 10 });
  addZone(f, { x: 0, y: 0, w: 100, h: 100, gravity: { x: 0, y: -10 } });
  const up = createBody({ shapes: [box(0.5, 0.5)] });
  for (let i = 0; i < 30; i++) stepInField(up, 1 / 60, f);
  assert.ok(up.v.y < -4);
  const out = createBody({ position: { x: 500, y: 0 }, shapes: [box(0.5, 0.5)] });
  for (let i = 0; i < 30; i++) stepInField(out, 1 / 60, f);
  assert.ok(out.v.y > 4);
});

test('bad input throws and JSON round-trips', () => {
  const f = createField();
  assert.throws(() => addZone(f, { shape: 'tri', x: 0, y: 0, gravity: { x: 0, y: 0 } }), TypeError);
  assert.throws(() => addZone(f, { shape: 'circle', x: 0, y: 0, r: 0, gravity: { x: 0, y: 0 } }), RangeError);
  addZone(f, { shape: 'circle', x: 1, y: 2, r: 3, gravity: { x: 1, y: 1 } });
  const g = fieldFromJSON(JSON.parse(JSON.stringify(fieldToJSON(f))));
  assert.deepEqual(gravityAt(g, { x: 1, y: 2 }), { x: 1, y: 1 });
});
