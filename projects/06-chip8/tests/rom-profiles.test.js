import test from 'node:test';
import assert from 'node:assert/strict';
import { ProfileStore, normaliseProfile, profileFromDetection, applyKeyOverrides } from '../src/rom-profiles.js';
import { builtinRom } from '../src/rom-loader.js';
import { DEFAULT_KEY_MAP } from '../src/key-map.js';
import { detectQuirks } from '../src/quirk-detect.js';

const rom = (words) => Uint8Array.from([...words, 0x1000 | (0x200 + 2 * words.length)].flatMap((w) => [w >> 8, w & 0xff]));

test('normaliseProfile validates fields', () => {
  assert.deepEqual(normaliseProfile({ cyclesPerFrame: 20, palette: 'ice' }), { cyclesPerFrame: 20, palette: 'ice' });
  assert.throws(() => normaliseProfile({ cyclesPerFrame: 0 }), RangeError);
  assert.throws(() => normaliseProfile({ cyclesPerFrame: 2.5 }), RangeError);
  assert.throws(() => normaliseProfile({ palette: 'nope' }), RangeError);
  assert.throws(() => normaliseProfile({ quirks: 'bogus' }), RangeError);
  assert.throws(() => normaliseProfile({ keys: { ab: 1 } }), RangeError);
  assert.throws(() => normaliseProfile({ keys: { a: 16 } }), RangeError);
  assert.throws(() => normaliseProfile(null), TypeError);
});

test('quirks expand from preset names and overrides', () => {
  const p = normaliseProfile({ quirks: { jumpWithVx: true }, keys: { W: 5 } });
  assert.equal(p.quirks.jumpWithVx, true);
  assert.equal(p.quirks.shiftUsesVy, true);
  assert.deepEqual(p.keys, { w: 5 });
});

test('resolve layers: default, rom-db, profile', () => {
  const store = new ProfileStore();
  const unknown = rom([0x6001]);
  assert.equal(store.resolve(unknown).source, 'default');
  const pong = builtinRom('pong').bytes;
  const r = store.resolve(pong);
  assert.equal(r.source, 'rom-db');
  assert.equal(r.quirks.displayWait, true); // cosmac
  store.set(pong, { quirks: 'modern', cyclesPerFrame: 30 });
  const r2 = store.resolve(pong);
  assert.equal(r2.source, 'profile');
  assert.equal(r2.quirks.wrapSprites, true);
  assert.equal(r2.cyclesPerFrame, 30);
  assert.equal(r2.palette, 'classic');
});

test('resolve with detect picks up a shift-sensitive ROM', () => {
  const store = new ProfileStore();
  const r = store.resolve(rom([0x6081, 0x6106, 0x8016]), { detect: true });
  assert.equal(r.source, 'detected');
  assert.ok(r.notes.includes('confidence'));
});

test('update merges and keys merge', () => {
  const store = new ProfileStore();
  const b = rom([0x6002]);
  store.update(b, { palette: 'ice', keys: { a: 1 } });
  store.update(b, { cyclesPerFrame: 40, keys: { d: 2 } });
  assert.deepEqual(store.get(b), { palette: 'ice', keys: { a: 1, d: 2 }, cyclesPerFrame: 40 });
});

test('get returns a copy; delete and clear work', () => {
  const store = new ProfileStore();
  const b = rom([0x6003]);
  store.set(b, { palette: 'sunset' });
  store.get(b).palette = 'ice';
  assert.equal(store.get(b).palette, 'sunset');
  assert.ok(store.has(b));
  assert.ok(store.delete(b));
  assert.equal(store.get(b), null);
  store.set(b, {}); store.clear();
  assert.equal(store.size, 0);
});

test('profiles survive rename (content keyed) and JSON round trip', () => {
  const store = new ProfileStore();
  const b = rom([0x6004, 0x6105]);
  store.set(b, { quirks: 'superchip', palette: 'gameboy', notes: 'x'.repeat(600) });
  const json = JSON.stringify(store.toJSON());
  const back = ProfileStore.fromJSON(json);
  assert.deepEqual(back.get(Uint8Array.from(b)), store.get(b));
  assert.equal(back.get(b).notes.length, 500);
  assert.deepEqual(back.skipped, []);
});

test('fromJSON skips bad entries and rejects wrong version', () => {
  const s = ProfileStore.fromJSON({ version: 1, profiles: { deadbeef: { palette: 'ice' }, zz: {}, '12345678': { cyclesPerFrame: -1 } } });
  assert.equal(s.size, 1);
  assert.equal(s.skipped.length, 2);
  assert.throws(() => ProfileStore.fromJSON({ version: 9, profiles: {} }), RangeError);
});

test('boot builds a configured machine', () => {
  const store = new ProfileStore();
  const b = rom([0x6081, 0x6106, 0x8016]);
  store.set(b, { quirks: { shiftUsesVy: false } });
  const { machine, settings } = store.boot(b);
  assert.equal(settings.source, 'profile');
  for (let i = 0; i < 3; i++) machine.step();
  assert.equal(machine.cpu.V[0], 0x40); // shifted Vx in place
});

test('profileFromDetection and key overrides', () => {
  const d = detectQuirks(rom([0x6081, 0x6106, 0x8016]));
  const p = profileFromDetection(d);
  assert.ok(p.notes.startsWith('auto:'));
  const map = applyKeyOverrides(DEFAULT_KEY_MAP, { j: 4 });
  assert.equal(map.j, 4);
  assert.equal(Object.values(map).filter((v) => v === 4).length, 1);
});
