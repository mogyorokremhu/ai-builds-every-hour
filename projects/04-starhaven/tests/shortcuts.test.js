import test from 'node:test';
import assert from 'node:assert/strict';
import { SHORTCUTS, resolveShortcut, isTypingTarget, cycleIndex, trapTab, describeShortcuts, SHORTCUT_HELP } from '../src/ui/shortcuts.js';
import { PANELS } from '../src/ui/layout.js';

const ev = (key, extra = {}) => ({ key, target: { tagName: 'BODY' }, ...extra });

test('every panel has a number shortcut and keys are unique per modifier set', () => {
  for (const p of PANELS) assert.ok(SHORTCUTS.some((s) => s.action === `panel:${p.id}`), p.id);
  const sigs = SHORTCUTS.map((s) => `${s.key}|${!!s.alt}`);
  assert.equal(new Set(sigs).size, sigs.length);
});
test('resolveShortcut maps keys and respects modifiers', () => {
  assert.equal(resolveShortcut(ev('2')), 'panel:trade');
  assert.equal(resolveShortcut(ev('M')), 'focus:map');
  assert.equal(resolveShortcut(ev('.', { altKey: true })), 'focus:next-panel');
  assert.equal(resolveShortcut(ev('.')), null);
  assert.equal(resolveShortcut(ev('r', { ctrlKey: true })), null);
  assert.equal(resolveShortcut(ev('r', { metaKey: true })), null);
  assert.equal(resolveShortcut(null), null);
});
test('shortcuts are ignored while typing', () => {
  assert.ok(isTypingTarget({ tagName: 'INPUT' }));
  assert.ok(isTypingTarget({ tagName: 'DIV', isContentEditable: true }));
  assert.ok(!isTypingTarget({ tagName: 'BUTTON' }));
  assert.equal(resolveShortcut({ key: '1', target: { tagName: 'INPUT' } }), null);
});
test('cycleIndex wraps and handles empty/none-focused', () => {
  assert.equal(cycleIndex(2, 3, 1), 0);
  assert.equal(cycleIndex(0, 3, -1), 2);
  assert.equal(cycleIndex(-1, 4, 1), 0);
  assert.equal(cycleIndex(-1, 4, -1), 3);
  assert.equal(cycleIndex(0, 0), -1);
});
test('trapTab keeps focus inside a dialog', () => {
  const f = ['close', 'search'];
  assert.equal(trapTab(f, 1, false), 0);
  assert.equal(trapTab(f, 0, true), 1);
  assert.equal(trapTab([], 0, false), -1);
});
test('help text lists shortcuts', () => {
  const rows = describeShortcuts();
  assert.ok(rows.some((r) => r.keys === 'Alt+.'));
  assert.ok(!rows.some((r) => r.keys === 'Tab'));
  assert.match(SHORTCUT_HELP.body, /M: Focus the galaxy map/);
});
