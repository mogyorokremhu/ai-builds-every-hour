import test from 'node:test';
import assert from 'node:assert/strict';
import { createLevelSelect, recordResult, totalStars, maxStars, isUnlocked, moveSelection, nextToImprove, menuRows, renderMenu, saveProgress, loadProgress } from '../src/level_select.js';

const mk = () => createLevelSelect([
  { id: 'a', name: 'A', mode: 'puzzle' }, { id: 'b', name: 'B', mode: 'launcher' },
  { id: 'c', name: 'C', mode: 'marble' }, { id: 'd', name: 'D', mode: 'puzzle' },
]);

test('only first level is open at start', () => {
  const ls = mk();
  assert.deepEqual([0, 1, 2, 3].map((i) => isUnlocked(ls, i)), [true, false, false, false]);
  assert.equal(maxStars(ls), 12);
});

test('stars unlock later levels and only improve', () => {
  const ls = mk();
  assert.equal(recordResult(ls, 'a', 2), true);
  assert.equal(isUnlocked(ls, 1), true);
  assert.equal(recordResult(ls, 'a', 1), false);
  assert.equal(ls.best.a, 2);
  recordResult(ls, 'b', 3);
  assert.equal(totalStars(ls), 5);
  assert.equal(isUnlocked(ls, 2), true);
  assert.equal(isUnlocked(ls, 3), false);
});

test('unknown level throws and stars are clamped', () => {
  const ls = mk();
  assert.throws(() => recordResult(ls, 'zzz', 1));
  recordResult(ls, 'a', 99);
  assert.equal(ls.best.a, 3);
});

test('selection skips locked levels and wraps', () => {
  const ls = mk();
  assert.equal(moveSelection(ls, 1), 0);
  recordResult(ls, 'a', 3);
  assert.equal(moveSelection(ls, 1), 1);
  assert.equal(moveSelection(ls, 1), 0);
  assert.equal(moveSelection(ls, -1), 1);
});

test('nextToImprove and menu rendering', () => {
  const ls = mk();
  recordResult(ls, 'a', 3);
  assert.equal(nextToImprove(ls), 1);
  const rows = menuRows(ls);
  assert.equal(rows[2].locked, true);
  assert.equal(rows[2].needs, 1);
  assert.match(renderMenu(ls), /> A \[puzzle\] ★★★/);
  assert.match(renderMenu(ls), /C \[marble\] locked \(1 more ★\)/);
});

test('save and load round trip, rejects garbage', () => {
  const ls = mk();
  recordResult(ls, 'a', 3); recordResult(ls, 'b', 2); ls.selected = 1;
  const text = saveProgress(ls);
  const ls2 = mk();
  assert.equal(loadProgress(ls2, text), true);
  assert.deepEqual(ls2.best, { a: 3, b: 2 });
  assert.equal(ls2.selected, 1);
  assert.equal(loadProgress(ls2, 'nope'), false);
  assert.equal(loadProgress(ls2, JSON.stringify({ v: 1, best: { a: 9, x: 1 }, selected: 3 })), true);
  assert.deepEqual(ls2.best, {});
  assert.equal(ls2.selected, 0);
});
