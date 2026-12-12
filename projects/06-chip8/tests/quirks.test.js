import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { makeQuirks, presetName, PRESETS } from '../src/quirks.js';

const run = (words, opts) => {
  const m = new Machine(opts);
  m.loadRom(words.flatMap((w) => [w >> 8, w & 0xff]));
  for (let i = 0; i < words.length; i++) m.step();
  return m;
};

test('makeQuirks validates names and flags', () => {
  assert.throws(() => makeQuirks('nope'), /unknown quirk preset/);
  assert.throws(() => makeQuirks({ bogus: true }), /unknown quirk flag/);
  assert.equal(makeQuirks('modern', { wrapSprites: false }).wrapSprites, false);
  assert.equal(presetName(makeQuirks('cosmac')), 'cosmac');
  assert.equal(presetName(makeQuirks('cosmac', { jumpWithVx: true })), null);
});

test('shift quirk: Vy source versus in-place', () => {
  const rom = [0x6004, 0x6108, 0x8016]; // V0=4, V1=8, V0 = shr
  assert.equal(run(rom).cpu.getV(0), 4); // default: Vy(8)>>1
  assert.equal(run(rom, { quirks: 'superchip' }).cpu.getV(0), 2); // Vx(4)>>1
});

test('load/store increments I only under the cosmac preset', () => {
  const rom = [0xa300, 0x6001, 0xf255];
  assert.equal(run(rom).cpu.I, 0x300);
  assert.equal(run(rom, { quirks: 'cosmac' }).cpu.I, 0x303);
  assert.equal(run([0xa300, 0xf265], { quirks: 'cosmac' }).cpu.I, 0x303);
});

test('Bnnn uses V0 normally and Vx under superchip', () => {
  const rom = [0x6002, 0x6204, 0xb200]; // V0=2 V2=4; B2 00
  assert.equal(run(rom).cpu.pc, 0x202);
  assert.equal(run(rom, { quirks: 'superchip' }).cpu.pc, 0x204);
});

test('wrapSprites quirk reaches the display and setQuirks switches it live', () => {
  const m = new Machine({ quirks: 'modern' });
  assert.equal(m.display.wrap, true);
  m.setQuirks('cosmac');
  assert.equal(m.display.wrap, false);
  assert.deepEqual({ ...m.quirks }, PRESETS.cosmac);
});
