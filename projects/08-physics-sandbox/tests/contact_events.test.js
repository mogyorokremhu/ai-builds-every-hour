import test from 'node:test';
import assert from 'node:assert/strict';
import { createContactEvents, onContact, onBodyContact, stepContactEvents, flushContactEvents, removeBodyEvents, isTouching, touchingBodies } from '../src/contact_events.js';

const c = (a, b, imp = 1) => ({ a, b, normal: { x: 0, y: 1 }, points: [{ x: 0, y: 0 }, { x: 2, y: 0 }], impulse: imp });

test('begin, persist, end sequence', () => {
  const hub = createContactEvents();
  assert.deepEqual(stepContactEvents(hub, [c(1, 2)]).map((e) => e.type), ['begin']);
  const p = stepContactEvents(hub, [c(2, 1)]);
  assert.equal(p[0].type, 'persist');
  assert.equal(p[0].age, 2);
  assert.deepEqual(stepContactEvents(hub, []).map((e) => e.type), ['end']);
  assert.deepEqual(hub.stats, { begin: 1, persist: 1, end: 1 });
});

test('contact point is the average and end keeps last data', () => {
  const hub = createContactEvents();
  const [b] = stepContactEvents(hub, [c(1, 2, 7)]);
  assert.deepEqual(b.point, { x: 1, y: 0 });
  assert.equal(b.impulse, 7);
  const [e] = stepContactEvents(hub, []);
  assert.deepEqual(e.normal, { x: 0, y: 1 });
});

test('contacts without points are not touching', () => {
  const hub = createContactEvents();
  assert.equal(stepContactEvents(hub, [{ a: 1, b: 2, normal: { x: 0, y: 1 }, points: [] }]).length, 0);
  assert.ok(!isTouching(hub, 1, 2));
});

test('handlers fire on flush, global and per body', () => {
  const hub = createContactEvents();
  const log = [];
  onContact(hub, { begin: (e) => log.push('g' + e.a + e.b) });
  const off = onBodyContact(hub, 3, { begin: (e) => log.push('b3') });
  onBodyContact(hub, 9, { begin: () => log.push('b9') });
  stepContactEvents(hub, [c(1, 2), c(3, 4)]);
  assert.equal(log.length, 0); // deferred until flush
  assert.equal(flushContactEvents(hub), 2);
  assert.deepEqual(log.sort(), ['b3', 'g12', 'g34']);
  off();
  log.length = 0;
  stepContactEvents(hub, [c(1, 2), c(3, 4), c(3, 5)]);
  flushContactEvents(hub);
  assert.deepEqual(log, ['g35']);
});

test('removing a body ends its contacts', () => {
  const hub = createContactEvents();
  stepContactEvents(hub, [c(1, 2), c(2, 3), c(4, 5)]);
  assert.deepEqual(touchingBodies(hub, 2), [1, 3]);
  const ended = removeBodyEvents(hub, 2);
  assert.equal(ended.length, 2);
  assert.ok(isTouching(hub, 4, 5));
  assert.ok(!isTouching(hub, 1, 2));
});
