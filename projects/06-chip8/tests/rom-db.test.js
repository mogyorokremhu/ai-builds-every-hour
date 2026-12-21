import { test } from 'node:test';
import assert from 'node:assert/strict';
import { ROM_DB, lookup, identify, recommendedQuirks, search, validateDb, fingerprint } from '../src/rom-db.js';
import { builtinRom, builtinNames } from '../src/rom-loader.js';
import { presetName } from '../src/quirks.js';

test('database covers every built-in ROM and is self-consistent', () => {
  assert.deepEqual(validateDb(), []);
  assert.deepEqual(Object.keys(ROM_DB).sort(), builtinNames().sort());
});

test('lookup normalises filenames', () => {
  assert.equal(lookup('lights-out.ch8').title, 'Lights Out');
  assert.equal(lookup('HEX_CLOCK').name, 'hex clock');
  assert.equal(lookup('nope'), null);
  assert.equal(lookup('constructor'), null);
});

test('identify recognises built-in ROM bytes regardless of name', () => {
  for (const n of builtinNames()) assert.equal(identify(builtinRom(n).bytes).name, n);
  assert.equal(identify(new Uint8Array([0x12, 0x00])), null);
});

test('fingerprint is stable and sensitive to every byte', () => {
  assert.equal(fingerprint(new Uint8Array([])), '811c9dc5');
  assert.notEqual(fingerprint(new Uint8Array([1, 2])), fingerprint(new Uint8Array([2, 1])));
});

test('recommended quirks resolve to presets', () => {
  assert.equal(presetName(recommendedQuirks('pong')), 'cosmac');
  assert.equal(presetName(recommendedQuirks(builtinRom('snake').bytes)), 'default');
  assert.equal(presetName(recommendedQuirks(new Uint8Array([0]))), 'default');
});

test('search matches title, tags and description', () => {
  assert.deepEqual(search('puzzle').map((r) => r.name), ['lights out']);
  assert.ok(search('GAME').length === 4);
  assert.equal(search('').length, Object.keys(ROM_DB).length);
  assert.deepEqual(search('zzz'), []);
});
