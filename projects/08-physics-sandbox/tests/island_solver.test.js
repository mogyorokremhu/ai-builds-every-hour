import test from 'node:test';
import assert from 'node:assert/strict';
import { solveIsland, solveIslands } from '../src/island_solver.js';
import { buildIslands } from '../src/islands.js';
import { buildContactConstraint } from '../src/contact_constraint.js';
import { createBody, STATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const mf = (x = 0) => ({ normal: { x: 0, y: 1 }, points: [{ point: { x: x - 0.5, y: 0 }, separation: -0.01 }, { point: { x: x + 0.5, y: 0 }, separation: -0.01 }] });
const manifold = mf(0);
const ground = () => createBody({ type: STATIC, shapes: [box(5, 0.5)] });
const faller = (x, vy) => createBody({ position: { x, y: 0.5 }, linearVelocity: { x: 0, y: vy }, shapes: [box(0.5)] });

test('solveIsland stops a falling box and reports convergence', () => {
  const g = ground(), d = faller(0, -3);
  const c = buildContactConstraint(g, d, manifold);
  const r = solveIsland({ bodies: [d], contacts: [c] }, { iterations: 30 });
  assert.ok(r.converged);
  assert.ok(Math.abs(d.v.y) < 1e-5);
  assert.equal(r.contacts, 1);
});

test('empty island costs nothing', () => {
  const r = solveIsland({ bodies: [faller(0, 0)], contacts: [] });
  assert.deepEqual(r, { iterations: 0, residual: 0, contacts: 0, converged: true });
});

test('islands are solved independently: a resting island exits sooner than a falling one', () => {
  const g = ground();
  const a = faller(0, 0), b = faller(10, -5);
  const ca = buildContactConstraint(g, a, manifold), cb = buildContactConstraint(g, b, mf(10));
  const islands = buildIslands([g, a, b], [ca, cb]);
  const out = solveIslands(islands, { tolerance: 1e-9, baseIterations: 40, maxIterations: 60 });
  assert.equal(out.islands.length, 2);
  assert.ok(out.islands[0].iterations <= out.islands[1].iterations);
  assert.ok(Math.abs(b.v.y) < 1e-5);
  assert.ok(out.totalIterations > 0);
});

test('iteration budget grows with island size but is capped', () => {
  const g = ground();
  const bodies = [], cs = [];
  for (let i = 0; i < 6; i++) { const d = faller(i * 2, -4); bodies.push(d); cs.push(buildContactConstraint(g, d, mf(i * 2))); }
  const small = solveIslands([{ bodies: [bodies[0]], contacts: [cs[0]] }], { tolerance: 0 });
  assert.equal(small.islands[0].iterations, 9); // ceil(8 + 0.5)
  const big = solveIslands([{ bodies, contacts: cs }], { tolerance: 0, maxIterations: 10 });
  assert.equal(big.islands[0].iterations, 10);
});
