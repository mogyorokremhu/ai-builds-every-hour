import test from 'node:test';
import assert from 'node:assert/strict';
import { createStepper, advance, interpolate, renderPosition } from '../src/timestep.js';
import { createWorld, addBody } from '../src/world.js';
import { createBody } from '../src/body.js';
import { circle } from '../src/shapes.js';

test('steps whole dt multiples and keeps the remainder as alpha', () => {
  const w = createWorld(), s = createStepper({ dt: 0.01 });
  assert.equal(advance(s, w, 0.025), 2);
  assert.equal(w.stepCount, 2);
  assert.ok(Math.abs(s.alpha - 0.5) < 1e-9);
});
test('small frames accumulate until a step fires', () => {
  const w = createWorld(), s = createStepper({ dt: 0.1 });
  assert.equal(advance(s, w, 0.04), 0);
  assert.equal(advance(s, w, 0.04), 0);
  assert.equal(advance(s, w, 0.04), 1);
});
test('maxSteps caps work and drops excess time', () => {
  const w = createWorld(), s = createStepper({ dt: 0.01, maxSteps: 3 });
  assert.equal(advance(s, w, 1), 3);
  assert.equal(s.dropped, 97);
  assert.ok(s.alpha >= 0 && s.alpha < 1);
});
test('interpolation and render position', () => {
  assert.equal(interpolate(0, 10, 0.25), 2.5);
  const b = addBody(createWorld(), createBody({ shapes: [circle(1)], position: { x: 10, y: 4 } }));
  assert.deepEqual(renderPosition({ x: 0, y: 0 }, b, 0.5), { x: 5, y: 2 });
});
test('rejects bad inputs', () => {
  assert.throws(() => createStepper({ dt: 0 }));
  assert.throws(() => advance(createStepper(), createWorld(), -1));
});
