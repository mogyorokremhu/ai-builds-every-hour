import test from 'node:test';
import assert from 'node:assert/strict';
import { createSceneWorld } from '../src/scenes.js';
import { createWorld, stepWorld } from '../src/world.js';
import { buildRagdoll, RAGDOLL_LIMITS, headHeight } from '../src/scene_ragdoll.js';

test('ragdoll has 10 bodies and 9 limited joints', () => {
  const w = createWorld();
  const r = buildRagdoll(w);
  assert.equal(Object.keys(r.parts).length, 10);
  assert.equal(r.joints.length, 9);
  assert.equal(Object.keys(RAGDOLL_LIMITS).length, 9);
  assert.equal(w.bodies.length, 10);
});

test('head starts above the torso and arms hang symmetric', () => {
  const w = createWorld();
  const r = buildRagdoll(w, { x: 3 });
  assert.ok(headHeight(r) > r.parts.torso.xf.p.y);
  const l = r.parts.upperArmL.xf.p.x - 3, rr = r.parts.upperArmR.xf.p.x - 3;
  assert.ok(Math.abs(l + rr) < 1e-9);
});

test('scale scales height', () => {
  const a = buildRagdoll(createWorld(), { scale: 1 });
  const b = buildRagdoll(createWorld(), { scale: 2 });
  assert.ok(Math.abs((headHeight(b)) / headHeight(a) - 2) < 1e-6);
});

test('ragdoll scene is registered with ground and drops from height', () => {
  const w = createSceneWorld('ragdoll', { height: 3 });
  assert.equal(w.bodies.length, 11); // ground + 10 parts
  assert.equal(w.joints.joints.length, 9);
  const top = () => Math.max(...w.bodies.map((b) => b.xf.p.y));
  const before = top();
  for (let i = 0; i < 30; i++) stepWorld(w, 1 / 60);
  assert.ok(top() < before);
  for (const b of w.bodies) assert.ok(Number.isFinite(b.xf.p.y));
});
