import test from 'node:test';
import assert from 'node:assert/strict';
import { createSceneWorld } from '../src/scenes.js';
import { createWorld, stepWorld } from '../src/world.js';
import { buildCatapult, payloadSpeed, leverRatio } from '../src/scene_catapult.js';

test('catapult has base, arm, weight, payload and a limited pivot', () => {
  const w = createWorld();
  const c = buildCatapult(w);
  assert.equal(w.bodies.length, 4);
  assert.ok(c.joint.enableLimit);
  assert.ok(c.joint.lowerAngle < 0 && c.joint.upperAngle >= 0);
});

test('lever ratio is about 2 : 1 and the cocked weight is higher than the payload', () => {
  const c = buildCatapult(createWorld());
  const r = leverRatio(c);
  assert.ok(r > 1.5 && r < 3.5, `ratio ${r}`);
  assert.ok(c.weight.xf.p.y > c.payload.xf.p.y + 1);
});

test('catapult scene is registered with a target stack and steps finitely', () => {
  const w = createSceneWorld('catapult');
  assert.equal(w.bodies.length, 8); // ground, base, arm, weight, payload, 3 target boxes
  for (let i = 0; i < 30; i++) stepWorld(w, 1 / 60);
  for (const b of w.bodies) assert.ok(Number.isFinite(b.xf.p.x) && Number.isFinite(b.xf.p.y));
});

test('payloadSpeed reads the payload velocity', () => {
  const c = buildCatapult(createWorld());
  c.payload.v.x = 3; c.payload.v.y = 4;
  assert.equal(payloadSpeed(c), 5);
});

test('scale scales geometry and scene registers', () => {
  const big = buildCatapult(createWorld(), { scale: 2 });
  assert.ok(Math.abs(big.pivot.y - 5.2) < 1e-9);
});
