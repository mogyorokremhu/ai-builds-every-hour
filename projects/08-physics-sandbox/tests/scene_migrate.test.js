import test from 'node:test';
import assert from 'node:assert/strict';
import { createSceneWorld } from '../src/scenes.js';
import '../src/scene_stack.js';
import { sceneToJson } from '../src/scene_serialize.js';
import { SCENE_VERSION } from '../src/scene_schema.js';
import { sceneVersionOf, needsMigration, migrateScene, loadAnyVersion, migrations } from '../src/scene_migrate.js';

const legacy = () => ({
  gravity: [0, -9.8],
  bodies: [
    { id: 0, type: 'stat', pos: [0, 0], shapes: [{ type: 'box', hx: 5, hy: 0.5 }] },
    { id: 1, type: 'dyn', pos: [1, 3], rotation: 0.5, vel: [2, 0], shapes: [{ type: 'circle', r: 0.5, density: 1 }] },
  ],
});

test('sceneVersionOf treats a missing version as 0 and rejects junk', () => {
  assert.equal(sceneVersionOf(legacy()), 0);
  assert.equal(sceneVersionOf({ version: 1 }), 1);
  assert.throws(() => sceneVersionOf({ version: -1 }));
  assert.throws(() => sceneVersionOf({ version: 1.5 }));
  assert.throws(() => sceneVersionOf(null));
});

test('v0 scene migrates to the current version without mutating the input', () => {
  const src = legacy();
  const copy = JSON.stringify(src);
  const r = migrateScene(src);
  assert.equal(JSON.stringify(src), copy);
  assert.deepEqual([r.from, r.to, r.steps], [0, SCENE_VERSION, ['0->1']]);
  assert.deepEqual(r.scene.gravity, { x: 0, y: -9.8 });
  assert.equal(r.scene.bodies[1].type, 'dynamic');
  assert.deepEqual(r.scene.bodies[1].position, { x: 1, y: 3 });
  assert.equal(r.scene.bodies[1].angle, 0.5);
  assert.deepEqual(r.scene.bodies[1].linearVelocity, { x: 2, y: 0 });
});

test('current scenes need no migration and pass through unchanged', () => {
  const json = sceneToJson(createSceneWorld('stack'));
  const scene = typeof json === 'string' ? JSON.parse(json) : json;
  assert.equal(needsMigration(scene), false);
  const r = migrateScene(scene);
  assert.equal(r.steps.length, 0);
  assert.equal(r.scene, scene);
});

test('newer versions and missing steps throw', () => {
  assert.throws(() => migrateScene({ version: SCENE_VERSION + 1 }), /newer/);
  assert.throws(() => migrateScene({ version: 0 }, SCENE_VERSION + 2), /no migration from version 1/);
});

test('loadAnyVersion builds a world from a legacy scene', () => {
  const { world, migrated } = loadAnyVersion(legacy());
  assert.equal(migrated, true);
  assert.equal(world.byId.size, 2);
  assert.equal(world.byId.get(1).type, 'dynamic');
  assert.ok(typeof migrations[0] === 'function');
});
