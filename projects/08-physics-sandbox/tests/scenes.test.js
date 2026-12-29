import test from 'node:test';
import assert from 'node:assert/strict';
import { registerScene, loadScene, listScenes, hasScene, unregisterScene, createSceneWorld, addGround } from '../src/scenes.js';
import { createWorld } from '../src/world.js';

test('built-in scenes are listed', () => {
  const ids = listScenes().map((s) => s.id);
  assert.ok(ids.includes('empty') && ids.includes('ground'));
});

test('loadScene clears old bodies and applies scene gravity', () => {
  const w = createWorld();
  addGround(w, 0); addGround(w, 5);
  registerScene('t-moon', (world) => addGround(world, 1), { gravity: { x: 0, y: -1.6 } });
  const r = loadScene(w, 't-moon');
  assert.equal(r.bodies, 1);
  assert.equal(w.gravity.y, -1.6);
  unregisterScene('t-moon');
  assert.ok(!hasScene('t-moon'));
});

test('duplicate ids and unknown scenes throw', () => {
  assert.throws(() => registerScene('empty', () => {}));
  assert.throws(() => loadScene(createWorld(), 'nope'), /unknown scene/);
});

test('createSceneWorld builds ground scene', () => {
  const w = createSceneWorld('ground');
  assert.equal(w.bodies.length, 1);
  assert.equal(w.gravity.y, -9.81);
});
