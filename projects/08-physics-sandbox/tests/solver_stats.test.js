import test from 'node:test';
import assert from 'node:assert/strict';
import { createStats, solveWithStats, averageSweeps, convergenceRate, suggestIterations, createIterationTuner } from '../src/solver_stats.js';
import { buildContactConstraint } from '../src/contact_constraint.js';
import { createBody, STATIC } from '../src/body.js';
import { box } from '../src/shapes.js';
import { setContactFriction } from '../src/friction_solver.js';

const contact = () => {
  const g = createBody({ type: STATIC, shapes: [box(5, 0.5)] });
  const d = createBody({ position: { x: 0, y: 0.5 }, linearVelocity: { x: 0, y: -3 }, shapes: [box(0.5)] });
  const m = { normal: { x: 0, y: 1 }, points: [-0.5, 0.5].map((x) => ({ point: { x, y: 0 }, separation: -0.01 })) };
  const c = buildContactConstraint(g, d, m);
  setContactFriction(c);
  return { d, c };
};

test('solveWithStats converges and records residuals', () => {
  const { d, c } = contact();
  const stats = createStats();
  const r = solveWithStats([c], 40, 1e-6, stats);
  assert.ok(r.converged);
  assert.equal(r.residuals.length, r.sweeps);
  assert.ok(Math.abs(d.v.y) < 1e-3);
  assert.equal(stats.steps, 1);
  assert.equal(stats.points, 2);
  assert.equal(stats.converged, 1);
});

test('stops at the cap when tolerance is unreachable', () => {
  const { c } = contact();
  const r = solveWithStats([c], 3, -1);
  assert.equal(r.sweeps, 3);
  assert.equal(r.converged, false);
});

test('averageSweeps over several steps', () => {
  const stats = createStats();
  assert.equal(averageSweeps(stats), 0);
  solveWithStats([contact().c], 20, 1e-6, stats);
  solveWithStats([contact().c], 20, 1e-6, stats);
  assert.equal(averageSweeps(stats), stats.sweeps / 2);
});

test('convergenceRate of a halving sequence', () => {
  assert.ok(Math.abs(convergenceRate([8, 4, 2, 1]) - 0.5) < 1e-12);
  assert.ok(Number.isNaN(convergenceRate([1])));
});

test('suggestIterations predicts and clamps', () => {
  assert.equal(suggestIterations([1, 0.5, 0.25], 1 / 1024, 1, 30), 10);
  assert.equal(suggestIterations([1, 0.5], 1e-12, 4, 20), 20);
  assert.equal(suggestIterations([1, 2, 4], 1e-4, 4, 30), 4);
});

test('tuner grows on failure and shrinks on easy solves', () => {
  const t = createIterationTuner({ min: 4, max: 12, start: 10 });
  t.report({ converged: false, sweeps: 10 });
  assert.equal(t.iterations, 11);
  t.report({ converged: true, sweeps: 2 });
  assert.equal(t.iterations, 10);
  for (let i = 0; i < 20; i++) t.report({ converged: true, sweeps: 1 });
  assert.equal(t.iterations, 4);
});
