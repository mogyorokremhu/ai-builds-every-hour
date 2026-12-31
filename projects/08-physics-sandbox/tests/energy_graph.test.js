import test from 'node:test';
import assert from 'node:assert/strict';
import { createBody } from '../src/body.js';
import { circle } from '../src/shapes.js';
import { measureEnergy, EnergyHistory, seriesPoints, drawEnergyGraph } from '../src/energy_graph.js';

const ball = (o = {}) => createBody({ shapes: [circle(0.5)], ...o });

test('kinetic energy is half m v squared', () => {
  const b = ball({ linearVelocity: { x: 3, y: 4 } });
  const e = measureEnergy([b]);
  assert.ok(Math.abs(e.kinetic - 0.5 * b.mass * 25) < 1e-9);
});

test('potential energy uses height and gravity', () => {
  const b = ball({ position: { x: 0, y: 2 } });
  const e = measureEnergy([b], { x: 0, y: -10 });
  assert.ok(Math.abs(e.potential - b.mass * 20) < 1e-9);
});

test('static bodies are ignored and momentum sums', () => {
  const s = createBody({ type: 'static', shapes: [circle(1)] });
  const a = ball({ linearVelocity: { x: 1, y: 0 } }), c = ball({ linearVelocity: { x: -1, y: 0 } });
  const e = measureEnergy([s, a, c]);
  assert.ok(Math.abs(e.momentum.x) < 1e-9);
  assert.equal(e.kinetic, 2 * 0.5 * a.mass);
});

test('history caps capacity and reports drift', () => {
  const h = new EnergyHistory(3);
  [10, 10, 11, 12].forEach((t) => h.push({ total: t, kinetic: 0, potential: t }));
  assert.equal(h.samples.length, 3);
  assert.deepEqual(h.series('total'), [10, 11, 12]);
  assert.ok(Math.abs(h.drift() - 0.2) < 1e-9);
});

test('seriesPoints maps min to bottom and max to top', () => {
  const p = seriesPoints([0, 10], { x: 0, y: 0, w: 100, h: 50 }, 0, 10);
  assert.equal(p[0].y, 50); assert.equal(p[1].y, 0); assert.equal(p[1].x, 100);
});

test('drawEnergyGraph draws a line per series with data', () => {
  const calls = [];
  const ctx = new Proxy({}, { get: (_, k) => (...a) => calls.push(k), set: () => true });
  const h = new EnergyHistory();
  for (let i = 0; i < 5; i++) h.push({ kinetic: i, potential: 5 - i, total: 5 });
  assert.equal(drawEnergyGraph(ctx, h, { x: 0, y: 0, w: 100, h: 50 }), 3);
  assert.equal(calls.filter((c) => c === 'stroke').length, 3);
});
