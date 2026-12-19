import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { decode } from '../src/decoder.js';
import { disasmOp } from '../src/disasm.js';
import { assemble } from '../src/asm/index.js';
import { saveState, loadState } from '../src/savestate.js';

test('decoder and disassembler know Fx75 / Fx85', () => {
  assert.equal(decode(0xf375).name, 'LD_FLAGS_STORE');
  assert.equal(decode(0xf385).name, 'LD_FLAGS_LOAD');
  assert.equal(disasmOp(0xf375), 'LD R, V3');
  assert.equal(disasmOp(0xf385), 'LD V3, R');
});

test('assembler encodes LD R, Vx and LD Vx, R', () => {
  const { bytes } = assemble('LD R, V3\nLD V5, R');
  assert.deepEqual([...bytes].slice(0, 4), [0xf3, 0x75, 0xf5, 0x85]);
});

test('flags store V0..Vx, load them back, and leave higher registers alone', () => {
  const m = new Machine();
  // V0=1 V1=2 V2=3, F175 (store V0,V1), V0=9 V1=9 V2=9, F285 (load V0..V2)
  m.loadRom([0x60, 1, 0x61, 2, 0x62, 3, 0xf1, 0x75, 0x60, 9, 0x61, 9, 0x62, 9, 0xf2, 0x85]);
  m.run(8);
  assert.deepEqual([...m.cpu.V.slice(0, 3)], [1, 2, 0]);
  assert.deepEqual([...m.flags.slice(0, 3)], [1, 2, 0]);
});

test('flags survive reset and save states', () => {
  const m = new Machine();
  m.loadRom([0x60, 7, 0xf0, 0x75]);
  m.run(2);
  const s = JSON.parse(JSON.stringify(saveState(m)));
  m.reset();
  assert.equal(m.flags[0], 7);
  assert.equal(m.cpu.V[0], 0);
  const m2 = new Machine();
  loadState(m2, s);
  assert.equal(m2.flags[0], 7);
});
