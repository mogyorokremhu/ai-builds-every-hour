import test from 'node:test';
import assert from 'node:assert/strict';
import { isInert, canSkipPair, filterSleepingPairs, proxiesToUpdate, skipRatio } from '../src/sleep_filter.js';
import { sleepIsland } from '../src/sleep.js';
import { createBody, STATIC } from '../src/body.js';
import { box } from '../src/shapes.js';

const dyn = () => createBody({ shapes: [box(0.5)] });
const stat = () => createBody({ type: STATIC, shapes: [box(1)] });
const asleep = () => { const b = dyn(); sleepIsland({ bodies: [b] }); return b; };

test('inert = static or asleep', () => {
  assert.ok(isInert(stat())); assert.ok(isInert(asleep())); assert.ok(!isInert(dyn()));
});

test('pair skipped only when both inert', () => {
  assert.ok(canSkipPair(asleep(), stat()));
  assert.ok(canSkipPair(asleep(), asleep()));
  assert.ok(!canSkipPair(asleep(), dyn()));
  assert.ok(!canSkipPair(dyn(), stat()));
});

test('filterSleepingPairs drops inert pairs and counts them', () => {
  const m = new Map(); const bs = [asleep(), stat(), dyn(), asleep()];
  bs.forEach((b, i) => { b.id = i; m.set(i, b); });
  const { pairs, skipped } = filterSleepingPairs([[0, 1], [0, 2], [1, 2], [0, 3], [9, 0]], m);
  assert.equal(skipped, 2);
  assert.deepEqual(pairs, [[0, 2], [1, 2], [9, 0]]);
});

test('accepts a lookup function', () => {
  const a = asleep(), b = stat();
  assert.equal(filterSleepingPairs([[1, 2]], (id) => (id === 1 ? a : b)).skipped, 1);
});

test('proxiesToUpdate and skipRatio', () => {
  const bs = [asleep(), stat(), dyn()];
  assert.equal(proxiesToUpdate(bs).length, 1);
  assert.equal(skipRatio(0, 0), 0); assert.equal(skipRatio(4, 1), 0.25);
});
