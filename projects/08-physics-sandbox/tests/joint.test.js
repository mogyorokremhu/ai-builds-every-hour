import test from 'node:test';
import assert from 'node:assert/strict';
import { createJoint, createJointList, localAnchor, worldAnchor, anchorArm, isActive } from '../src/joint.js';
import { createBody, STATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const dyn = (o = {}) => createBody({ shapes: [box(0.5)], ...o });

test('createJoint validates bodies', () => {
  const a = dyn();
  assert.throws(() => createJoint('x', a, null), TypeError);
  assert.throws(() => createJoint('x', a, a), /itself/);
  const j = createJoint('x', a, dyn());
  assert.equal(j.collideConnected, false);
  assert.equal(j.broken, false);
});

test('local/world anchors round trip with rotation', () => {
  const b = dyn({ position: { x: 3, y: 1 }, angle: Math.PI / 2 });
  const l = localAnchor(b, { x: 3, y: 2 });
  assert.ok(Math.abs(l.x - 1) < 1e-9 && Math.abs(l.y) < 1e-9);
  const w = worldAnchor(b, l);
  assert.ok(Math.abs(w.x - 3) < 1e-9 && Math.abs(w.y - 2) < 1e-9);
  const r = anchorArm(b, l);
  assert.ok(Math.abs(r.y - 1) < 1e-9);
});

test('joint list add/remove/of and duplicate guard', () => {
  const a = dyn(), b = dyn(), c = dyn();
  const L = createJointList();
  const j1 = L.add(createJoint('x', a, b)), j2 = L.add(createJoint('x', b, c));
  assert.throws(() => L.add(j1));
  assert.equal(L.of(b).length, 2);
  assert.equal(L.edges().length, 2);
  assert.ok(L.remove(j1));
  assert.equal(L.remove(j1), false);
  assert.deepEqual(L.of(a), []);
  assert.deepEqual(L.of(b), [j2]);
});

test('shouldCollide honours collideConnected', () => {
  const a = dyn(), b = dyn(), c = dyn();
  const L = createJointList();
  L.add(createJoint('x', a, b));
  L.add(createJoint('x', b, c, { collideConnected: true }));
  assert.equal(L.shouldCollide(a, b), false);
  assert.equal(L.shouldCollide(b, c), true);
  assert.equal(L.shouldCollide(a, c), true);
});

test('solver hooks run in order with iteration count', () => {
  const log = [];
  const a = dyn(), b = dyn();
  const j = createJoint('x', a, b, {}, {
    initVelocity: (dt) => log.push(['init', dt]),
    warmStart: () => log.push('warm'),
    solveVelocity: () => log.push('vel'),
  });
  const L = createJointList(); L.add(j);
  L.solveVelocity(0.1, 3);
  assert.deepEqual(log, [['init', 0.1], 'warm', 'vel', 'vel', 'vel']);
});

test('static-static joints are inactive and skipped', () => {
  const s1 = createBody({ type: STATIC }), s2 = createBody({ type: STATIC });
  const j = createJoint('x', s1, s2, {}, { initVelocity: () => assert.fail('ran') });
  assert.equal(isActive(j), false);
  const L = createJointList(); L.add(j);
  L.solveVelocity(0.1);
  assert.equal(L.edges().length, 0);
});

test('solvePosition stops early once all joints are within slop', () => {
  let calls = 0;
  const j = createJoint('x', dyn(), dyn(), {}, { solvePosition: () => ++calls >= 2 });
  const L = createJointList(); L.add(j);
  assert.equal(L.solvePosition(5), true);
  assert.equal(calls, 2);
});

test('breakForce breaks and sweepBroken removes', () => {
  const a = dyn(), b = dyn();
  const j = createJoint('x', a, b, { breakForce: 10 }, { solveVelocity: () => { j.lastImpulse = 2; } });
  const L = createJointList(); L.add(j);
  L.solveVelocity(0.1, 1); // 2/0.1 = 20 > 10
  assert.equal(j.broken, true);
  assert.deepEqual(L.sweepBroken(), [j]);
  assert.equal(L.joints.length, 0);
});
