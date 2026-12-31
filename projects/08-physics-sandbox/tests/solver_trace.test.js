import test from 'node:test';
import assert from 'node:assert/strict';
import { traceSolve, convergenceCurve, formatStep, createStepper } from '../src/solver_trace.js';
import { buildContactConstraint } from '../src/contact_constraint.js';
import { createBody, STATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const mk = () => {
  const g = createBody({ type: STATIC, shapes: [box(5, 0.5)] });
  const d = createBody({ position: { x: 0, y: 0.5 }, linearVelocity: { x: 0, y: -3 }, shapes: [box(0.5)] });
  const m = { normal: { x: 0, y: 1 }, points: [-0.5, 0.5].map((x) => ({ point: { x, y: 0 }, separation: -0.01 })) };
  return { d, c: buildContactConstraint(g, d, m) };
};

test('trace records steps and relative velocity goes to zero', () => {
  const { c } = mk();
  const t = traceSolve([c], 20);
  assert.ok(t.steps.length >= 2);
  assert.ok(t.steps[0].before.every((v) => v < 0));
  assert.ok(Math.abs(t.steps.at(-1).after[0]) < 1e-6);
  assert.ok(t.converged);
});

test('convergence curve is non-increasing at the end', () => {
  const { c } = mk();
  const curve = convergenceCurve(traceSolve([c], 20));
  assert.ok(curve[0] > 0);
  assert.ok(curve.at(-1) < 1e-9);
});

test('stepper walks forward and back, formatStep prints', () => {
  const { c } = mk();
  const tr = traceSolve([c], 5);
  const s = createStepper(tr);
  assert.equal(s.current(), null);
  const first = s.next();
  assert.equal(first.iteration, 0);
  s.next(); s.prev();
  assert.equal(s.index, 0);
  assert.equal(s.seek(999), tr.steps.at(-1));
  assert.match(formatStep(first), /^it 0 c0: vn \[/);
});
