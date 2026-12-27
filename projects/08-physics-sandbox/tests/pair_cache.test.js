import test from 'node:test';
import assert from 'node:assert/strict';
import { createPairCache, updatePairs, pairAge, removeBodyPairs, pairCount, dispatchPairEvents } from '../src/pair_cache.js';

test('first frame: everything begins', () => {
  const c = createPairCache();
  const e = updatePairs(c, [[2, 1], [3, 4]]);
  assert.deepEqual(e.begin, [[1, 2], [3, 4]]);
  assert.deepEqual(e.persist, []);
  assert.deepEqual(e.end, []);
});
test('persist then end', () => {
  const c = createPairCache();
  updatePairs(c, [[1, 2], [3, 4]]);
  const e = updatePairs(c, [[1, 2]]);
  assert.deepEqual(e.persist, [[1, 2]]);
  assert.deepEqual(e.end, [[3, 4]]);
  assert.equal(pairCount(c), 1);
});
test('age grows each frame and resets after end', () => {
  const c = createPairCache();
  for (let i = 0; i < 3; i++) updatePairs(c, [[1, 2]]);
  assert.equal(pairAge(c, 2, 1), 3);
  updatePairs(c, []);
  assert.equal(pairAge(c, 1, 2), 0);
  updatePairs(c, [[1, 2]]);
  assert.equal(pairAge(c, 1, 2), 1);
});
test('duplicates in one frame are ignored', () => {
  const c = createPairCache();
  const e = updatePairs(c, [[1, 2], [2, 1]]);
  assert.equal(e.begin.length, 1);
});
test('removeBodyPairs ends all pairs of a body', () => {
  const c = createPairCache();
  updatePairs(c, [[1, 2], [1, 3], [2, 3]]);
  assert.deepEqual(removeBodyPairs(c, 1), [[1, 2], [1, 3]]);
  assert.equal(pairCount(c), 1);
});
test('dispatch calls handlers with ages', () => {
  const c = createPairCache();
  const log = [];
  const h = { begin: (a, b, n) => log.push(['b', a, b, n]), persist: (a, b, n) => log.push(['p', a, b, n]), end: (a, b) => log.push(['e', a, b]) };
  dispatchPairEvents(c, updatePairs(c, [[1, 2]]), h);
  dispatchPairEvents(c, updatePairs(c, [[1, 2]]), h);
  dispatchPairEvents(c, updatePairs(c, []), h);
  assert.deepEqual(log, [['b', 1, 2, 1], ['p', 1, 2, 2], ['e', 1, 2]]);
});
