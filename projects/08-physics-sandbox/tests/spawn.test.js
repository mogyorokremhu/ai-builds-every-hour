import test from 'node:test';
import assert from 'node:assert/strict';
import { SpawnTool, makeSpawnShape, SPAWN_KINDS } from '../src/spawn.js';
import { createWorld } from '../src/world.js';
import { Camera } from '../src/camera.js';

test('spawnAt adds a dynamic body at the point', () => {
  const w = createWorld();
  const t = new SpawnTool({ kind: 'box', size: 1 });
  const b = t.spawnAt(w, 2, 3);
  assert.equal(b.xf.p.x, 2); assert.equal(b.xf.p.y, 3);
  assert.ok(b.invMass > 0);
  assert.equal(w.bodies.length, 1);
});

test('nextKind cycles through all kinds', () => {
  const t = new SpawnTool();
  const seen = new Set([t.kind]);
  for (let i = 0; i < SPAWN_KINDS.length; i++) seen.add(t.nextKind());
  assert.equal(seen.size, SPAWN_KINDS.length);
  assert.equal(t.kind, 'circle');
});

test('maxBodies recycles the oldest body', () => {
  const w = createWorld();
  const t = new SpawnTool({ maxBodies: 3 });
  const first = t.spawnAt(w, 0, 0);
  for (let i = 1; i < 5; i++) t.spawnAt(w, i, 0);
  assert.equal(w.bodies.length, 3);
  assert.ok(!w.bodies.includes(first));
});

test('jitter and random angle use the injected rng', () => {
  const w = createWorld();
  const t = new SpawnTool({ kind: 'circle', size: 1, jitter: 0.5, randomAngle: true, rng: () => 1 });
  const b = t.spawnAt(w, 0, 0);
  assert.ok(Math.abs(b.mass - Math.PI * 1.5 * 1.5) < 1e-6);
});

test('spawnAtScreen maps through the camera; bad kinds throw', () => {
  const w = createWorld();
  const cam = new Camera({ width: 800, height: 600, zoom: 50 });
  const t = new SpawnTool();
  const s = cam.worldToScreen({ x: 1, y: 2 });
  const b = t.spawnAtScreen(w, cam, s.x, s.y);
  assert.ok(Math.abs(b.xf.p.x - 1) < 1e-9 && Math.abs(b.xf.p.y - 2) < 1e-9);
  assert.throws(() => makeSpawnShape('blob', 1), TypeError);
  assert.throws(() => t.setKind('blob'), TypeError);
});
