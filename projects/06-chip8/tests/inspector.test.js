import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { assembleToBytes } from '../src/asm/index.js';
import { registerSnapshot, formatRegisters, hexDump, spriteView, diffRegisters, nearPc } from '../src/inspector.js';

function mk(src) {
  const m = new Machine();
  m.loadRom(assembleToBytes(src));
  return m;
}

test('registerSnapshot reflects state', () => {
  const m = mk('LD V2, 7\nLD I, 0x300');
  m.step(); m.step();
  const s = registerSnapshot(m);
  assert.equal(s.V[2], 7);
  assert.equal(s.I, 0x300);
  assert.equal(s.pc, 0x204);
});

test('formatRegisters has rows, stack and next instruction', () => {
  const m = mk('LD V0, 0xAB\nJP 0x200');
  m.step();
  const t = formatRegisters(m);
  assert.match(t, /V0=AB/);
  assert.match(t, /stack: \(empty\)/);
  assert.match(t, /next: 202: 1200/);
  assert.equal(t.split('\n').length, 5);
});

test('hexDump shows font bytes and ascii', () => {
  const m = mk('db 0x48, 0x69');
  const d = hexDump(m, 0x200, 4);
  assert.match(d, /^200  48 69 00 00/);
  assert.match(d, /\|Hi\.\.\|/);
});

test('hexDump clamps at end of memory', () => {
  const m = new Machine();
  assert.equal(hexDump(m, 0xff8, 100).split('\n').length, 1);
});

test('spriteView renders font glyph 0', () => {
  const m = new Machine();
  assert.equal(spriteView(m, 0x50, 5), '####....\n#..#....\n#..#....\n#..#....\n####....');
});

test('diffRegisters lists changes only', () => {
  const m = mk('LD V3, 5\nADD V3, 1');
  const a = registerSnapshot(m);
  m.step();
  const d = diffRegisters(a, registerSnapshot(m));
  assert.deepEqual(d, ['V3: 00 -> 05', 'PC: 200 -> 202']);
});

test('nearPc marks current instruction', () => {
  const m = mk('LD V0, 1\nLD V1, 2');
  const t = nearPc(m, 2);
  assert.match(t.split('\n')[0], /^> 200: 6001/);
  assert.match(t.split('\n')[1], /^  202: 6102/);
});
