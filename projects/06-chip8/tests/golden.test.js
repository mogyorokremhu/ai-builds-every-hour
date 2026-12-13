import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { buildAll, manifestOf, slug, GOLDEN_CYCLES } from '../scripts/rom-build.js';

const committed = JSON.parse(readFileSync(new URL('../roms/manifest.json', import.meta.url), 'utf8'));
const entries = buildAll();

test('slug makes file-safe names', () => {
  assert.equal(slug('lights out'), 'lights-out');
  assert.equal(slug('  Hex Clock!'), 'hex-clock');
});

test('every built-in ROM is in the committed manifest', () => {
  assert.deepEqual(Object.keys(committed).sort(), entries.map((e) => e.name).sort());
});

for (const e of entries) {
  test(`${e.name}: ROM bytes match the golden hash`, () => {
    assert.equal(e.romHash, committed[e.name].rom);
    assert.equal(e.size, committed[e.name].size);
  });
  test(`${e.name}: frame after ${GOLDEN_CYCLES} cycles matches the golden hash`, () => {
    assert.equal(e.frameHash, committed[e.name].frame, `frame changed:\n${e.frame}`);
  });
}

test('golden frames are not blank (each ROM draws something)', () => {
  for (const e of entries) assert.ok(e.frame.includes('#'), `${e.name} drew nothing`);
});

test('manifest generation is stable', () => {
  assert.deepEqual(manifestOf(buildAll()), manifestOf(entries));
});
