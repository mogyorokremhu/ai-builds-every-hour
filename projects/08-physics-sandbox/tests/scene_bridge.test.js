import test from 'node:test';
import assert from 'node:assert/strict';
import { createSceneWorld } from '../src/scenes.js';
import { createWorld } from '../src/world.js';
import { buildBridge, buildChain, plankCentres } from '../src/scene_bridge.js';

test('plankCentres are evenly spaced', () => {
  const c = plankCentres(4, 0.8, -1.6);
  assert.ok(Math.abs(c[0] - -1.2) < 1e-9);
  assert.ok(Math.abs(c[3] - c[0] - 2.4) < 1e-9);
});

test('bridge has n planks and n+1 pins', () => {
  const w = createWorld();
  const b = buildBridge(w, 6);
  assert.equal(b.planks.length, 6);
  assert.equal(b.joints.length, 7);
  assert.equal(w.joints.joints.length, 7);
});

test('chain links hang below the anchor', () => {
  const w = createWorld();
  const c = buildChain(w, 5, { y: 9 });
  assert.equal(c.joints.length, 5);
  assert.ok(c.links.every((l) => l.xf.p.y < 9));
  assert.ok(c.links[4].xf.p.y < c.links[0].xf.p.y);
});

test('bridge scene is registered with ground, bridge, chain and ball', () => {
  const w = createSceneWorld('bridge');
  assert.equal(w.joints.joints.length, 11 + 8);
  assert.ok(w.bodies.length >= 1 + 2 + 10 + 1 + 8 + 1);
});
