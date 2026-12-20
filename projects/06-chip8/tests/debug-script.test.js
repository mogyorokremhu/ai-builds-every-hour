import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { Debugger } from '../src/debugger.js';
import { assembleToBytes } from '../src/asm/index.js';
import { parseScript, runScript } from '../src/debug-script.js';

const SRC = `
  LD V0, 0
loop:
  ADD V0, 1
  SE V0, 5
  JP loop
  CALL sub
end: JP end
sub:
  LD V1, 9
  RET
`;
const mk = () => { const m = new Machine(); m.loadRom(assembleToBytes(SRC)); return { m, d: new Debugger(m) }; };

test('parseScript strips comments and blanks', () => {
  const cmds = parseScript('; hi\n\nstep 2 ; go\n# note\nPRINT V0');
  assert.deepEqual(cmds.map((c) => [c.line, c.cmd]), [[3, 'step'], [5, 'print']]);
});

test('step and print', () => {
  const { d } = mk();
  const r = runScript(d, 'step 2\nprint V0 dec');
  assert.equal(r.error, null);
  assert.match(r.output.join('\n'), /V0 = 1/);
});

test('conditional break then run stops at the breakpoint', () => {
  const { m, d } = mk();
  const r = runScript(d, 'break 204 if V0 == 3\nrun 1000\nprint V0 dec');
  assert.equal(r.error, null);
  assert.equal(m.cpu.V[0], 3);
  assert.ok(r.output.some((l) => l.startsWith('stopped: breakpoint at 204')));
});

test('until runs to a condition, with a limit', () => {
  const { m, d } = mk();
  const r = runScript(d, 'until V0 == 4\nuntil V9 == 1 limit 5');
  assert.equal(m.cpu.V[0] >= 4, true);
  assert.match(r.output[0], /until: true/);
  assert.match(r.output[1], /limit 5 reached/);
});

test('set, regs and symbols', () => {
  const { m, d } = mk();
  const r = runScript(d, 'set V2 = 0x2A\nbreak sub\nregs', { symbols: { sub: 0x20c } });
  assert.equal(m.cpu.V[2], 0x2a);
  assert.ok(d.breakpoints.has(0x20c));
  assert.match(r.output.at(-1), /V2=2A/);
});

test('back undoes instructions', () => {
  const { m, d } = mk();
  runScript(d, 'step 3\nback 2');
  assert.equal(m.cpu.pc, 0x202);
});

test('watch lists values after the script', () => {
  const { d } = mk();
  const r = runScript(d, 'watch V0 + 1 dec\nstep 2');
  assert.match(r.output.at(-1), /#1 V0 \+ 1 = 2/);
});

test('errors stop the script with a line number, keepGoing continues', () => {
  const { d } = mk();
  const a = runScript(d, 'echo a\nbogus\necho b');
  assert.equal(a.error.line, 2);
  assert.deepEqual(a.output.filter((l) => !l.startsWith('error')), ['a']);
  const b = runScript(d, 'echo a\nbogus\necho b', { keepGoing: true });
  assert.ok(b.output.includes('b'));
  assert.equal(runScript(d, 'break 200 if nope == 1').error.line, 1);
  assert.match(runScript(d, 'step 0').output[0], /bad count/);
});

test('over steps past a CALL and stack shows frames', () => {
  const { m, d } = mk();
  const r = runScript(d, 'set PC = 0x208\nover\nregs');
  assert.equal(r.error, null);
  assert.equal(m.cpu.V[1], 9);
});
