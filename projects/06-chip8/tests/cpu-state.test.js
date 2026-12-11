import test from 'node:test';
import assert from 'node:assert/strict';
import { CpuState, STACK_DEPTH } from '../src/cpu-state.js';

test('reset puts PC at 0x200 and clears registers', () => {
  const c = new CpuState();
  c.setV(3, 9); c.setI(0x123); c.push(0x300);
  c.reset();
  assert.deepEqual(c.snapshot(), { V: new Array(16).fill(0), I: 0, pc: 0x200, sp: 0, stack: [] });
});

test('registers mask to a byte and check range', () => {
  const c = new CpuState();
  c.setV(1, 0x1ff);
  assert.equal(c.getV(1), 0xff);
  assert.throws(() => c.getV(16), RangeError);
  c.setFlag(true);
  assert.equal(c.getV(0xf), 1);
});

test('stack push/pop and bounds', () => {
  const c = new CpuState();
  c.push(0x210); c.push(0x2a0);
  assert.equal(c.pop(), 0x2a0);
  assert.equal(c.pop(), 0x210);
  assert.throws(() => c.pop(), /underflow/);
  for (let i = 0; i < STACK_DEPTH; i++) c.push(i);
  assert.throws(() => c.push(1), /overflow/);
});

test('advance and setPc wrap to 12 bits', () => {
  const c = new CpuState();
  c.advance(); assert.equal(c.pc, 0x202);
  c.advance(2); assert.equal(c.pc, 0x206);
  c.setPc(0x1fff); assert.equal(c.pc, 0xfff);
});
