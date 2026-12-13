import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { Memory, BIG_FONT, BIG_FONT_START, BIG_FONT_HEIGHT, PROGRAM_START } from '../src/memory.js';
import { decode } from '../src/decoder.js';
import { disasmOp } from '../src/disasm.js';
import { assemble } from '../src/asm/index.js';

test('big font is installed after the small font and below the program area', () => {
  const m = new Memory();
  assert.equal(BIG_FONT.length, 100);
  for (let i = 0; i < 100; i++) assert.equal(m.read(BIG_FONT_START + i), BIG_FONT[i]);
  assert.ok(BIG_FONT_START + 100 <= PROGRAM_START);
  assert.equal(Memory.bigGlyphAddress(7), BIG_FONT_START + 7 * BIG_FONT_HEIGHT);
});

test('decoder and disassembler know Fx30', () => {
  assert.equal(decode(0xf330).name, 'LD_BIGFONT');
  assert.equal(disasmOp(0xf330), 'LD HF, V3');
});

test('assembler encodes LD HF, Vx', () => {
  const { bytes } = assemble('LD HF, V3');
  assert.deepEqual([...bytes].slice(0, 2), [0xf3, 0x30]);
});

test('Fx30 points I at the big glyph and a hi-res draw shows it', () => {
  const m = new Machine();
  // 00FF, V0=8, F030 (I = glyph 8), V1=0, D01A (10 rows at (8,0))
  m.loadRom([0x00, 0xff, 0x60, 0x08, 0xf0, 0x30, 0x61, 0x00, 0xd0, 0x1a]);
  for (let i = 0; i < 5; i++) m.step();
  assert.equal(m.cpu.I, Memory.bigGlyphAddress(8));
  const d = m.display;
  // first row of "8" is 0x3C: bits 2..5 lit
  assert.deepEqual([0, 1, 2, 3, 4, 5, 6, 7].map((c) => d.get(8 + c, 0)), [0, 0, 1, 1, 1, 1, 0, 0]);
  assert.equal(d.get(8, 9), 0);
  assert.equal(d.get(10, 9), 1);
});

test('big glyph digit wraps modulo 10 and ignores the high nibble', () => {
  assert.equal(Memory.bigGlyphAddress(0x13), Memory.bigGlyphAddress(3));
  assert.equal(Memory.bigGlyphAddress(11), Memory.bigGlyphAddress(1));
});
