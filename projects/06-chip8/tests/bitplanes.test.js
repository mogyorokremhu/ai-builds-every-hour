import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { decode } from '../src/decoder.js';
import { disasmOp } from '../src/disasm.js';
import { assemble } from '../src/asm/index.js';
import { saveState, loadState } from '../src/savestate.js';

test('Fn01 decodes, disassembles and assembles', () => {
  assert.equal(decode(0xf201).name, 'PLANE');
  assert.equal(disasmOp(0xf301), 'PLANE 3');
  assert.deepEqual([...assemble('PLANE 2').bytes].slice(0, 2), [0xf2, 0x01]);
});

test('default mask draws on plane 0 only', () => {
  const m = new Machine();
  m.loadRom([0xa2, 0x04, 0xd0, 0x01, 0x80]);
  m.run(2);
  assert.equal(m.display.colour(0, 0), 1);
  assert.equal(m.display.planes[1].some(Boolean), false);
});

test('PLANE 2 draws on plane 1 and PLANE 3 reads two sprites in sequence', () => {
  const m = new Machine();
  // PLANE 2; I=0x20E; DRW V0,V0,1; PLANE 3; I=0x20E; V1=8; DRW V1,V0,1
  m.loadRom([0xf2, 0x01, 0xa2, 0x0e, 0xd0, 0x01, 0xf3, 0x01, 0xa2, 0x0e, 0x61, 8, 0xd1, 0x01, 0x80, 0xc0]);
  m.run(3);
  assert.equal(m.display.colour(0, 0), 2);
  m.run(4);
  // bytes at 0x20E: 0x80 (plane 0), 0xC0 (plane 1)
  assert.equal(m.display.colour(8, 0), 1 | 2);
  assert.equal(m.display.colour(9, 0), 2);
});

test('collision is reported per selected plane and CLS clears only selected planes', () => {
  const m = new Machine();
  m.loadRom([0xf3, 0x01, 0xa2, 0x0a, 0xd0, 0x01, 0xd0, 0x01, 0xff, 0xff, 0x80, 0x80]);
  m.run(3);
  assert.equal(m.cpu.V[0xf], 0);
  m.display.setPlane(2);
  m.display.clear();
  assert.equal(m.display.colour(0, 0), 1);
});

test('plane mask survives save states', () => {
  const m = new Machine();
  m.display.setPlane(2);
  m.display.planes[1][5] = 1;
  const s = JSON.parse(JSON.stringify(saveState(m)));
  const m2 = new Machine();
  loadState(m2, s);
  assert.equal(m2.display.plane, 2);
  assert.equal(m2.display.planes[1][5], 1);
});
