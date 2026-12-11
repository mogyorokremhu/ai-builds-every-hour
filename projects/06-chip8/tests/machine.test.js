import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine, UnknownOpcodeError } from '../src/machine.js';
import { PROGRAM_START, FONT_START, FONT } from '../src/memory.js';
import { decode } from '../src/decoder.js';

const rom = (...words) => words.flatMap((w) => [w >> 8, w & 0xff]);

test('fetch reads big-endian and advances PC by 2', () => {
  const m = new Machine();
  m.loadRom(rom(0x1234));
  assert.equal(m.fetch(), 0x1234);
  assert.equal(m.cpu.pc, PROGRAM_START + 2);
});

test('JP sets PC to nnn', () => {
  const m = new Machine();
  m.loadRom(rom(0x1456));
  const d = m.step();
  assert.equal(d.name, 'JP');
  assert.equal(m.cpu.pc, 0x456);
  assert.equal(m.cycles, 1);
});

test('CALL pushes the return address and RET pops it', () => {
  const m = new Machine();
  m.loadRom(rom(0x2208, 0x1200)); // 0x200 CALL 0x208 ; 0x202 JP 0x200
  m.memory.write(0x208, 0x00);
  m.memory.write(0x209, 0xee);
  m.step();
  assert.equal(m.cpu.pc, 0x208);
  assert.deepEqual(m.cpu.snapshot().stack, [0x202]);
  m.step();
  assert.equal(m.cpu.pc, 0x202);
  assert.equal(m.cpu.sp, 0);
});

test('nested calls unwind in order', () => {
  const m = new Machine();
  m.loadRom(rom(0x2204, 0x1200, 0x2208, 0x00ee, 0x00ee));
  m.run(2); // CALL 204, CALL 208
  assert.deepEqual(m.cpu.snapshot().stack, [0x202, 0x206]);
  m.run(2); // RET at 208, RET at 206
  assert.equal(m.cpu.pc, 0x202);
});

test('RET with an empty stack throws underflow', () => {
  const m = new Machine();
  m.loadRom(rom(0x00ee));
  assert.throws(() => m.step(), /stack underflow/);
});

test('seventeen nested calls overflow the 16-deep stack', () => {
  const m = new Machine();
  m.loadRom(rom(0x2200)); // CALL itself forever
  assert.throws(() => m.run(100), /stack overflow/);
  assert.equal(m.cpu.sp, 16);
});

test('unknown opcode restores PC and reports address', () => {
  const m = new Machine();
  m.loadRom(rom(0x5121));
  assert.throws(() => m.step(), (e) => e instanceof UnknownOpcodeError && e.pc === 0x200 && e.op === 0x5121);
  assert.equal(m.cpu.pc, PROGRAM_START);
});

test('run stops on the until predicate and install adds handlers', () => {
  let seen = 0;
  const m = new Machine({ ops: [{ LD_BYTE: (mm, d) => { mm.cpu.setV(d.x, d.kk); seen++; } }] });
  m.loadRom(rom(0x6001, 0x6102, 0x6203, 0x1206));
  const ran = m.run(10, (mm) => mm.cpu.pc >= 0x204);
  assert.equal(ran, 2);
  assert.equal(seen, 2);
  assert.deepEqual([m.cpu.getV(0), m.cpu.getV(1)], [1, 2]);
});

test('Phase 1 integration: memory, decoder and flow agree', () => {
  const m = new Machine();
  assert.deepEqual(Array.from(m.memory.bytes.slice(FONT_START, FONT_START + 5)), Array.from(FONT.slice(0, 5)));
  m.loadRom(rom(0x2204, 0x1200, 0x2208, 0x00ee, 0x00ee));
  const names = [];
  for (let i = 0; i < 4; i++) names.push(m.step().name);
  assert.deepEqual(names, ['CALL', 'CALL', 'RET', 'RET']);
  assert.equal(decode(m.memory.readWord(m.cpu.pc)).name, 'JP');
  m.reset();
  assert.equal(m.cpu.pc, PROGRAM_START);
  assert.equal(m.cycles, 0);
});
