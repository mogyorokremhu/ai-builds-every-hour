import test from 'node:test';
import assert from 'node:assert/strict';
import { assembleToBytes } from '../src/asm/index.js';
import { buildCfg, formatCfg, toDot, unreachedRanges } from '../src/analysis/cfg.js';

const prog = `
start: LD V0, 1
  CALL sub
  SE V0, 5
  JP start
  EXIT
sub: ADD V0, 1
  RET
junk: dw 0xFFFF
`;
const bytes = assembleToBytes(prog);
const cfg = buildCfg(bytes);

test('blocks split at calls, skips and jumps', () => {
  assert.deepEqual([...cfg.blocks.keys()], [0x200, 0x204, 0x206, 0x208, 0x20a]);
  const b = cfg.blocks.get(0x204);
  assert.deepEqual(b.succ.map((s) => s.kind), ['noskip', 'skip']);
  assert.equal(b.succ[1].to, 0x208);
});

test('call edge and return site', () => {
  const b = cfg.blocks.get(0x200);
  assert.deepEqual(b.succ, [{ to: 0x20a, kind: 'call' }, { to: 0x204, kind: 'ret-site' }]);
  assert.ok(cfg.blocks.get(0x20a).terminal);
});

test('functions are grouped by call targets', () => {
  assert.deepEqual([...cfg.functions.keys()], [0x200, 0x20a]);
  assert.deepEqual(cfg.functions.get(0x20a), [0x20a]);
  assert.equal(cfg.blocks.get(0x20a).addrs.length, 2);
  assert.ok(cfg.functions.get(0x200).includes(0x208));
});

test('unreached data is reported', () => {
  assert.deepEqual(unreachedRanges(cfg), [[0x20e, 0x210]]);
});

test('JP V0 is marked indirect and long loads span 4 bytes', () => {
  const c = buildCfg(assembleToBytes('LDL I, 0x1234\nJP V0, 0x300\n'));
  assert.deepEqual(c.indirect, [0x204]);
  assert.equal(c.instructions.get(0x200).len, 4);
});

test('text and dot output', () => {
  const t = formatCfg(cfg, bytes);
  assert.match(t, /block 0x200-0x204  \(function\)/);
  assert.match(t, /call→0x20A/);
  const d = toDot(cfg);
  assert.match(d, /b512 -> b522 \[label="call"\]/);
});
