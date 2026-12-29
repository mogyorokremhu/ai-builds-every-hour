import test from 'node:test';
import assert from 'node:assert/strict';
import { createSceneWorld } from '../src/scenes.js';
import { createWorld } from '../src/world.js';
import { buildCradle, ballXs, pulledPosition } from '../src/scene_cradle.js';

test('cradle scene: ground + beam + 5 balls, 5 joints', () => {
  const w = createSceneWorld('cradle');
  assert.equal(w.bodies.length, 7);
  assert.equal(w.joints.joints.length, 5);
});

test('ballXs is symmetric and nearly touching', () => {
  const xs = ballXs(5, 0.4);
  assert.ok(Math.abs(xs[0] + xs[4]) < 1e-9);
  assert.ok(Math.abs(xs[1] - xs[0] - 0.801) < 1e-9);
});

test('pulledPosition keeps string length', () => {
  const p = pulledPosition(1, 5, 3, 0.9);
  assert.ok(Math.abs(Math.hypot(p.x - 1, p.y - 5) - 3) < 1e-9);
  assert.ok(p.x < 1);
});

test('only the lifted ball is raised; rest hang straight down', () => {
  const w = createWorld();
  const { balls } = buildCradle(w, 4, { lifted: 1 });
  assert.ok(balls[0].xf.p.y > balls[1].xf.p.y);
  assert.equal(balls[1].xf.p.y, balls[2].xf.p.y);
});
