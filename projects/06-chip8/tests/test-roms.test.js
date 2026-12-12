import test from 'node:test';
import assert from 'node:assert/strict';
import { TEST_ROMS, checkTestRom, checkAll } from '../src/test-roms.js';
import { runRom } from '../src/rom-runner.js';

for (const entry of TEST_ROMS) {
  test(`known ROM: ${entry.name} (${entry.quirks})`, () => {
    const r = checkTestRom(entry);
    assert.deepEqual(r.problems, []);
  });
}

test('checkTestRom reports mismatches', () => {
  const bad = { ...TEST_ROMS[0], expect: { v: { 0: 9 } } };
  const r = checkTestRom(bad);
  assert.equal(r.ok, false);
  assert.match(r.problems[0], /V0: want 9/);
});

test('checkAll passes every entry', () => {
  assert.ok(checkAll().every((r) => r.ok));
});

test('quirk presets give different results for the same ROM', () => {
  const shift = TEST_ROMS.find((e) => e.name === 'shift-cosmac').rom;
  const a = runRom(shift, { quirks: 'cosmac' }).machine.cpu.getV(0);
  const b = runRom(shift, { quirks: 'superchip' }).machine.cpu.getV(0);
  assert.notEqual(a, b);
});

test('quirk overrides on top of a preset change behaviour', () => {
  const rom = TEST_ROMS.find((e) => e.name === 'store-modern').rom;
  const m = runRom(rom, { quirks: { loadStoreIncrementsI: true } }).machine;
  assert.equal(m.cpu.I, 0x303);
});

test('wrapSprites quirk wraps a sprite at the right edge', () => {
  // V0=62, V1=0, I=font 0 (row 0xF0 = 4 pixels), draw 1 row
  const rom = Uint8Array.from([0x60, 62, 0x61, 0, 0xa0, 0x50, 0xd0, 0x11, 0x12, 0x08]);
  const clip = runRom(rom, { quirks: 'default' }).machine.display.pixels;
  const wrap = runRom(rom, { quirks: 'modern' }).machine.display.pixels;
  assert.equal(clip[0], 0);
  assert.equal(wrap[0], 1);
});
