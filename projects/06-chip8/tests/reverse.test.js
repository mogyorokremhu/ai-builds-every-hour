import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { Debugger } from '../src/debugger.js';
import { ReverseStepper } from '../src/reverse.js';
import { saveState } from '../src/savestate.js';
import { assembleToBytes } from '../src/asm/index.js';

const mk = (src) => { const m = new Machine(); m.loadRom(assembleToBytes(src)); return m; };

test('stepping forward then back restores the exact state', () => {
  const m = mk('LD V0, 5\nLD I, 0x300\nLD [I], V0\nADD V0, 3\nLD V1, 9\nend: JP end');
  const r = new ReverseStepper(m);
  const states = [JSON.stringify(saveState(m))];
  for (let i = 0; i < 5; i++) { r.step(); states.push(JSON.stringify(saveState(m))); }
  assert.equal(r.depth, 5);
  for (let i = 4; i >= 0; i--) {
    assert.equal(r.stepBack(), true);
    assert.equal(JSON.stringify(saveState(m)), states[i]);
  }
  assert.equal(r.stepBack(), false);
});

test('memory writes and calls are undone', () => {
  const m = mk('CALL sub\nLD V2, 1\nend: JP end\nsub: LD V0, 7\nLD I, 0x400\nLD [I], V0\nRET');
  const r = new ReverseStepper(m);
  for (let i = 0; i < 5; i++) r.step();
  assert.equal(m.memory.bytes[0x400], 7);
  r.back(2);
  assert.equal(m.memory.bytes[0x400], 0);
  assert.equal(m.cpu.sp, 1);
  r.back(3);
  assert.equal(m.cpu.sp, 0);
  assert.equal(m.cpu.pc, 0x200);
});

test('sprite drawing and collision flag are undone', () => {
  const m = mk('LD I, 0x300\nLD V0, 2\nDRW V0, V0, 1\nDRW V0, V0, 1\nend: JP end');
  m.memory.bytes[0x300] = 0xff;
  const r = new ReverseStepper(m);
  for (let i = 0; i < 4; i++) r.step();
  assert.equal(m.cpu.V[0xf], 1);
  assert.equal(m.display.get(2, 2), 0);
  r.stepBack();
  assert.equal(m.cpu.V[0xf], 0);
  assert.equal(m.display.get(2, 2), 1);
  r.stepBack();
  assert.equal(m.display.get(2, 2), 0);
});

test('capacity drops the oldest records; failed steps record nothing', () => {
  const m = mk('LD V0, 1\nLD V0, 2\nLD V0, 3\nLD V0, 4');
  const r = new ReverseStepper(m, 2);
  for (let i = 0; i < 4; i++) r.step();
  assert.equal(r.depth, 2);
  assert.equal(r.back(10), 2);
  assert.equal(m.cpu.V[0], 2);
  const bad = new Machine();
  bad.memory.bytes[0x200] = 0x5f; bad.memory.bytes[0x201] = 0xff;
  const rb = new ReverseStepper(bad);
  assert.throws(() => rb.step());
  assert.equal(rb.depth, 0);
  assert.throws(() => new ReverseStepper(m, 0), RangeError);
});

test('backUntil stops when the predicate holds', () => {
  const m = mk('LD V0, 1\nLD V0, 2\nLD V0, 3\nLD V0, 4');
  const r = new ReverseStepper(m);
  for (let i = 0; i < 4; i++) r.step();
  assert.equal(r.backUntil((mm) => mm.cpu.V[0] === 2), 2);
});

test('hires toggle is undone with the old frame', () => {
  const m = mk('LD I, 0x300\nLD V0, 1\nDRW V0, V0, 1\nHIGH\nend: JP end');
  m.memory.bytes[0x300] = 0x80;
  const r = new ReverseStepper(m);
  for (let i = 0; i < 4; i++) r.step();
  assert.equal(m.display.hires, true);
  r.stepBack();
  assert.equal(m.display.hires, false);
  assert.equal(m.display.get(1, 1), 1);
});

test('debugger stepBack keeps the trace in sync and requires enableReverse', () => {
  const m = mk('LD V0, 1\nLD V1, 2\nLD V2, 3\nend: JP end');
  const d = new Debugger(m);
  assert.throws(() => d.stepBack(), /not enabled/);
  d.enableTrace(16);
  d.enableReverse();
  d.step(); d.step(); d.step();
  assert.equal(d.trace.length, 3);
  assert.equal(d.stepBack(2), 2);
  assert.equal(d.trace.length, 1);
  assert.equal(m.cpu.pc, 0x202);
  assert.equal(m.cpu.V[1], 0);
  d.step();
  assert.equal(m.cpu.V[1], 2);
});
