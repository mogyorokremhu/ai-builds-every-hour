import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { Debugger, StopReason } from '../src/debugger.js';
import { assembleToBytes } from '../src/asm/index.js';
import { parse, evaluateExpr, compileCondition, tokenize, ExprError } from '../src/debugger-expr.js';

const mk = (src = 'end: JP end') => { const m = new Machine(); m.loadRom(assembleToBytes(src)); return m; };

test('tokenizer reads numbers, names and operators', () => {
  assert.deepEqual(tokenize('V1 >= 0x1F').map((t) => t.v), ['V1', '>=', 31]);
  assert.equal(tokenize('$ff')[0].v, 255);
  assert.equal(tokenize('0b101')[0].v, 5);
  assert.throws(() => tokenize('V1 @ 2'), ExprError);
});

test('arithmetic, precedence and parentheses', () => {
  const m = mk();
  assert.equal(evaluateExpr('1 + 2 * 3', m), 7);
  assert.equal(evaluateExpr('(1 + 2) * 3', m), 9);
  assert.equal(evaluateExpr('1 << 4 | 3', m), 19);
  assert.equal(evaluateExpr('10 / 0', m), 0);
  assert.equal(evaluateExpr('-3 + 5', m), 2);
  assert.equal(evaluateExpr('!0 && !(1 == 2)', m), 1);
});

test('registers, timers and memory reads', () => {
  const m = mk();
  m.cpu.V[3] = 0x42; m.cpu.V[15] = 1; m.cpu.I = 0x300; m.timers.delay = 9; m.timers.sound = 2;
  m.memory.write(0x300, 0x7);
  assert.equal(evaluateExpr('v3', m), 0x42);
  assert.equal(evaluateExpr('VF + I', m), 0x301);
  assert.equal(evaluateExpr('PC', m), 0x200);
  assert.equal(evaluateExpr('DT * 10 + ST', m), 92);
  assert.equal(evaluateExpr('[I]', m), 7);
  assert.equal(evaluateExpr('mem[0x300 + 0] == 7', m), 1);
});

test('syntax and name errors are reported at compile time', () => {
  assert.throws(() => compileCondition(''), /empty/);
  assert.throws(() => compileCondition('V1 =='), /end of expression/);
  assert.throws(() => compileCondition('(V1'), /expected '\)'/);
  assert.throws(() => compileCondition('FOO > 1'), /unknown name/);
  assert.throws(() => parse('1 2'), /unexpected/);
});

test('conditional breakpoint stops only when the expression holds', () => {
  const m = mk(`
    LD V0, 0
  loop: ADD V0, 1
    SE V0, 5
    JP loop
  done: JP done
  `);
  const dbg = new Debugger(m);
  dbg.addConditionalBreakpoint(0x202, 'V0 == 3');
  assert.equal(dbg.conditionOf(0x202), 'V0 == 3');
  const r = dbg.run(1000);
  assert.equal(r.reason, StopReason.BREAKPOINT);
  assert.equal(m.cpu.pc, 0x202);
  assert.equal(m.cpu.V[0], 3); // stopped at SE after the third ADD
});

test('never-true condition runs to the limit; conditionOf is null when unconditional', () => {
  const m = mk('loop: ADD V0, 1\n JP loop');
  const dbg = new Debugger(m);
  dbg.addConditionalBreakpoint(0x200, 'V1 == 99');
  assert.equal(dbg.run(50).reason, StopReason.LIMIT);
  dbg.addBreakpoint(0x202);
  assert.equal(dbg.conditionOf(0x202), null);
  assert.equal(dbg.conditionOf(0x300), null);
});
