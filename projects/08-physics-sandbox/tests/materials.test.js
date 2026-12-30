import test from 'node:test';
import assert from 'node:assert/strict';
import { MATERIALS, MATERIAL_NAMES, getMaterial, applyMaterial, detectMaterial, nearestMaterial, materialCommand } from '../src/materials.js';
import { createBody } from '../src/body.js';
import { box } from '../src/shapes.js';

const mk = () => createBody({ shapes: [box(0.5, 0.5)] });

test('five presets exist and lookup is case-insensitive', () => {
  assert.deepEqual(MATERIAL_NAMES, ['rubber', 'wood', 'ice', 'steel', 'wool']);
  assert.equal(getMaterial('STEEL'), MATERIALS.steel);
  assert.throws(() => getMaterial('gold'), RangeError);
});

test('applyMaterial sets properties and mass scales with density', () => {
  const a = applyMaterial(mk(), 'steel'), b = applyMaterial(mk(), 'wool');
  assert.equal(a.friction, 0.45);
  assert.ok(a.mass > b.mass * 40);
  assert.equal(detectMaterial(a), 'steel');
});

test('detectMaterial returns null after a manual tweak', () => {
  const a = applyMaterial(mk(), 'ice');
  a.friction = 0.5;
  assert.equal(detectMaterial(a), null);
});

test('nearestMaterial', () => {
  assert.equal(nearestMaterial(0.02, 0.0), 'ice');
  assert.equal(nearestMaterial(1.3, 0.9), 'rubber');
});

test('materialCommand do/undo round trip', () => {
  const b = mk(); const m0 = b.mass;
  const c = materialCommand(b, 'rubber');
  c.do(); assert.equal(b.restitution, 0.85); assert.notEqual(b.mass, m0);
  c.undo(); assert.equal(b.mass, m0); assert.equal(b.material, undefined);
});
