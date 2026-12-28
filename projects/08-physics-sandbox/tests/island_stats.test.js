import test from 'node:test';
import assert from 'node:assert/strict';
import { describeIsland, sizeHistogram, islandStats, formatIslandStats } from '../src/island_stats.js';
import { sleepIsland } from '../src/sleep.js';
import { createBody, STATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const dyn = () => createBody({ shapes: [box(0.5)] });
const isl = (n, contacts = 0) => ({ bodies: Array.from({ length: n }, dyn), contacts: new Array(contacts).fill({}) });

test('describeIsland counts bodies, contacts and sleep state', () => {
  const i = isl(3, 2);
  assert.deepEqual(describeIsland(i), { bodies: 3, contacts: 2, asleep: 0, sleeping: false, minTimer: 0 });
  sleepIsland(i);
  assert.ok(describeIsland(i).sleeping);
});

test('minTimer is the smallest body timer', () => {
  const i = isl(2); i.bodies[0].sleepTime = 0.7; i.bodies[1].sleepTime = 0.3;
  assert.equal(describeIsland(i).minTimer, 0.3);
});

test('sizeHistogram is sorted by size', () => {
  const h = sizeHistogram([isl(3), isl(1), isl(1), isl(2)]);
  assert.deepEqual([...h.entries()], [[1, 2], [2, 1], [3, 1]]);
});

test('islandStats aggregates', () => {
  const a = isl(2), b = isl(1), c = isl(1);
  sleepIsland(b);
  const ground = createBody({ type: STATIC, shapes: [box(1)] });
  const s = islandStats([a, b, c], [ground]);
  assert.equal(s.islands, 3); assert.equal(s.sleepingIslands, 1); assert.equal(s.awakeIslands, 2);
  assert.equal(s.dynamicBodies, 4); assert.equal(s.sleepingBodies, 1);
  assert.equal(s.staticBodies, 1); assert.equal(s.largest, 2); assert.equal(s.singletons, 2);
  assert.equal(s.average, 4 / 3); assert.equal(s.sleepingShare, 0.25);
});

test('empty world gives zeros and formats', () => {
  const s = islandStats([]);
  assert.equal(s.average, 0); assert.equal(s.sleepingShare, 0);
  assert.equal(formatIslandStats(s).length, 4);
  assert.match(formatIslandStats(s)[3], /sizes: -/);
});
