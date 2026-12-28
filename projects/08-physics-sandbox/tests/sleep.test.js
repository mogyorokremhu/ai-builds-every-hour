import test from 'node:test';
import assert from 'node:assert/strict';
import { sleepSettings, isCalm, updateSleepTimer, evaluateIslands, sleepIsland, islandSleepTime } from '../src/sleep.js';
import { createBody, STATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const dyn = (o = {}) => createBody({ shapes: [box(0.5)], ...o });
const S = sleepSettings();

test('settings validate', () => {
  assert.throws(() => sleepSettings({ timeToSleep: 0 }), RangeError);
  assert.throws(() => sleepSettings({ linearThreshold: -1 }), RangeError);
  assert.equal(sleepSettings({ timeToSleep: 2 }).timeToSleep, 2);
});

test('calm check uses both thresholds', () => {
  assert.ok(isCalm(dyn(), S));
  assert.ok(!isCalm(dyn({ linearVelocity: { x: 0.1, y: 0 } }), S));
  assert.ok(!isCalm(dyn({ angularVelocity: 0.2 }), S));
});

test('timer accumulates then resets when body moves', () => {
  const b = dyn();
  updateSleepTimer(b, 0.2, S); updateSleepTimer(b, 0.2, S);
  assert.ok(Math.abs(b.sleepTime - 0.4) < 1e-9);
  b.v.x = 1; updateSleepTimer(b, 0.2, S);
  assert.equal(b.sleepTime, 0);
});

test('static bodies and allowSleep=false never accumulate', () => {
  const g = createBody({ type: STATIC, shapes: [box(5, 0.5)] });
  assert.equal(updateSleepTimer(g, 1, S), 0);
  const b = dyn(); b.allowSleep = false;
  assert.equal(updateSleepTimer(b, 1, S), 0);
});

test('island sleeps only when its slowest-to-calm body is ready', () => {
  const a = dyn(), b = dyn();
  const isl = { bodies: [a, b], contacts: [] };
  b.v.x = 1;
  let r = evaluateIslands([isl], 0.3);
  assert.equal(r.ready.length, 0);
  b.v.x = 0;
  r = evaluateIslands([isl], 0.3);
  assert.equal(r.ready.length, 0); // a has 0.6 but b only 0.3
  assert.ok(Math.abs(r.minTimes[0] - 0.3) < 1e-9);
});

test('ready once min timer passes timeToSleep', () => {
  const a = dyn(), b = dyn();
  const isl = { bodies: [a, b], contacts: [] };
  let r;
  for (let i = 0; i < 6; i++) r = evaluateIslands([isl], 0.1);
  assert.equal(r.ready.length, 1);
  assert.ok(islandSleepTime(isl) >= 0.5);
});

test('sleepIsland zeroes motion and clears awake', () => {
  const a = dyn({ linearVelocity: { x: 0.01, y: 0 } });
  a.force.x = 3;
  assert.equal(sleepIsland({ bodies: [a], contacts: [] }), 1);
  assert.equal(a.awake, false); assert.equal(a.v.x, 0); assert.equal(a.force.x, 0);
});
