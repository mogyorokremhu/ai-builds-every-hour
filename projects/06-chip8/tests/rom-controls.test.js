import { test } from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { validateRom, romTitle, readRomFile, firstDroppedFile, builtinNames, builtinRom, bindDrop, MAX_ROM_SIZE } from '../src/rom-loader.js';
import { RunControls, SPEEDS } from '../src/run-controls.js';

test('validateRom rejects empty, oversized and non-byte input', () => {
  assert.throws(() => validateRom(new Uint8Array(0)), /empty/);
  assert.throws(() => validateRom(new Uint8Array(MAX_ROM_SIZE + 1)), /maximum/);
  assert.throws(() => validateRom([1, 2]), TypeError);
  assert.equal(validateRom(new Uint8Array(2)).length, 2);
});

test('romTitle cleans file names', () => {
  assert.equal(romTitle('my_cool-game.ch8'), 'my cool game');
  assert.equal(romTitle('.ch8'), 'untitled');
});

test('readRomFile reads a File-like object', async () => {
  const file = { name: 'pong.ch8', arrayBuffer: async () => new Uint8Array([0x60, 0x01]).buffer };
  const rom = await readRomFile(file);
  assert.equal(rom.name, 'pong');
  assert.deepEqual([...rom.bytes], [0x60, 0x01]);
});

test('firstDroppedFile handles empty drops', () => {
  assert.equal(firstDroppedFile(null), null);
  assert.equal(firstDroppedFile({ files: [] }), null);
  assert.equal(firstDroppedFile({ files: ['a'] }), 'a');
});

test('built-in ROMs assemble and run', () => {
  assert.ok(builtinNames().length >= 2);
  const m = new Machine();
  m.loadRom(builtinRom('draw digit').bytes);
  for (let i = 0; i < 10; i++) m.step();
  assert.ok(m.display.dirty);
  assert.throws(() => builtinRom('nope'), /no built-in/);
});

test('bindDrop loads dropped file and reports errors', async () => {
  const handlers = {};
  const target = { addEventListener: (n, f) => { handlers[n] = f; } };
  const got = [], errs = [];
  bindDrop(target, (r) => got.push(r), (e) => errs.push(e));
  let prevented = 0;
  const ev = (files) => ({ preventDefault: () => prevented++, dataTransfer: { files } });
  await handlers.drop(ev([{ name: 'a.ch8', arrayBuffer: async () => new Uint8Array([1, 2]).buffer }]));
  await handlers.drop(ev([{ name: 'b.ch8', arrayBuffer: async () => new Uint8Array(0).buffer }]));
  await handlers.drop(ev([]));
  assert.equal(got.length, 1);
  assert.equal(errs.length, 1);
  assert.equal(prevented, 3);
});

test('RunControls ticks, carries fractions, pauses and steps', () => {
  const m = new Machine();
  m.loadRom(new Uint8Array([0x70, 0x01, 0x12, 0x00])); // add v0,1 ; jp 200
  const c = new RunControls(m, { cyclesPerSecond: 100 });
  assert.equal(c.tick(25), 2);
  assert.equal(c.tick(25), 3); // 2.5 carried + 2.5
  c.pause();
  assert.equal(c.tick(1000), 0);
  c.resume();
  assert.equal(c.toggle(), true);
  const before = m.cycles;
  c.stepOnce();
  assert.equal(m.cycles, before + 1);
  assert.equal(c.paused, true);
});

test('speed controls walk the preset ladder', () => {
  const c = new RunControls(new Machine(), { cyclesPerSecond: 600 });
  assert.equal(c.faster(), 1200);
  assert.equal(c.slower(), 600);
  c.setSpeed(SPEEDS[0]);
  assert.equal(c.slower(), SPEEDS[0]);
  assert.throws(() => c.setSpeed(0), RangeError);
});
