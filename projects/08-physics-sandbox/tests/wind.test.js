import test from 'node:test';
import assert from 'node:assert/strict';
import { createWind, addGust, addWindZone, windAt, dragForce, applyWind, terminalSpeed, windArrows, windToJSON, windFromJSON } from '../src/wind.js';
import { createBody, addShape, DYNAMIC, STATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} vs ${b}`);
const mk = (type = DYNAMIC) => { const b = createBody({ type }); addShape(b, box(0.5, 0.5)); return b; };

test('zones set/add and gusts combine', () => {
  const w = createWind({ x: 2, y: 0 });
  addWindZone(w, { shape: 'rect', x: 0, y: 0, w: 2, h: 2, wind: { x: 0, y: -5 } });
  addWindZone(w, { shape: 'circle', x: 10, y: 0, r: 1, wind: { x: 1, y: 1 }, mode: 'add' });
  assert.deepEqual(windAt(w, { x: 0, y: 0 }), { x: 0, y: -5 });
  assert.deepEqual(windAt(w, { x: 10, y: 0 }), { x: 3, y: 1 });
  addGust(w, { dir: { x: 0, y: 2 }, amp: 3, period: 4 });
  const g = windAt(w, { x: 50, y: 50 }, 1); // sin(pi/2)=1
  near(g.x, 2); near(g.y, 3);
  assert.throws(() => addGust(w, { period: 0 }), RangeError);
});

test('drag is quadratic and opposes relative motion', () => {
  const w = createWind();
  const f1 = dragForce(w, { x: 0, y: 0 }, { x: 5, y: 0 });
  const f2 = dragForce(w, { x: 0, y: 0 }, { x: 10, y: 0 });
  near(f2.x / f1.x, 4);
  const f3 = dragForce(w, { x: 5, y: 0 }, { x: 5, y: 0 });
  assert.deepEqual(f3, { x: 0, y: 0 });
  assert.ok(dragForce(w, { x: 8, y: 0 }, { x: 0, y: 0 }).x < 0);
});

test('applyWind pushes dynamic bodies only and respects area', () => {
  const w = createWind({ x: 10, y: 0 });
  const a = mk(), s = mk(STATIC), big = mk(); big.windArea = 2;
  assert.equal(applyWind([a, s, big], w), 2);
  assert.equal(s.force.x, 0);
  near(big.force.x, 2 * a.force.x);
});

test('terminal speed matches balance of drag and weight', () => {
  const w = createWind();
  const vt = terminalSpeed(w, 2, 9.81, 0.5, 1);
  const f = dragForce(w, { x: 0, y: vt }, { x: 0, y: 0 }, 0.5, 1);
  near(-f.y, 2 * 9.81, 1e-6);
});

test('arrows grid and JSON round-trip', () => {
  const w = createWind({ x: 1, y: 0 });
  addGust(w, { amp: 1, period: 2 }); addWindZone(w, { x: 0, y: 0, w: 1, h: 1, wind: { x: 0, y: 4 } });
  assert.equal(windArrows(w, { x0: 0, y0: 0, x1: 4, y1: 2 }, 1).length, 15);
  const w2 = windFromJSON(windToJSON(w));
  assert.deepEqual(windAt(w2, { x: 0, y: 0 }, 0.7), windAt(w, { x: 0, y: 0 }, 0.7));
});
