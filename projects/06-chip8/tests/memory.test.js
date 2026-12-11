import test from 'node:test';
import assert from 'node:assert/strict';
import { Memory, FONT, FONT_START, PROGRAM_START, MEMORY_SIZE } from '../src/memory.js';

test('font is installed at 0x050', () => {
  const m = new Memory();
  assert.equal(FONT.length, 80);
  for (let i = 0; i < 80; i++) assert.equal(m.read(FONT_START + i), FONT[i]);
  assert.equal(Memory.glyphAddress(0xA), FONT_START + 50);
});

test('read/write masks to a byte and checks bounds', () => {
  const m = new Memory();
  m.write(0x300, 0x1ff);
  assert.equal(m.read(0x300), 0xff);
  assert.throws(() => m.read(MEMORY_SIZE), RangeError);
  assert.throws(() => m.write(-1, 0), RangeError);
});

test('readWord is big-endian', () => {
  const m = new Memory();
  m.loadRom([0xA2, 0x2A]);
  assert.equal(m.readWord(PROGRAM_START), 0xA22A);
});

test('loadRom rejects oversized ROMs and reset restores the font', () => {
  const m = new Memory();
  assert.throws(() => m.loadRom(new Uint8Array(MEMORY_SIZE)), RangeError);
  assert.equal(m.loadRom([1, 2, 3]), 3);
  m.reset();
  assert.equal(m.read(PROGRAM_START), 0);
  assert.equal(m.read(FONT_START), 0xF0);
});
