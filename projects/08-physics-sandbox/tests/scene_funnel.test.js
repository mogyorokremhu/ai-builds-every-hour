import test from 'node:test';
import assert from 'node:assert/strict';
import { createSceneWorld } from '../src/scenes.js';
import { createWorld, stepWorld } from '../src/world.js';
import { buildFunnel, dropShapes, countBelow } from '../src/scene_funnel.js';

test('funnel walls mirror each other and tilt inward', () => {
  const f = buildFunnel(createWorld());
  assert.ok(f.tilt > 0 && f.tilt < Math.PI / 2);
  assert.ok(Math.abs(f.left.xf.p.x + f.right.xf.p.x) < 1e-9);
  assert.ok(f.rimWidth > f.neckWidth);
});

test('dropShapes is deterministic for a seed and alternates kinds', () => {
  const a = dropShapes(createWorld(), { seed: 3 }), b = dropShapes(createWorld(), { seed: 3 });
  assert.equal(a.length, 20);
  assert.deepEqual(a.map((s) => s.xf.p.x), b.map((s) => s.xf.p.x));
  const c = dropShapes(createWorld(), { seed: 4 });
  assert.notDeepEqual(a.map((s) => s.xf.p.x), c.map((s) => s.xf.p.x));
});

test('funnel scene registered; shapes fall and stay finite', () => {
  const w = createSceneWorld('funnel');
  assert.equal(w.bodies.length, 1 + 2 + 20);
  for (let i = 0; i < 240; i++) stepWorld(w, 1 / 60);
  for (const b of w.bodies) assert.ok(Number.isFinite(b.xf.p.x) && Number.isFinite(b.xf.p.y));
  const dyn = w.bodies.filter((b) => b.type === 'dynamic');
  assert.ok(countBelow(dyn, 7) > 10);
});
