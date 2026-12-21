import test from 'node:test';
import assert from 'node:assert/strict';
import { defaults, sanitize, migrate, parse, serialize, SettingsStore, MemoryStorage, detectBackend, STORAGE_KEY } from '../src/settings.js';

test('sanitize drops unknown keys and bad values', () => {
  const s = sanitize({ theme: 'amber', crt: 'yes', volume: 2, junk: 1, cyclesPerFrame: 20 });
  assert.equal(s.theme, 'amber');
  assert.equal(s.crt, true);
  assert.equal(s.volume, 0.5);
  assert.equal(s.cyclesPerFrame, 20);
  assert.ok(!('junk' in s));
});

test('migrate upgrades v1 shape', () => {
  const m = migrate({ speed: 30, sound: false, theme: 'x' });
  assert.deepEqual(m, { theme: 'x', cyclesPerFrame: 30, muted: true });
  assert.equal(parse(JSON.stringify({ speed: 30 })).cyclesPerFrame, 30);
});

test('parse survives garbage', () => {
  assert.deepEqual(parse('{not json'), defaults());
  assert.deepEqual(parse('null'), defaults());
});

test('round trip through storage', () => {
  const be = new MemoryStorage();
  const a = new SettingsStore(be);
  assert.equal(a.set('theme', 'green'), true);
  assert.equal(a.set('touchMode', 'hex'), true);
  const b = new SettingsStore(be);
  assert.equal(b.get('theme'), 'green');
  assert.equal(b.get('touchMode'), 'hex');
  assert.ok(be.getItem(STORAGE_KEY).includes('"version":2'));
});

test('invalid set is rejected', () => {
  const s = new SettingsStore(new MemoryStorage());
  assert.equal(s.set('volume', 5), false);
  assert.equal(s.set('nope', 1), false);
  assert.equal(s.get('volume'), 0.5);
});

test('falls back to memory when storage throws', () => {
  const bad = { getItem() { throw new Error('denied'); }, setItem() { throw new Error('denied'); }, removeItem() { throw new Error('denied'); } };
  const s = new SettingsStore(bad);
  assert.equal(s.set('crt', false), true);
  assert.equal(s.usingMemory, true);
  assert.equal(s.get('crt'), false);
});

test('no backend means memory only; listeners and reset work', () => {
  const s = new SettingsStore(undefined);
  assert.equal(s.usingMemory, true);
  const seen = [];
  const off = s.onChange((k, v) => seen.push([k, v]));
  s.set('muted', true); s.set('muted', true);
  assert.deepEqual(seen, [['muted', true]]);
  s.reset();
  assert.equal(s.get('muted'), false);
  off(); s.set('muted', true);
  assert.equal(seen.length, 2);
});

test('detectBackend handles missing and throwing localStorage', () => {
  assert.equal(detectBackend({}), undefined);
  assert.equal(detectBackend({ get localStorage() { throw new Error('x'); } }), undefined);
  const ls = new MemoryStorage();
  assert.equal(detectBackend({ localStorage: ls }), ls);
  assert.equal(JSON.parse(serialize({ theme: 'a' })).values.theme, 'a');
});
