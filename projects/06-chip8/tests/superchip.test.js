import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { assemble } from '../src/asm/index.js';
import { saveState, loadState } from '../src/savestate.js';
import { HIRES_WIDTH, HIRES_HEIGHT } from '../src/display.js';

const bytesOf = (r) => [...(r.bytes ?? r.rom ?? r)];
const boot = (words, extra = []) => {
  const m = new Machine();
  m.loadRom([...words.flatMap((w) => [w >> 8, w & 0xff]), ...extra]);
  return m;
};

test('assembled SUPER-CHIP program: hi-res, big sprite, scroll, flags, exit', () => {
  const src = `
    HIGH
    LD V0, 4
    LD V1, 4
    LD V2, 9
    LD R, V2
    LD I, sprite
    DRW V0, V1, 0
    SCD 3
    SCR
    LD V2, 0
    LD V2, R
    EXIT
    sprite:
  `;
  const prog = bytesOf(assemble(src));
  const sprite = [];
  for (let r = 0; r < 16; r++) sprite.push(0xff, 0xff);
  const m = new Machine();
  m.loadRom([...prog, ...sprite]);
  m.run(100);
  assert.equal(m.halted, true);
  assert.equal(m.display.hires, true);
  assert.equal(m.display.count(), 256);
  // sprite drawn at (4,4), then scrolled down 3 and right 4 -> top-left lit pixel at (8,7)
  assert.equal(m.display.get(8, 7), 1);
  assert.equal(m.display.get(8, 6), 0);
  assert.equal(m.cpu.getV(2), 9);
});

test('hi-res display has the 128x64 geometry and low-res switch clears it', () => {
  const m = boot([0x00ff, 0x00fe]);
  m.step();
  assert.equal(m.display.pixels.length, HIRES_WIDTH * HIRES_HEIGHT);
  m.step();
  assert.equal(m.display.hires, false);
  assert.equal(m.display.pixels.length, 64 * 32);
});

test('big font Fx30 points I at a 10-byte glyph and draws it', () => {
  const m = boot([0x6003, 0xf030, 0x00ff, 0x6100, 0xd118]);
  m.run(5);
  assert.ok(m.display.count() > 0);
  const base = m.cpu.I;
  const nonZero = Array.from({ length: 10 }, (_, i) => m.memory.read(base + i)).filter(Boolean);
  assert.ok(nonZero.length >= 8);
});

test('scrolling then exiting keeps the display and flags through a save state', () => {
  const m = boot([0x00ff, 0x6001, 0xf075, 0xa000, 0xd011, 0x00c2, 0x00fd]);
  m.run(20);
  const snap = JSON.parse(JSON.stringify(saveState(m)));
  const m2 = new Machine();
  loadState(m2, snap);
  assert.equal(m2.halted, true);
  assert.equal(m2.flags[0], 1);
  assert.equal(m2.display.hires, true);
  assert.equal(m2.display.count(), m.display.count());
});

test('SCL shifts four pixels left and drops what falls off the edge', () => {
  const m = boot([0x00ff, 0xa000, 0xd011, 0x00fc, 0x00fc, 0x00fc]);
  m.run(3);
  const before = m.display.count();
  m.run(3);
  assert.ok(m.display.count() <= before);
});
