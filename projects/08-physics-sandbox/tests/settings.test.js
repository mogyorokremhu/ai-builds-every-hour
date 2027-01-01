import test from 'node:test';
import assert from 'node:assert/strict';
import { SCHEMA, coerce, defaults, createSettings, nudge, panelRows, renderPanel, serialize, deserialize, saveSettings, loadSettings, autoSave, SETTINGS_KEY } from '../src/settings.js';

const memStore = () => { const m = new Map(); return { getItem: (k) => (m.has(k) ? m.get(k) : null), setItem: (k, v) => m.set(k, v), m }; };

test('defaults and coercion clamp values', () => {
  const s = createSettings({ gravity: 99, substeps: 5.6, colorScheme: 'neon', showGrid: 'yes', bogus: 1 });
  assert.equal(s.get('gravity'), 40);
  assert.equal(s.get('substeps'), 6);
  assert.equal(s.get('colorScheme'), 'dark');
  assert.equal(s.get('showGrid'), true);
  assert.equal(coerce('nope', 1).ok, false);
  assert.equal(coerce('gravity', NaN).ok, false);
});

test('set validates, notifies only on change, and reset restores', () => {
  const s = createSettings();
  const seen = [];
  const off = s.onChange((k, v, o) => seen.push([k, v, o]));
  assert.equal(s.set('gravity', 3), true);
  assert.equal(s.set('gravity', 3), false);
  assert.throws(() => s.set('gravity', 'x'));
  assert.throws(() => s.set('zzz', 1));
  assert.deepEqual(seen, [['gravity', 3, 9.81]]);
  off();
  s.reset();
  assert.equal(seen.length, 1);
  assert.ok(s.isDefault());
});

test('nudge toggles, cycles and steps', () => {
  const s = createSettings();
  assert.equal(nudge(s, 'allowSleep'), false);
  assert.equal(nudge(s, 'debugDraw', 1), 'outline');
  assert.equal(nudge(s, 'debugDraw', -1), 'off');
  assert.equal(nudge(s, 'debugDraw', -1), 'islands');
  assert.equal(nudge(s, 'soundVolume', 1), 0.65);
  s.set('soundVolume', 1);
  assert.equal(nudge(s, 'soundVolume', 1), 1);
});

test('panel rows group by section and mark changes', () => {
  const s = createSettings({ showContacts: true });
  const groups = panelRows(s);
  assert.deepEqual(groups.map((g) => g.group), ['World', 'View', 'Audio']);
  assert.equal(groups[1].rows.find((r) => r.key === 'showContacts').changed, true);
  assert.match(renderPanel(s), /Show contacts\s+on \*/);
});

test('serialize round trip and corrupt input fall back', () => {
  const s = createSettings({ gravity: 2, colorScheme: 'light' });
  const back = deserialize(serialize(s));
  assert.deepEqual(back.all(), s.all());
  assert.deepEqual(deserialize('{not json').all(), defaults());
  assert.deepEqual(deserialize('{"version":9,"values":{}}').all(), defaults());
});

test('storage save/load, failures and auto-save', () => {
  const st = memStore();
  const s = createSettings();
  const off = autoSave(s, st);
  s.set('impactSounds', false);
  assert.ok(st.m.has(SETTINGS_KEY));
  assert.equal(loadSettings(st).get('impactSounds'), false);
  off();
  s.set('gravity', 1);
  assert.equal(loadSettings(st).get('gravity'), 9.81);
  const bad = { getItem() { throw new Error('x'); }, setItem() { throw new Error('x'); } };
  assert.equal(saveSettings(s, bad), false);
  assert.ok(loadSettings(bad).isDefault());
  assert.ok(Object.keys(SCHEMA).length >= 10);
});
