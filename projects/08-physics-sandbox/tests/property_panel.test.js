import test from 'node:test';
import assert from 'node:assert/strict';
import { panelFields, setProp, applyEdit, revertEdit, readProps } from '../src/property_panel.js';
import { createWorld, addBody } from '../src/world.js';
import { createBody, STATIC, DYNAMIC } from '../src/body.js';
import { box, circle } from '../src/shapes.js';

function scene() {
  const w = createWorld();
  const a = addBody(w, createBody({ shapes: [box(1, 1)], density: 1 }));
  const b = addBody(w, createBody({ shapes: [circle(1)], density: 2 }));
  return { w, a, b };
}

test('readProps falls back to defaults', () => {
  const { a } = scene();
  assert.deepEqual(readProps(a), { type: DYNAMIC, mass: a.mass, friction: 0.5, restitution: 0 });
});

test('mass edit rescales density and mass exactly', () => {
  const { a } = scene();
  const old = setProp(a, 'mass', 10);
  assert.ok(Math.abs(a.mass - 10) < 1e-9);
  assert.ok(Math.abs(old - 4) < 1e-9);
  assert.ok(Math.abs(a.shapes[0].density - 2.5) < 1e-9);
});

test('friction and restitution clamp to limits; bad input throws', () => {
  const { a } = scene();
  setProp(a, 'friction', 9); assert.equal(a.friction, 2);
  setProp(a, 'restitution', -1); assert.equal(a.restitution, 0);
  assert.throws(() => setProp(a, 'friction', NaN));
  assert.throws(() => setProp(a, 'colour', 1));
});

test('type change to static zeroes mass and blocks mass edits', () => {
  const { a } = scene();
  setProp(a, 'type', STATIC);
  assert.equal(a.mass, 0);
  assert.throws(() => setProp(a, 'mass', 5));
  assert.throws(() => setProp(a, 'type', 'ghost'));
});

test('panelFields reports mixed values and shared values', () => {
  const { w, a, b } = scene();
  let f = panelFields(w, [a.id, b.id]);
  assert.equal(f.type.mixed, false); assert.equal(f.type.value, DYNAMIC);
  assert.equal(f.mass.mixed, true); assert.equal(f.mass.value, null);
  assert.equal(f.friction.value, 0.5); assert.equal(f.count, 2);
  setProp(b, 'type', STATIC);
  f = panelFields(w, [a.id, b.id]);
  assert.equal(f.type.mixed, true); assert.equal(f.mass.editable, false);
  assert.equal(panelFields(w, []), null);
});

test('applyEdit and revertEdit round-trip across a selection', () => {
  const { w, a, b } = scene();
  const rec = applyEdit(w, [a.id, b.id], 'friction', 1.2);
  assert.equal(a.friction, 1.2); assert.equal(b.friction, 1.2);
  revertEdit(w, rec);
  assert.equal(a.friction, 0.5); assert.equal(b.friction, 0.5);
  const m = a.mass;
  const rec2 = applyEdit(w, [a.id], 'mass', 7);
  revertEdit(w, rec2);
  assert.ok(Math.abs(a.mass - m) < 1e-9);
});
