import test from 'node:test';
import assert from 'node:assert/strict';
import { wakeBody, wakeIsland, wakeOnContact, wakeOnImpulse, propagateWake, userWake, isSleeping } from '../src/wake.js';
import { sleepIsland } from '../src/sleep.js';
import { createBody, STATIC, KINEMATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const dyn = (o = {}) => createBody({ shapes: [box(0.5)], ...o });
const asleep = (o) => { const b = dyn(o); sleepIsland({ bodies: [b] }); return b; };

test('wakeBody resets timer and reports transition', () => {
  const b = asleep(); b.sleepTime = 3;
  assert.ok(isSleeping(b));
  assert.equal(wakeBody(b), true);
  assert.equal(b.sleepTime, 0);
  assert.equal(wakeBody(b), false);
});

test('static bodies never sleep or wake', () => {
  const s = createBody({ type: STATIC, shapes: [box(1)] });
  assert.equal(wakeBody(s), false);
  assert.ok(!isSleeping(s));
});

test('moving body touching a sleeper wakes it', () => {
  const sl = asleep(), mover = dyn({ linearVelocity: { x: 2, y: 0 } });
  const woken = wakeOnContact([{ bodyA: sl, bodyB: mover }]);
  assert.ok(woken.has(sl)); assert.ok(sl.awake);
});

test('sleeper vs static or vs another sleeper stays asleep', () => {
  const a = asleep(), b = asleep(), st = createBody({ type: STATIC, shapes: [box(1)] });
  assert.equal(wakeOnContact([{ bodyA: a, bodyB: st }, { bodyA: a, bodyB: b }]).size, 0);
  assert.ok(isSleeping(a) && isSleeping(b));
});

test('slow gentle touch below contactSpeed does not wake', () => {
  const sl = asleep(), slow = dyn({ linearVelocity: { x: 0.001, y: 0 } });
  assert.equal(wakeOnContact([{ bodyA: slow, bodyB: sl }]).size, 0);
});

test('kinematic body always wakes what it touches', () => {
  const sl = asleep(), k = createBody({ type: KINEMATIC, shapes: [box(1)] });
  assert.equal(wakeOnContact([{ bodyA: k, bodyB: sl }]).size, 1);
});

test('impulse threshold', () => {
  const b = asleep();
  assert.equal(wakeOnImpulse(b, { x: 0.001, y: 0 }), false);
  assert.ok(isSleeping(b));
  assert.equal(wakeOnImpulse(b, { x: 0, y: 1 }), true);
  assert.ok(b.awake);
});

test('propagateWake wakes whole island when one member is awake', () => {
  const a = dyn(), b = asleep(), c = asleep();
  assert.equal(propagateWake([{ bodies: [a, b, c] }]), 2);
  assert.ok(b.awake && c.awake);
});

test('fully sleeping island is left alone; wakeIsland counts sleepers', () => {
  const isl = { bodies: [asleep(), asleep()] };
  assert.equal(propagateWake([isl]), 0);
  assert.equal(wakeIsland(isl), 2);
});

test('userWake can zero velocity', () => {
  const b = asleep(); b.v.x = 3;
  assert.ok(userWake(b, { resetVelocity: true }));
  assert.equal(b.v.x, 0);
});
