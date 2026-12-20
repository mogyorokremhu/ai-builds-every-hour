import test from 'node:test';
import assert from 'node:assert/strict';
import { assembleToBytes } from '../src/asm/index.js';
import { buildCfg } from '../src/analysis/cfg.js';
import { inferLabels, disassembleWithLabels } from '../src/analysis/labels.js';

const src = `
start: LD V0, 0
top: ADD V0, 1
  CALL sub
  SE V0, 9
  JP top
  LD I, sprite
  DRW V0, V0, 1
  JP done
done: JP done
sub: RET
sprite: db 0xF0, 0x90
`;
const bytes = assembleToBytes(src);
const cfg = buildCfg(bytes);

test('kinds are inferred', () => {
  const l = inferLabels(cfg);
  assert.equal(l.get(0x200).name, 'main');
  assert.equal(l.get(0x202).kind, 'loop');
  assert.equal(l.get(0x202).name, 'loop_202');
  assert.equal(l.get(0x212).kind, 'call');
  assert.equal(l.get(0x214).kind, 'data');
  assert.equal(l.get(0x210).kind, 'loop');
});

test('forward targets are plain jump labels, refs recorded', () => {
  const l = inferLabels(cfg);
  assert.equal(l.get(0x20a).name, 'L_20A');
  assert.deepEqual(l.get(0x212).refs, [0x204]);
});

test('labelled disassembly uses names and reassembles identically', () => {
  const text = disassembleWithLabels(bytes);
  assert.match(text, /^main:/m);
  assert.match(text, /CALL sub_212/);
  assert.match(text, /LD I, data_214/);
  assert.match(text, /JP loop_202/);
  assert.deepEqual([...assembleToBytes(text)], [...bytes]);
});
