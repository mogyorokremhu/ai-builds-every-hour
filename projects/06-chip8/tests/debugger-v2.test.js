// Phase 15 integration tests: conditional breakpoints, watches, reverse stepping,
// call stack and debugger scripts working together on one program.
import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { Debugger } from '../src/debugger.js';
import { assembleToBytes } from '../src/asm/index.js';
import { WatchList } from '../src/watches.js';
import { callFrames, formatCallStack } from '../src/callstack.js';
import { runScript } from '../src/debug-script.js';

const SRC = `
  LD V0, 0
  LD V2, 0
loop:
  CALL bump
  SE V0, 6
  JP loop
done: JP done
bump:
  ADD V0, 1
  CALL inner
  RET
inner:
  ADD V2, 2
  RET
`;
const mk = () => {
  const m = new Machine();
  m.loadRom(assembleToBytes(SRC));
  return { m, d: new Debugger(m) };
};
const symbols = { loop: 0x204, bump: 0x20c, inner: 0x212 };

test('conditional breakpoint stops only when the condition holds', () => {
  const { m, d } = mk();
  d.addConditionalBreakpoint(0x20c, 'V0 == 3');
  const r = d.run(10000);
  assert.equal(r.reason, 'breakpoint');
  assert.equal(m.cpu.pc, 0x20c);
  assert.equal(m.cpu.V[0], 3);
  assert.equal(d.conditionOf(0x20c), 'V0 == 3');
});

test('invalid conditions are rejected up front', () => {
  const { d } = mk();
  assert.throws(() => d.addConditionalBreakpoint(0x204, 'V0 =='));
  assert.throws(() => d.addConditionalBreakpoint(0x204, 'BOGUS > 1'));
});

test('watches track changes across stops', () => {
  const { m, d } = mk();
  const w = new WatchList();
  w.add('V0 + V2', { format: 'dec' });
  w.evaluate(m, 0);
  for (let i = 0; i < 6; i++) d.step(); // LD, LD, CALL bump, ADD V0, CALL inner, ADD V2
  const [row] = w.evaluate(m, 1);
  assert.equal(row.changed, true);
  assert.equal(row.display, '3');
});

test('call stack shows nested frames with symbol names', () => {
  const { m, d } = mk();
  d.addBreakpoint(0x212);
  d.run(10000);
  const frames = callFrames(m, { 0x204: 'loop', 0x20c: 'bump', 0x212: 'inner' });
  assert.equal(frames.length, 3);
  assert.equal(frames[0].name, 'inner');
  assert.equal(frames[1].name, 'bump');
  assert.equal(frames[2].name, 'main');
  assert.match(formatCallStack(frames), /^#0 inner @ 212/);
});

test('stepping back restores registers and call depth', () => {
  const { m, d } = mk();
  d.enableReverse(64);
  d.addBreakpoint(0x212);
  d.run(10000);
  assert.equal(m.cpu.sp, 2);
  assert.equal(d.stepBack(3), 3);
  assert.equal(m.cpu.sp, 0);
  assert.equal(m.cpu.V[0], 0);
  d.step(); d.step(); d.step();
  assert.equal(m.cpu.pc, 0x212);
  assert.equal(m.cpu.V[0], 1);
});

test('stepBack requires enableReverse and cannot go past the journal', () => {
  const { d } = mk();
  assert.throws(() => d.stepBack(1), /reverse/);
  d.enableReverse(4);
  for (let i = 0; i < 10; i++) d.step();
  assert.equal(d.stepBack(100), 4);
});

test('reverse then run reaches the same final state (determinism)', () => {
  const a = mk(); const b = mk();
  a.d.enableReverse(256);
  for (let i = 0; i < 30; i++) a.d.step();
  a.d.stepBack(20);
  for (let i = 0; i < 20; i++) a.d.step();
  for (let i = 0; i < 30; i++) b.d.step();
  assert.deepEqual([...a.m.cpu.V], [...b.m.cpu.V]);
  assert.equal(a.m.cpu.pc, b.m.cpu.pc);
  assert.equal(a.m.cpu.sp, b.m.cpu.sp);
});

test('a script combines conditional break, watch, stack and back', () => {
  const { m, d } = mk();
  const script = `
    break inner if V0 == 2
    watch V2 dec
    run
    stack
    back 2
    print V0 dec
    regs
  `;
  const r = runScript(d, script, { symbols });
  assert.equal(r.error, null);
  const text = r.output.join('\n');
  assert.match(text, /breakpoint at 212 if V0 == 2/);
  assert.match(text, /stopped: breakpoint/);
  assert.match(text, /inner/);
  assert.equal(m.cpu.V[0], 1); // back 2 undid CALL inner and ADD V0
});

test('script errors report line numbers and keepGoing continues', () => {
  const { d } = mk();
  const r = runScript(d, 'step\nbreak nowhere\nstep', { symbols });
  assert.ok(r.error);
  assert.equal(r.error.line, 2);
  const r2 = runScript(mk().d, 'step\nbreak nowhere\nstep', { symbols, keepGoing: true });
  assert.ok(r2.executed >= 2);
});

test('breakpoint conditions and watches agree on memory reads', () => {
  const { m, d } = mk();
  m.memory.write(0x300, 7);
  m.cpu.I = 0x300;
  d.addConditionalBreakpoint(0x204, '[I] == 7');
  const w = new WatchList();
  w.add('[I]');
  assert.equal(w.evaluate(m, 0)[0].value, 7);
  assert.equal(d.run(100).reason, 'breakpoint');
});
