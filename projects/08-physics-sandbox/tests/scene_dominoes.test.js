import test from 'node:test';
import assert from 'node:assert/strict';
import { createSceneWorld } from '../src/scenes.js';
import { buildDominoes, runLength } from '../src/scene_dominoes.js';
import { createWorld } from '../src/world.js';

test('dominoes scene has ground plus 20 dominoes', () => {
  assert.equal(createSceneWorld('dominoes').bodies.length, 21);
});

test('dominoes are evenly spaced left to right and only the first is pushed', () => {
  const w = createWorld();
  const ds = buildDominoes(w, 6, { spacing: 0.5, x0: 0 });
  for (let i = 1; i < ds.length; i++) assert.ok(Math.abs(ds[i].xf.p.x - ds[i - 1].xf.p.x - 0.5) < 1e-9);
  assert.ok(ds[0].v.x > 0);
  assert.equal(ds[1].v.x, 0);
});

test('runLength', () => {
  assert.equal(runLength(1), 0);
  assert.ok(Math.abs(runLength(11, 0.5) - 5) < 1e-9);
});
