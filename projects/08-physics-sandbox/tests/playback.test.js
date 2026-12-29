import test from 'node:test';
import assert from 'node:assert/strict';
import { Playback } from '../src/playback.js';
import { createWorld, addBody } from '../src/world.js';
import { createBody } from '../src/body.js';
import { circle } from '../src/shapes.js';

function world() {
  const w = createWorld();
  const b = addBody(w, createBody({ position: { x: 0, y: 10 }, shapes: [circle(0.5)] }));
  return { w, b };
}

test('paused update does nothing, step advances exactly n', () => {
  const { w, b } = world();
  const p = new Playback({ paused: true });
  const y0 = b.xf.p.y;
  assert.equal(p.update(w, 1), 0);
  assert.equal(b.xf.p.y, y0);
  assert.equal(p.step(w, 3), 3);
  assert.equal(p.stepsTaken, 3);
  assert.ok(b.xf.p.y < y0);
});

test('slow motion takes fewer steps than real time', () => {
  const a = new Playback({ speed: 1 });
  const s = new Playback({ speed: 0.25 });
  const wa = world().w, ws = world().w;
  const na = a.update(wa, 0.1), ns = s.update(ws, 0.1);
  assert.ok(ns < na);
  assert.equal(na, 6);
  assert.equal(ns, 1);
});

test('cycleSpeed walks presets and clamps', () => {
  const p = new Playback();
  assert.equal(p.cycleSpeed(-1), 0.5);
  assert.equal(p.cycleSpeed(-1), 0.25);
  assert.equal(p.cycleSpeed(-1), 0.1);
  assert.equal(p.cycleSpeed(-1), 0.1);
  p.setSpeed(2);
  assert.equal(p.cycleSpeed(1), 2);
  assert.throws(() => p.setSpeed(0));
});

test('toggle and label', () => {
  const p = new Playback({ speed: 0.5 });
  assert.equal(p.label(), 'x0.5');
  assert.equal(p.toggle(), true);
  assert.equal(p.label(), 'PAUSED');
  assert.equal(p.toggle(), false);
});
