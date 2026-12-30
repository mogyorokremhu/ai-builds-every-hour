import test from 'node:test';
import assert from 'node:assert/strict';
import { setConveyor, clearConveyor, isConveyor, surfaceVelocity, conveyorTarget, solveConveyorFrictionOnce, matchTime, conveyorToJSON, conveyorFromJSON } from '../src/conveyor.js';
import { solveNormalOnce } from '../src/normal_solver.js';
import { buildContactConstraint } from '../src/contact_constraint.js';
import { createBody, STATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const near = (a, b, e = 1e-6) => assert.ok(Math.abs(a - b) < e, `${a} vs ${b}`);
const setup = (speed, mu, angle = 0) => {
  const belt = createBody({ type: STATIC, angle, shapes: [box(5, 0.5)] });
  if (speed) setConveyor(belt, speed);
  const d = createBody({ position: { x: 0, y: 0.5 }, linearVelocity: { x: 0, y: -1 }, shapes: [box(0.5)] });
  const c = buildContactConstraint(belt, d, { normal: { x: 0, y: 1 }, points: [{ point: { x: 0, y: 0 }, separation: 0 }] });
  c.friction = mu;
  return { belt, d, c };
};

test('surface velocity follows the body rotation', () => {
  const b = createBody({ type: STATIC, angle: Math.PI / 2, shapes: [box(1)] });
  setConveyor(b, 3);
  near(surfaceVelocity(b).x, 0); near(surfaceVelocity(b).y, 3);
  assert.ok(isConveyor(b));
  clearConveyor(b);
  assert.deepEqual(surfaceVelocity(b), { x: 0, y: 0 });
  assert.throws(() => setConveyor(b, 1, { x: 0, y: 0 }), RangeError);
});

test('a resting box is dragged toward belt speed', () => {
  const { d, c } = setup(2, 0.8);
  for (let i = 0; i < 20; i++) { solveNormalOnce(c); solveConveyorFrictionOnce(c); }
  assert.ok(d.v.x > 0.5, `vx=${d.v.x}`);
});

test('friction cone caps the pull; plain belt of speed 0 gives zero target', () => {
  const lo = setup(2, 0.0); // frictionless: no pull
  for (let i = 0; i < 10; i++) { solveNormalOnce(lo.c); solveConveyorFrictionOnce(lo.c); }
  near(lo.d.v.x, 0);
  const { belt, d, c } = setup(0, 0.5);
  near(conveyorTarget(belt, d, c.tangent), 0);
});

test('matchTime and JSON round-trip', () => {
  near(matchTime(4.905, 0.5), 1);
  assert.equal(matchTime(1, 0), Infinity);
  const a = createBody({ type: STATIC, shapes: [box(1)] });
  setConveyor(a, -2, { x: 3, y: 4 });
  const j = JSON.parse(JSON.stringify(conveyorToJSON(a)));
  const b = conveyorFromJSON(createBody({ type: STATIC, shapes: [box(1)] }), j);
  near(b.conveyor.speed, -2); near(b.conveyor.dir.x, 0.6);
  assert.equal(conveyorToJSON(conveyorFromJSON(b, null)), null);
});
