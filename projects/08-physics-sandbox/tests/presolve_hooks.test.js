import test from 'node:test';
import assert from 'node:assert/strict';
import { createPresolve, addPresolveHook, setOneWay, clearOneWay, runPresolve } from '../src/presolve_hooks.js';

// platform id 1 (a), other body id 2 (b); normal points a -> b (up when 2 is above)
const hit = (vy, ny = 1) => ({ a: 1, b: 2, normal: { x: 0, y: ny }, vel: { a: { x: 0, y: 0 }, b: { x: 0, y: vy } } });

test('hooks can disable contacts and unsubscribe', () => {
  const hub = createPresolve();
  const off = addPresolveHook(hub, (c) => c.b !== 9);
  assert.equal(runPresolve(hub, [{ a: 1, b: 9, normal: { x: 0, y: 1 } }]).length, 0);
  off();
  assert.equal(runPresolve(hub, [{ a: 1, b: 9, normal: { x: 0, y: 1 } }]).length, 1);
  assert.equal(hub.stats.disabled, 1);
});

test('one-way platform blocks a falling body from above', () => {
  const hub = createPresolve();
  setOneWay(hub, 1);
  assert.equal(runPresolve(hub, [hit(-3)]).length, 1);
});

test('one-way platform lets a rising body pass and keeps ignoring until separation', () => {
  const hub = createPresolve();
  setOneWay(hub, 1);
  assert.equal(runPresolve(hub, [hit(+4, -1)]).length, 0);
  // now overlapping from "above" while still inside: stays ignored
  assert.equal(runPresolve(hub, [hit(-1, 1)]).length, 0);
  // separation clears the passing state
  runPresolve(hub, []);
  assert.equal(runPresolve(hub, [hit(-1, 1)]).length, 1);
});

test('platform as body b flips the normal and clearOneWay restores solidity', () => {
  const hub = createPresolve();
  setOneWay(hub, 2);
  const c = { a: 1, b: 2, normal: { x: 0, y: -1 }, vel: { a: { x: 0, y: -2 }, b: { x: 0, y: 0 } } };
  assert.equal(runPresolve(hub, [c]).length, 1); // body 1 above platform 2, falling
  const side = { a: 1, b: 2, normal: { x: 1, y: 0 }, vel: { a: { x: 3, y: 0 }, b: { x: 0, y: 0 } } };
  assert.equal(runPresolve(hub, [side]).length, 0); // side hit passes
  clearOneWay(hub, 2);
  assert.equal(runPresolve(hub, [side]).length, 1);
});
