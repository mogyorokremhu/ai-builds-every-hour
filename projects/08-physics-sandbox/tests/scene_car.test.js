import test from 'node:test';
import assert from 'node:assert/strict';
import { createSceneWorld } from '../src/scenes.js';
import { createWorld, stepWorld } from '../src/world.js';
import { buildCar, setDrive } from '../src/scene_car.js';

test('car has chassis, two wheels and two motor joints', () => {
  const w = createWorld();
  const c = buildCar(w, { y: 0 });
  assert.equal(c.wheels.length, 2);
  assert.equal(c.joints.length, 2);
  assert.equal(w.bodies.length, 3);
  assert.ok(c.joints.every((j) => j.enableMotor));
  assert.ok(c.chassis.xf.p.y > c.wheels[0].xf.p.y);
});

test('wheels sit symmetric about the chassis', () => {
  const w = createWorld();
  const c = buildCar(w, { x: 4, wheelBase: 3 });
  assert.ok(Math.abs(c.wheels[0].xf.p.x + c.wheels[1].xf.p.x - 8) < 1e-9);
  assert.ok(Math.abs(c.wheels[1].xf.p.x - c.wheels[0].xf.p.x - 3) < 1e-9);
});

test('wheel bottoms touch the ground line and scale works', () => {
  const w = createWorld();
  const c = buildCar(w, { y: 1, wheelRadius: 0.4 });
  for (const wh of c.wheels) assert.ok(Math.abs(wh.xf.p.y - 0.4 - 1) < 1e-9);
  const big = buildCar(createWorld(), { y: 0, scale: 2 });
  assert.ok(Math.abs(big.wheels[0].xf.p.y - 0.7) < 1e-9);
});

test('setDrive updates motor speed and torque on both joints', () => {
  const c = buildCar(createWorld(), { driveSpeed: -5, maxTorque: 50 });
  assert.ok(c.joints.every((j) => j.motorSpeed === -5 && j.maxMotorTorque === 50));
  setDrive(c, 0, 500);
  assert.ok(c.joints.every((j) => j.motorSpeed === 0 && j.maxMotorTorque === 500));
  setDrive(c, 3);
  assert.ok(c.joints.every((j) => j.motorSpeed === 3 && j.maxMotorTorque === 500));
});

test('car scene is registered', () => {
  const w = createSceneWorld('car');
  assert.equal(w.bodies.length, 5); // ground, ramp, chassis, 2 wheels
  for (let i = 0; i < 30; i++) stepWorld(w, 1 / 60);
  for (const b of w.bodies) assert.ok(Number.isFinite(b.xf.p.x));
});
