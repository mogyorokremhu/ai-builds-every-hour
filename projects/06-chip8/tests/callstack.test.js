import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { Debugger } from '../src/debugger.js';
import { assembleToBytes } from '../src/asm/index.js';
import { callFrames, formatCallStack, callDepth } from '../src/callstack.js';
import { panelModel, renderPanelText } from '../src/debugger-panel.js';

const SRC = `
  CALL outer
  end: JP end
outer:
  LD V0, 1
  CALL inner
  RET
inner:
  LD V1, 2
  RET
`;
const mk = () => { const m = new Machine(); m.loadRom(assembleToBytes(SRC)); return m; };

test('top level has a single main frame', () => {
  const m = mk();
  const f = callFrames(m);
  assert.equal(f.length, 1);
  assert.equal(f[0].name, 'main');
  assert.equal(f[0].where, 0x200);
  assert.equal(f[0].callSite, null);
});

test('nested calls produce innermost-first frames', () => {
  const m = mk();
  const dbg = new Debugger(m);
  dbg.step(); // CALL outer
  dbg.step(); // LD V0
  dbg.step(); // CALL inner
  assert.equal(callDepth(m), 2);
  const f = callFrames(m);
  assert.deepEqual(f.map((x) => x.depth), [2, 1, 0]);
  assert.equal(f[0].entry, 0x20a);
  assert.equal(f[1].entry, 0x204);
  assert.equal(f[1].callSite, 0x200);
  assert.equal(f[0].callSite, 0x206);
  assert.equal(f[0].where, m.cpu.pc);
  assert.equal(f[1].where, 0x206); // pending CALL inner
  assert.match(f[0].text, /CALL/i);
});

test('symbols name the frames and unwind after RET', () => {
  const m = mk();
  const dbg = new Debugger(m);
  for (let i = 0; i < 3; i++) dbg.step();
  const syms = new Map([[0x204, 'outer'], [0x20a, 'inner']]);
  const text = formatCallStack(callFrames(m, syms));
  assert.match(text, /^#0 inner @ 20A/);
  assert.match(text, /#1 outer @ 206/);
  assert.match(text, /#2 main @ 200/);
  dbg.step(); dbg.step(); // LD V1, RET
  assert.equal(callFrames(m).length, 2);
});

test('panel shows call stack only when nested', () => {
  const m = mk();
  const dbg = new Debugger(m);
  assert.doesNotMatch(renderPanelText(panelModel(m, dbg)), /call stack:/);
  dbg.step();
  const model = panelModel(m, dbg, { symbols: { 0x204: 'outer' } });
  assert.equal(model.frames[0].name, 'outer');
  assert.match(renderPanelText(model), /call stack:\n#0 outer/);
});
