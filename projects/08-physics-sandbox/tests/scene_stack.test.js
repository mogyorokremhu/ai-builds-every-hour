import test from 'node:test';
import assert from 'node:assert/strict';
import { createSceneWorld } from '../src/scenes.js';
import { buildStack, buildPyramid } from '../src/scene_stack.js';
import { createWorld } from '../src/world.js';

test('stack scene has ground plus 8 boxes', () => {
  assert.equal(createSceneWorld('stack').bodies.length, 9);
});

test('pyramid has rows*(rows+1)/2 boxes', () => {
  const w = createWorld();
  assert.equal(buildPyramid(w, 5).length, 15);
  assert.equal(createSceneWorld('pyramid').bodies.length, 37);
});

test('stack boxes sit one above another without overlap', () => {
  const w = createWorld();
  const bs = buildStack(w, 5, 0.5);
  for (let i = 1; i < bs.length; i++) {
    const gap = bs[i].xf.p.y - bs[i - 1].xf.p.y;
    assert.ok(gap >= 1 && gap < 1.01);
  }
  assert.equal(bs[0].xf.p.y, 0.5);
});
