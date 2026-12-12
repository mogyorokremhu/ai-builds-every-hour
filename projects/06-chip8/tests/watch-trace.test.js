import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { Debugger, StopReason } from '../src/debugger.js';
import { parseTarget } from '../src/watchpoints.js';
import { TraceBuffer } from '../src/trace.js';
import { assembleToBytes } from '../src/asm/index.js';

function setup(src) {
  const m = new Machine();
  m.loadRom(assembleToBytes(src));
  return { m, dbg: new Debugger(m) };
}
const PROG = `
  LD V0, 1
  LD V1, 2
  ADD V0, 1
  LD I, 0x300
  LD V2, 7
  LD [I], V2
end: JP end
`;

test('parseTarget handles registers, specials and addresses', () => {
  assert.equal(parseTarget('v3').label, 'V3');
  assert.equal(parseTarget('i').name, 'I');
  assert.equal(parseTarget('0x300').addr, 0x300);
  assert.equal(parseTarget(512).kind, 'mem');
  assert.throws(() => parseTarget('banana'));
});

test('register watchpoint stops on change with from/to', () => {
  const { dbg } = setup(PROG);
  dbg.watch.add('V1');
  const r = dbg.run();
  assert.equal(r.reason, StopReason.WATCH);
  assert.deepEqual(r.changes, [{ label: 'V1', from: 0, to: 2 }]);
  assert.equal(r.ran, 2);
});

test('equals filter only reports the matching value', () => {
  const { dbg } = setup(PROG);
  dbg.watch.add('V0', 2);
  const r = dbg.run();
  assert.equal(r.reason, StopReason.WATCH);
  assert.equal(r.ran, 3);
});

test('memory watchpoint fires on store', () => {
  const { dbg, m } = setup(PROG);
  dbg.watch.add(0x300);
  const r = dbg.run();
  assert.equal(r.reason, StopReason.WATCH);
  assert.equal(m.memory.read(0x300), 2); // Fx55 stores V0..V2
  assert.equal(r.changes[0].label, '0x300');
});

test('disabled and removed watchpoints do not fire', () => {
  const { dbg } = setup(PROG);
  dbg.watch.add('V1');
  dbg.watch.setEnabled('V1', false);
  assert.equal(dbg.run(20).reason, StopReason.LIMIT);
  assert.equal(dbg.watch.remove('V1'), true);
  assert.deepEqual(dbg.watch.list(), []);
});

test('trace ring buffer keeps only the newest entries', () => {
  const { dbg } = setup(PROG);
  const t = dbg.enableTrace(3);
  dbg.run(10);
  assert.equal(t.count, 10);
  assert.equal(t.length, 3);
  const e = t.entries();
  assert.deepEqual(e.map((x) => x.n), [7, 8, 9]);
  assert.ok(t.format(1)[0].includes('JP'));
});

test('trace records before partial fill and via step()', () => {
  const { dbg } = setup(PROG);
  const t = dbg.enableTrace(8);
  dbg.step(); dbg.step();
  assert.equal(t.length, 2);
  assert.equal(t.entries()[0].text, 'LD V0, 0x01');
  assert.equal(t.entries()[1].V[0], 1);
  t.clear();
  assert.equal(t.length, 0);
  assert.throws(() => new TraceBuffer(dbg.machine, 0));
});

test('stepOver records trace of subroutine body', () => {
  const { dbg } = setup('CALL s\nend: JP end\ns: LD V0, 1\nRET');
  const t = dbg.enableTrace(10);
  dbg.stepOver();
  assert.equal(t.length, 3);
});
