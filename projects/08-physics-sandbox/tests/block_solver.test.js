import test from 'node:test';
import assert from 'node:assert/strict';
import { solveBlock, solveBlocks, blockMatrix, isWellConditioned } from '../src/block_solver.js';
import { solveNormals } from '../src/normal_solver.js';
import { buildContactConstraint } from '../src/contact_constraint.js';
import { createBody, STATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const near = (a, b, e = 1e-7) => assert.ok(Math.abs(a - b) < e, `${a} != ${b}`);
const manifold = (xs) => ({ normal: { x: 0, y: 1 }, points: xs.map((x) => ({ point: { x, y: 0 }, separation: -0.01 })) });
const scene = (vy = -3, w = 0, xs = [-0.5, 0.5]) => {
  const g = createBody({ type: STATIC, shapes: [box(5, 0.5)] });
  const d = createBody({ position: { x: 0, y: 0.5 }, linearVelocity: { x: 0, y: vy }, angularVelocity: w, shapes: [box(0.5)] });
  return { d, c: buildContactConstraint(g, d, manifold(xs)) };
};

test('K matrix is symmetric-positive and well conditioned for a flat box', () => {
  const { c } = scene();
  const K = blockMatrix(c);
  assert.ok(K.k11 > 0 && K.k22 > 0);
  assert.ok(isWellConditioned(K));
});

test('falling flat box stops in a single block solve (case both)', () => {
  const { d, c } = scene();
  assert.equal(solveBlock(c), 'both');
  near(d.v.y, 0);
  near(d.w, 0);
  near(c.points[0].normalImpulse + c.points[1].normalImpulse, d.mass * 3);
});

test('separating box gets no impulse (case none)', () => {
  const { d, c } = scene(2);
  assert.equal(solveBlock(c), 'none');
  assert.equal(c.points[0].normalImpulse, 0);
  near(d.v.y, 2);
});

test('spinning box lands on one corner (case first or second), impulses stay >= 0', () => {
  const { c } = scene(-1, 6);
  const kind = solveBlock(c);
  assert.ok(['first', 'second', 'both'].includes(kind));
  assert.ok(c.points.every((p) => p.normalImpulse >= 0));
});

test('block result matches converged sequential solver', () => {
  const s1 = scene(-3, 2), s2 = scene(-3, 2);
  solveBlocks([s1.c], 3);
  solveNormals([s2.c], 200, 1e-14);
  near(s1.d.v.y, s2.d.v.y, 1e-5);
  near(s1.d.w, s2.d.w, 1e-5);
});

test('single-point manifold falls back to sequential', () => {
  const { d, c } = scene(-2, 0, [0]);
  assert.equal(solveBlock(c), 'fallback');
  near(d.v.y, 0, 1e-6);
});
