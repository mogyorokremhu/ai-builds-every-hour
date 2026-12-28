import test from 'node:test';
import assert from 'node:assert/strict';
import { baumgarteBias, applyBaumgarte } from '../src/baumgarte.js';
import { solveNormals } from '../src/normal_solver.js';
import { buildContactConstraint } from '../src/contact_constraint.js';
import { createBody, STATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const near = (a, b, e = 1e-9) => assert.ok(Math.abs(a - b) < e, `${a} != ${b}`);

test('no bias within slop or when separated', () => {
  assert.equal(baumgarteBias(0.01, 1 / 60), 0);
  assert.equal(baumgarteBias(-0.004, 1 / 60), 0);
});

test('bias proportional to depth beyond slop', () => {
  near(baumgarteBias(-0.045, 0.1, { beta: 0.2, slop: 0.005 }), (0.2 * 0.04) / 0.1);
});

test('bias is clamped by maxCorrection', () => {
  near(baumgarteBias(-5, 0.1, { maxCorrection: 0.2 }), 2);
});

test('invalid dt yields zero', () => {
  assert.equal(baumgarteBias(-1, 0), 0);
});

test('applyBaumgarte keeps larger restitution bias and counts corrections', () => {
  const pts = [{ separation: -0.1, restitutionBias: 100 }, { separation: -0.1 }, { separation: 0 }];
  const n = applyBaumgarte([{ points: pts }], 1 / 60);
  assert.equal(n, 2);
  assert.equal(pts[0].bias, 100);
  assert.ok(pts[1].bias > 0);
  assert.equal(pts[2].bias, 0);
});

test('solver pushes a penetrating resting box out via bias', () => {
  const g = createBody({ type: STATIC, shapes: [box(5, 0.5)] });
  const d = createBody({ position: { x: 0, y: 0.5 }, shapes: [box(0.5)] });
  const c = buildContactConstraint(g, d, { normal: { x: 0, y: 1 }, points: [{ point: { x: 0, y: 0 }, separation: -0.1 }] });
  applyBaumgarte([c], 1 / 60);
  solveNormals([c], 10);
  near(d.v.y, c.points[0].bias, 1e-6);
  assert.ok(d.v.y > 0);
});
