import test from 'node:test';
import assert from 'node:assert/strict';
import { createEventLog, logEvent, logMany, setTypeVisible, setQuery, setPaused, formatEntry, visibleEntries, typeCounts, exportText, clearLog } from '../src/event_log.js';

test('ring buffer drops oldest and counts drops', () => {
  const l = createEventLog(3);
  for (let i = 0; i < 5; i++) logEvent(l, { type: 'begin', a: i, b: 9 }, i);
  assert.equal(l.entries.length, 3);
  assert.equal(l.dropped, 2);
  assert.equal(l.entries[0].a, 2);
});

test('pause stops recording, resume continues', () => {
  const l = createEventLog();
  setPaused(l, true);
  assert.equal(logEvent(l, { type: 'end', a: 1, b: 2 }), null);
  setPaused(l, false);
  assert.ok(logEvent(l, { type: 'end', a: 1, b: 2 }));
  assert.equal(l.entries.length, 1);
});

test('type filter and search narrow the visible list', () => {
  const l = createEventLog();
  logMany(l, [{ type: 'begin', a: 1, b: 2, impulse: 4 }, { type: 'end', a: 1, b: 2 }, { type: 'break', a: 7, text: 'hinge' }], 1.5);
  setTypeVisible(l, 'end', false);
  assert.deepEqual(visibleEntries(l).map((e) => e.type), ['begin', 'break']);
  setQuery(l, 'HINGE');
  assert.equal(visibleEntries(l).length, 1);
  setTypeVisible(l, 'end', true);
  setQuery(l, '');
  assert.equal(visibleEntries(l, 2).length, 2);
});

test('format, counts, export and clear', () => {
  const l = createEventLog();
  logEvent(l, { type: 'begin', a: 3, b: 4, impulse: 12.34 }, 0.5);
  logEvent(l, { type: 'begin', a: 3, b: 5 }, 0.6);
  assert.equal(formatEntry(l.entries[0]), '[0.50s] begin #3↔#4 j=12.3');
  assert.deepEqual(typeCounts(l), { begin: 2 });
  assert.equal(exportText(l).split('\n').length, 2);
  clearLog(l);
  assert.equal(l.entries.length, 0);
  assert.equal(logEvent(l, { type: 'x' }).id, 3);
});
