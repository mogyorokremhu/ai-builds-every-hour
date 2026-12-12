import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { Debugger, StopReason } from '../src/debugger.js';
import { assembleToBytes } from '../src/asm/index.js';

function setup(src) {
  const m = new Machine();
  m.loadRom(assembleToBytes(src));
  return { m, dbg: new Debugger(m) };
}

const PROG = `
  LD V0, 1
  LD V1, 2
  CALL sub
  LD V3, 9
end: JP end
sub: ADD V0, 5
  ADD V0, 5
  RET
`;

test('step executes one instruction and reports it', () => {
  const { m, dbg } = setup(PROG);
  const r = dbg.step();
  assert.equal(r.pc, 0x200);
  assert.equal(r.text, 'LD V0, 0x01');
  assert.equal(m.cpu.V[0], 1);
  assert.equal(m.cpu.pc, 0x202);
});

test('run stops at a breakpoint before executing it', () => {
  const { m, dbg } = setup(PROG);
  dbg.addBreakpoint(0x204);
  const r = dbg.run();
  assert.equal(r.reason, StopReason.BREAKPOINT);
  assert.equal(r.pc, 0x204);
  assert.equal(r.ran, 2);
  assert.equal(m.cpu.V[1], 2);
});

test('continue moves off the breakpoint it sits on', () => {
  const { m, dbg } = setup(PROG);
  dbg.addBreakpoint(0x200);
  dbg.addBreakpoint(0x208);
  const r = dbg.run();
  assert.equal(r.pc, 0x208);
});

test('conditional breakpoints and disabling', () => {
  const { m, dbg } = setup(PROG);
  dbg.addBreakpoint(0x20a, (mm) => mm.cpu.V[0] === 99);
  assert.equal(dbg.run(50).reason, StopReason.LIMIT);
  const { m: m2, dbg: d2 } = setup(PROG);
  d2.addBreakpoint(0x20a, (mm) => mm.cpu.V[0] === 1);
  assert.equal(d2.run(50).reason, StopReason.BREAKPOINT);
  const { dbg: d3 } = setup(PROG);
  d3.addBreakpoint(0x20a);
  d3.setEnabled(0x20a, false);
  assert.equal(d3.run(50).reason, StopReason.LIMIT);
});

test('toggle, remove, list and clear', () => {
  const { dbg } = setup(PROG);
  assert.equal(dbg.toggleBreakpoint(0x300), true);
  dbg.addBreakpoint(0x210);
  assert.deepEqual(dbg.listBreakpoints(), [0x210, 0x300]);
  assert.equal(dbg.toggleBreakpoint(0x300), false);
  assert.equal(dbg.removeBreakpoint(0x210), true);
  assert.equal(dbg.removeBreakpoint(0x210), false);
  dbg.addBreakpoint(1);
  dbg.clearBreakpoints();
  assert.deepEqual(dbg.listBreakpoints(), []);
});

test('stepOver runs a whole subroutine', () => {
  const { m, dbg } = setup(PROG);
  dbg.step(); dbg.step();
  const r = dbg.stepOver();
  assert.equal(r.text, 'CALL 0x20A');
  assert.equal(m.cpu.pc, 0x206);
  assert.equal(m.cpu.V[0], 11);
  assert.equal(m.cpu.sp, 0);
});

test('stepOver on a non-call is a plain step; a breakpoint inside interrupts it', () => {
  const { m, dbg } = setup(PROG);
  assert.equal(dbg.stepOver().text, 'LD V0, 0x01');
  dbg.step();
  dbg.addBreakpoint(0x20c);
  const r = dbg.stepOver();
  assert.equal(r.reason, StopReason.BREAKPOINT);
  assert.equal(m.cpu.pc, 0x20c);
});

test('run reports machine errors', () => {
  const m = new Machine();
  m.loadRom(Uint8Array.from([0x5f, 0xf1]));
  const r = new Debugger(m).run();
  assert.equal(r.reason, StopReason.ERROR);
  assert.ok(r.error);
});
