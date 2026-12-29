import test from 'node:test';
import assert from 'node:assert/strict';
import { KeyMap } from '../src/keys.js';

test('dispatch calls handler and tool args', () => {
  const calls = [];
  const km = new KeyMap({ toggle: () => calls.push('toggle'), tool: (t) => calls.push('tool ' + t) });
  assert.ok(km.dispatch(' '));
  assert.ok(km.dispatch('2'));
  assert.deepEqual(calls, ['toggle', 'tool spawn']);
  assert.equal(km.dispatch('z'), false);
});

test('help toggles and keys are case-insensitive', () => {
  const km = new KeyMap();
  km.dispatch('H');
  assert.equal(km.helpVisible, true);
  km.dispatch('?');
  assert.equal(km.helpVisible, false);
});

test('rebind replaces and help lines skip aliases', () => {
  let n = 0;
  const km = new KeyMap({ reset: () => n++ });
  km.bind('r', 'reset', 'Restart');
  km.dispatch('r');
  assert.equal(n, 1);
  const lines = km.helpLines();
  assert.ok(lines.some((l) => l.includes('Space') && l.includes('Pause')));
  assert.ok(lines.some((l) => l.includes('Restart')));
  assert.equal(lines.filter((l) => l.includes('Show / hide')).length, 1);
});
