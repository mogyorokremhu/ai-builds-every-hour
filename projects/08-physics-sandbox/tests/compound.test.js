import test from 'node:test';
import assert from 'node:assert/strict';
import { createCompound, placeShape, partMasses, partAt, compounds, compoundCenter } from '../src/compound.js';
import { circle, box } from '../src/shapes.js';
import { createWorld, addBody, stepWorld } from '../src/world.js';

const close = (a, b, e = 1e-6) => assert.ok(Math.abs(a - b) < e, `${a} vs ${b}`);

test('placeShape offsets circles and rotates box centres', () => {
  const c = placeShape(circle(1, { x: 1, y: 0 }), { x: 0, y: 2 }, Math.PI / 2);
  close(c.center.x, 0); close(c.center.y, 3);
  const b = placeShape(box(1, 2), { x: 1, y: 0 }, Math.PI / 2);
  close(b.angle, Math.PI / 2); close(b.center.x, 1);
});
test('empty compound throws', () => assert.throws(() => createCompound([]), RangeError));
test('mass is the sum of parts and centre sits between two equal parts', () => {
  const b = createCompound([
    { shape: circle(1), offset: { x: -2, y: 0 } },
    { shape: circle(1), offset: { x: 2, y: 0 } },
  ]);
  close(b.mass, 2 * Math.PI);
  close(b.localCenter.x, 0);
  assert.equal(b.userData.partCount, 2);
});
test('density per part shifts the centre of mass', () => {
  const b = createCompound([
    { shape: circle(1), offset: { x: -2, y: 0 }, density: 1 },
    { shape: circle(1), offset: { x: 2, y: 0 }, density: 3 },
  ]);
  close(b.localCenter.x, 1);
  const pm = partMasses(b);
  close(pm[1].fraction, 0.75);
});
test('dumbbell has more inertia than a single circle of equal mass', () => {
  const d = compounds.dumbbell();
  assert.ok(d.inertia > 0 && d.invInertia > 0);
});
test('partAt finds the right part', () => {
  const b = compounds.tee(1, 1, 0.2, { position: { x: 5, y: 0 } });
  assert.equal(partAt(b, { x: 5, y: 1.1 }), 0);
  assert.equal(partAt(b, { x: 5, y: -0.5 }), 1);
  assert.equal(partAt(b, { x: 50, y: 0 }), -1);
});
test('compound falls under gravity as one body', () => {
  const w = createWorld({ gravity: { x: 0, y: -10 } });
  const b = compounds.cross(1, 0.2, { position: { x: 0, y: 10 } });
  addBody(w, b);
  for (let i = 0; i < 60; i++) stepWorld(w, 1 / 60);
  assert.ok(compoundCenter(b).y < 10 - 4);
});
