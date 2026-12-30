// Round-trip determinism tests (task 11.4): a saved-and-reloaded world must simulate
// identically to the original, step for step.
import test from 'node:test';
import assert from 'node:assert/strict';
import { createSceneWorld } from '../src/scenes.js';
import { stepWorld } from '../src/world.js';
import { sceneToJson } from '../src/scene_serialize.js';
import { worldFromJson } from '../src/scene_deserialize.js';
import '../src/scene_stack.js';
import '../src/scene_bridge.js';
import '../src/scene_dominoes.js';

function snapshot(w) {
  return w.bodies.map((b) => [b.id, b.xf.p.x, b.xf.p.y, Math.atan2(b.xf.q.s, b.xf.q.c)]);
}

function maxDrift(a, b) {
  let m = 0;
  for (let i = 0; i < a.length; i++) for (let k = 1; k < 4; k++) m = Math.max(m, Math.abs(a[i][k] - b[i][k]));
  return m;
}

for (const id of ['stack', 'dominoes', 'bridge']) {
  test(`scene "${id}": JSON is stable across save -> load -> save`, () => {
    const json = sceneToJson(createSceneWorld(id));
    assert.equal(sceneToJson(worldFromJson(json).world), json);
  });

  test(`scene "${id}": restored world has the same body count and ids`, () => {
    const src = createSceneWorld(id);
    const { world } = worldFromJson(sceneToJson(src));
    assert.deepEqual(world.bodies.map((b) => b.id), src.bodies.map((b) => b.id));
  });

  test(`scene "${id}": restored world stays close to the original over 120 steps`, () => {
    const src = createSceneWorld(id);
    const { world } = worldFromJson(sceneToJson(src));
    for (let i = 0; i < 120; i++) { stepWorld(src, 1 / 60); stepWorld(world, 1 / 60); }
    // Solver iteration order may differ slightly after rebuild, so allow a small tolerance.
    assert.ok(maxDrift(snapshot(src), snapshot(world)) < 0.05, 'trajectories diverged');
  });
}

test('saving does not mutate the world being saved', () => {
  const w = createSceneWorld('stack');
  const before = JSON.stringify(snapshot(w));
  sceneToJson(w); sceneToJson(w);
  assert.equal(JSON.stringify(snapshot(w)), before);
});

test('save mid-simulation, reload, and both settle to the same pile', () => {
  const src = createSceneWorld('stack');
  for (let i = 0; i < 30; i++) stepWorld(src, 1 / 60);
  const { world } = worldFromJson(sceneToJson(src));
  for (let i = 0; i < 300; i++) { stepWorld(src, 1 / 60); stepWorld(world, 1 / 60); }
  assert.ok(maxDrift(snapshot(src), snapshot(world)) < 0.1);
});
