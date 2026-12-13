import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { Display } from '../src/display.js';
import { decode } from '../src/decoder.js';
import { disasmOp } from '../src/disasm.js';
import { assemble } from '../src/asm/index.js';

const boot = (words) => {
  const m = new Machine();
  m.loadRom(words.flatMap((w) => [w >> 8, w & 0xff]));
  return m;
};

test('decoder names the scroll opcodes', () => {
  assert.equal(decode(0x00c3).name, 'SCD');
  assert.equal(decode(0x00c3).n, 3);
  assert.equal(decode(0x00fb).name, 'SCR');
  assert.equal(decode(0x00fc).name, 'SCL');
});

test('disassembler prints scroll opcodes', () => {
  assert.equal(disasmOp(0x00c5), 'SCD 5');
  assert.equal(disasmOp(0x00fb), 'SCR');
  assert.equal(disasmOp(0x00fc), 'SCL');
});

test('scrollDown moves rows and blanks the top', () => {
  const d = new Display();
  d.drawSprite(0, 0, [0x80]);
  d.drawSprite(0, 31, [0x80]);
  d.scrollDown(2);
  assert.equal(d.get(0, 2), 1);
  assert.equal(d.get(0, 0), 0);
  assert.equal(d.count(), 1); // bottom row fell off
});

test('scrollRight/Left shift 4 pixels without wrapping', () => {
  const d = new Display();
  d.drawSprite(60, 0, [0x80]);
  d.drawSprite(2, 1, [0x80]);
  d.scrollRight(4);
  assert.equal(d.get(64 - 1, 0), 0);
  assert.equal(d.count(), 1);
  assert.equal(d.get(6, 1), 1);
  d.scrollLeft(4);
  assert.equal(d.get(2, 1), 1);
  d.scrollLeft(4);
  assert.equal(d.count(), 0);
});

test('hires scrolling works on 128 columns', () => {
  const d = new Display();
  d.setHires(true);
  d.drawSprite(100, 10, [0x80]);
  d.scrollRight(4);
  assert.equal(d.get(104, 10), 1);
  d.scrollDown(3);
  assert.equal(d.get(104, 13), 1);
});

test('machine executes 00Cn, 00FB, 00FC', () => {
  const m = boot([0x6000, 0xa200, 0xd001, 0x00c2, 0x00fb, 0x00fc]);
  m.display.setHires(false);
  m.step(); m.step(); m.step();
  const before = m.display.count();
  m.step();
  m.step();
  m.step();
  assert.equal(m.display.count(), before);
});

test('assembler encodes SCD/SCR/SCL', () => {
  const r = assemble('SCD 7\nSCR\nSCL\n');
  const bytes = r.bytes ?? r.rom ?? r;
  assert.deepEqual([...bytes].slice(0, 6), [0x00, 0xc7, 0x00, 0xfb, 0x00, 0xfc]);
});
