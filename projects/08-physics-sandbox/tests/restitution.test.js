import test from 'node:test';
import assert from 'node:assert/strict';
import { combineRestitution, bodyRestitution, prepareRestitution, solveRestitutionOnce } from '../src/restitution.js';
import { solveNormalOnce } from '../src/normal_solver.js';
import { buildContactConstraint } from '../src/contact_constraint.js';
import { createBody, STATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const near = (a, b, e = 1e-6) => assert.ok(Math.abs(a - b) < e, `${a} != ${b}`);
const setup = (vy, e) => {
  const g = createBody({ type: STATIC, shapes: [box(5, 0.5)] });
  const d = createBody({ position: { x: 0, y: 0.5 }, linearVelocity: { x: 0, y: vy }, shapes: [box(0.5)] });
  d.restitution = e;
  const c = buildContactConstraint(g, d, { normal: { x: 0, y: 1 }, points: [{ point: { x: 0, y: 0 }, separation: 0 }] });
  return { d, c };
};

test('combine takes max and clamps negatives', () => {
  assert.equal(combineRestitution(0.2, 0.7), 0.7);
  assert.equal(combineRestitution(-1, -2), 0);
});

test('bodyRestitution default and property', () => {
  const b = createBody({ shapes: [box(1)] });
  assert.equal(bodyRestitution(b), 0);
  b.restitution = 0.4;
  assert.equal(bodyRestitution(b), 0.4);
});

test('fast impact bounces with e * incoming speed', () => {
  const { d, c } = setup(-10, 0.5);
  prepareRestitution(c);
  for (let i = 0; i < 10; i++) solveNormalOnce(c);
  near(d.v.y, 0, 1e-6);
  for (let i = 0; i < 10; i++) solveRestitutionOnce(c);
  near(d.v.y, 5, 1e-6);
});

test('slow impact below threshold does not bounce', () => {
  const { d, c } = setup(-0.5, 0.9);
  prepareRestitution(c, 1);
  assert.equal(c.points[0].bounce, 0);
  for (let i = 0; i < 10; i++) solveNormalOnce(c);
  assert.equal(solveRestitutionOnce(c), 0);
  near(d.v.y, 0, 1e-6);
});

test('zero restitution gives no bounce even when fast', () => {
  const { d, c } = setup(-10, 0);
  prepareRestitution(c);
  for (let i = 0; i < 10; i++) solveNormalOnce(c);
  solveRestitutionOnce(c);
  near(d.v.y, 0, 1e-6);
});
