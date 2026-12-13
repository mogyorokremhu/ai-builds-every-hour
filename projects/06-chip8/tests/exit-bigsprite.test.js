import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { Display } from '../src/display.js';
import { decode } from '../src/decoder.js';
import { disasmOp } from '../src/disasm.js';
import { assemble } from '../src/asm/index.js';

const boot = (words, bytes = []) => {
  const m = new Machine();
  m.loadRom([...words.flatMap((w) => [w >> 8, w & 0xff]), ...bytes]);
  return m;
};

test('decoder and disassembler know EXIT', () => {
  assert.equal(decode(0x00fd).name, 'EXIT');
  assert.equal(disasmOp(0x00fd), 'EXIT');
});

test('assembler encodes EXIT', () => {
  const r = assemble('EXIT');
  assert.deepEqual([...(r.bytes ?? r.rom ?? r)].slice(0, 2), [0x00, 0xfd]);
});

test('EXIT halts the machine and run() stops', () => {
  const m = boot([0x6001, 0x00fd, 0x6002]);
  const ran = m.run(100);
  assert.equal(m.halted, true);
  assert.equal(ran, 2);
  assert.equal(m.cpu.getV(0), 1);
  m.step(); // no effect while halted
  assert.equal(m.cpu.pc, 0x202);
  m.reset();
  assert.equal(m.halted, false);
});

test('16-wide drawSprite draws and detects collision', () => {
  const d = new Display();
  d.setHires(true);
  const rows = Array(16).fill(0x8001);
  assert.equal(d.drawSprite(10, 5, rows, 16), 0);
  assert.equal(d.get(10, 5), 1);
  assert.equal(d.get(25, 20), 1);
  assert.equal(d.get(11, 5), 0);
  assert.equal(d.count(), 32);
  assert.equal(d.drawSprite(10, 5, rows, 16), 1);
  assert.equal(d.count(), 0);
});

test('Dxy0 in hi-res draws a 16x16 sprite from 32 bytes', () => {
  const data = [];
  for (let r = 0; r < 16; r++) data.push(0xff, 0xff);
  // 0x200 HIGH, 0x202 LD I,0x20A, 0x204 DRW V0,V1,0, 0x206 EXIT, pad, data at 0x20A
  const m = boot([0x00ff, 0xa20a, 0xd010, 0x00fd, 0x0000], data);
  m.run(10);
  assert.equal(m.display.count(), 256);
  assert.equal(m.cpu.getV(0xf), 0);
});

test('Dxy0 in low-res still draws nothing', () => {
  const m = boot([0xa204, 0xd010], [0xff, 0xff]);
  m.run(2);
  assert.equal(m.display.count(), 0);
});
