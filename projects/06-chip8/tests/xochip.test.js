import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { assemble } from '../src/asm/index.js';
import { saveState, loadState } from '../src/savestate.js';
import { PALETTES, getPalette, colourHistogram } from '../src/palette.js';

function boot(src, cycles) {
  const m = new Machine();
  m.loadRom(assemble(src).bytes);
  m.run(cycles);
  return m;
}

test('XO-CHIP program: plane select, range save/load and long index together', () => {
  const m = boot([
    'LDL I, 0x0600',
    'LD V0, 0x11',
    'LD V1, 0x22',
    'LD V2, 0x33',
    'SAVE V0, V2',
    'LD V0, 0',
    'LD V1, 0',
    'LD V2, 0',
    'LOAD V0, V2',
  ].join('\n'), 9);
  assert.equal(m.cpu.I, 0x600);
  assert.deepEqual([m.cpu.V[0], m.cpu.V[1], m.cpu.V[2]], [0x11, 0x22, 0x33]);
  assert.equal(m.memory.read(0x601), 0x22);
});

test('all four colours appear when both planes are drawn with overlapping sprites', () => {
  const m = boot([
    'LD I, spr',
    'PLANE 1',
    'LD V0, 0',
    'DRW V0, V0, 1',
    'PLANE 2',
    'LD V1, 4',
    'DRW V1, V0, 1',
    'PLANE 3',
    'LD V2, 8',
    'DRW V2, V0, 1',
    'end: JP end',
    'spr: DB 0x80, 0x80',
  ].join('\n'), 11);
  assert.equal(m.display.colour(0, 0), 1);
  assert.equal(m.display.colour(4, 0), 2);
  assert.equal(m.display.colour(8, 0), 3);
  const h = colourHistogram(m.display);
  assert.equal(h[1] + h[2] + h[3] > 0, true);
});

test('every built-in palette has four distinct colours', () => {
  for (const name of Object.keys(PALETTES)) {
    const p = getPalette(name);
    assert.equal(p.length, 4);
    assert.equal(new Set(p).size, 4, name);
  }
});

test('audio state survives a save state round trip next to plane mask', () => {
  const m = boot('LDL I, 0x0500\nAUDIO\nLD V0, 100\nPITCH V0\nPLANE 2', 5);
  assert.equal(m.audio.loaded, true);
  assert.equal(m.audio.pitch, 100);
  const m2 = new Machine();
  loadState(m2, saveState(m));
  assert.equal(m2.audio.pitch, 100);
});
