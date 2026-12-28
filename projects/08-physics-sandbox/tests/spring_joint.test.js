import test from 'node:test';
import assert from 'node:assert/strict';
import { createSpringJoint, extension, springEnergy } from '../src/spring_joint.js';
import { createJointList } from '../src/joint.js';
import { createBody, STATIC } from '../src/body.js';
import { circle } from '../src/shapes.js';

const ball = (x, y, o = {}) => createBody({ shapes: [circle(0.25)], position: { x, y }, ...o });

function step(L, bodies, dt, g = 0) {
  for (const b of bodies) if (b.invMass > 0) b.v.y += g * dt;
  L.solveVelocity(dt, 8);
  for (const b of bodies) { b.xf.p.x += b.v.x * dt; b.xf.p.y += b.v.y * dt; }
}

test('validates parameters', () => {
  const a = ball(0, 0), b = ball(2, 0);
  assert.throws(() => createSpringJoint(a, b, a.xf.p, b.xf.p, { frequency: 0 }), RangeError);
  assert.throws(() => createSpringJoint(a, b, a.xf.p, b.xf.p, { dampingRatio: -1 }), RangeError);
  assert.throws(() => createSpringJoint(a, b, a.xf.p, a.xf.p, { restLength: 0 }), RangeError);
});

test('stretched spring pulls bodies together and settles at rest length', () => {
  const wall = ball(0, 0, { type: STATIC });
  const b = ball(3, 0);
  const L = createJointList();
  const j = L.add(createSpringJoint(wall, b, wall.xf.p, b.xf.p, { restLength: 2, frequency: 3, dampingRatio: 0.7 }));
  assert.ok(Math.abs(extension(j) - 1) < 1e-9);
  step(L, [wall, b], 1 / 60);
  assert.ok(b.v.x < 0, 'pulled toward wall');
  for (let i = 0; i < 600; i++) step(L, [wall, b], 1 / 60);
  assert.ok(Math.abs(extension(j)) < 0.02, `ext ${extension(j)}`);
});

test('undamped spring oscillates near the requested frequency', () => {
  const wall = ball(0, 0, { type: STATIC });
  const b = ball(3, 0);
  const L = createJointList();
  L.add(createSpringJoint(wall, b, wall.xf.p, b.xf.p, { restLength: 2, frequency: 2, dampingRatio: 0 }));
  let crossings = 0, prev = b.xf.p.x - 2;
  const dt = 1 / 240;
  for (let i = 0; i < 240 * 3; i++) {
    step(L, [wall, b], dt);
    const e = b.xf.p.x - 2;
    if (prev > 0 && e <= 0) crossings++;
    prev = e;
  }
  assert.ok(crossings >= 5 && crossings <= 7, `crossings ${crossings}`); // ~2 Hz * 3 s
});

test('higher damping ratio loses more energy', () => {
  const run = (zeta) => {
    const wall = ball(0, 0, { type: STATIC });
    const b = ball(3, 0);
    const L = createJointList();
    const j = L.add(createSpringJoint(wall, b, wall.xf.p, b.xf.p, { restLength: 2, frequency: 3, dampingRatio: zeta }));
    for (let i = 0; i < 90; i++) step(L, [wall, b], 1 / 60);
    return springEnergy(j) + 0.5 * b.mass * b.v.x ** 2;
  };
  assert.ok(run(1.0) < run(0.05));
});

test('two free bodies conserve momentum', () => {
  const a = ball(0, 0), b = ball(3, 0);
  const L = createJointList();
  L.add(createSpringJoint(a, b, a.xf.p, b.xf.p, { restLength: 1.5, frequency: 2 }));
  for (let i = 0; i < 120; i++) step(L, [a, b], 1 / 60);
  assert.ok(Math.abs(a.v.x + b.v.x) < 1e-6);
});
