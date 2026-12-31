import test from 'node:test';
import assert from 'node:assert/strict';
import { checkDeterminism, checkRows, matchStrip, drawCheck } from '../src/determinism_checker.js';
import { createWorld, addBody } from '../src/world.js';
import { createBody } from '../src/body.js';
import { box } from '../src/shapes.js';

const make = () => {
  const w = createWorld();
  addBody(w, createBody({ position: { x: 0, y: 5 }, shapes: [box(0.5)] }));
  return w;
};

test('identical scenes are deterministic', () => {
  const r = checkDeterminism(make, { runs: 3, steps: 30 });
  assert.equal(r.deterministic, true);
  assert.equal(r.hashes.length, 3);
  assert.equal(checkRows(r)[0][1], 'DETERMINISTIC');
});

test('nondeterministic scene reports first divergence', () => {
  let n = 0;
  const bad = () => { const w = make(); w.bodies[0].v.x = n++ === 1 ? 1 : 0; return w; };
  const r = checkDeterminism(bad, { runs: 3, steps: 20 });
  assert.equal(r.deterministic, false);
  assert.deepEqual(r.divergences.map((d) => d.run), [1]);
  assert.equal(r.divergences[0].step, 0);
  assert.ok(checkRows(r).some(([k]) => k === 'Run 1'));
});

test('strip marks diverging runs and draws cells', () => {
  let n = 0;
  const bad = () => { const w = make(); if (n++ === 1) w.bodies[0].v.x = 2; return w; };
  const r = checkDeterminism(bad, { runs: 2, steps: 10 });
  const s = matchStrip(r, 5);
  assert.ok(s[0].every(Boolean));
  assert.ok(s[1].some((v) => !v));
  let cells = 0;
  drawCheck({ set fillStyle(v) {}, fillRect() { cells++; } }, r, 0, 0, 100, 20, 5);
  assert.equal(cells, 10);
  assert.throws(() => checkDeterminism(make, { runs: 1 }));
});
