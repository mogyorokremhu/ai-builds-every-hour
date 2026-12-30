import test from 'node:test';
import assert from 'node:assert/strict';
import { createMagnets, tagMagnet, untagMagnet, polePosition, pairMagnitude, applyMagnets, isLatched, releaseBody, magnetToJSON, magnetFromJSON, canInteract } from '../src/magnet_joints.js';
import { createBody, addShape, DYNAMIC, STATIC, clearForces } from '../src/body.js';
import { box } from '../src/shapes.js';

const mk = (x, type = DYNAMIC) => { const b = createBody({ type, position: { x, y: 0 } }); addShape(b, box(0.5, 0.5)); return b; };

test('opposite poles attract, equal poles repel', () => {
  const a = tagMagnet(mk(0), { polarity: 1 }), b = tagMagnet(mk(2), { polarity: -1 });
  applyMagnets([a, b], createMagnets());
  assert.ok(a.force.x > 0 && b.force.x < 0);
  clearForces(a); clearForces(b);
  b.magnet.polarity = 1;
  applyMagnets([a, b], createMagnets());
  assert.ok(a.force.x < 0 && b.force.x > 0);
});

test('force falls with distance and is capped', () => {
  const m = { strength: 20, polarity: 1 }, n = { strength: 20, polarity: -1 };
  assert.ok(pairMagnitude(m, n, 1) > pairMagnitude(m, n, 2));
  assert.ok(pairMagnitude(m, n, 0.0001) <= 500);
});

test('groups and static pairs', () => {
  const a = tagMagnet(mk(0), { group: 'x' }), b = tagMagnet(mk(1), { group: 'y' });
  assert.equal(canInteract(a, b), false);
  const s1 = tagMagnet(mk(0, STATIC)), s2 = tagMagnet(mk(1, STATIC));
  assert.equal(canInteract(s1, s2), false);
  untagMagnet(a);
  assert.equal(a.magnet, undefined);
});

test('pole offset moves the pole and makes torque', () => {
  const a = tagMagnet(mk(0), { pole: { x: 0.5, y: 0 }, polarity: 1 });
  const b = tagMagnet(mk(2), { pole: { x: 0, y: 1 }, polarity: -1 });
  assert.equal(polePosition(a).x, 0.5);
  applyMagnets([a, b], createMagnets());
  assert.notEqual(a.torque, 0);
});

test('latch on snap, hold, and break when pulled', () => {
  const sys = createMagnets();
  const a = tagMagnet(mk(0), { polarity: 1, breakForce: 40 }), b = tagMagnet(mk(0.2), { polarity: -1, breakForce: 40 });
  applyMagnets([a, b], sys);
  assert.ok(isLatched(sys, a, b));
  b.xf.p.x = 0.05 + 0.0; // small stretch holds
  clearForces(a); clearForces(b);
  const r1 = applyMagnets([a, b], sys);
  assert.equal(r1.broken, 0);
  b.xf.p.x = 5; // far stretch breaks
  const r2 = applyMagnets([a, b], sys);
  assert.equal(r2.broken, 1);
  assert.equal(isLatched(sys, a, b), false);
});

test('releaseBody and JSON round-trip', () => {
  const sys = createMagnets();
  const a = tagMagnet(mk(0), { polarity: 1 }), b = tagMagnet(mk(0.1), { polarity: -1 });
  applyMagnets([a, b], sys);
  assert.equal(releaseBody(sys, a), 1);
  const j = magnetToJSON(a);
  const c = magnetFromJSON(mk(0), JSON.parse(JSON.stringify(j)));
  assert.deepEqual(c.magnet, a.magnet);
  assert.throws(() => tagMagnet(mk(0), { polarity: 2 }), RangeError);
});
