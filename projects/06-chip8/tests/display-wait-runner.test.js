import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { runRom } from '../src/rom-runner.js';
import { TICK_MS } from '../src/timers.js';
import { PRESETS } from '../src/quirks.js';

const bytes = (words) => words.flatMap((w) => [w >> 8, w & 0xff]);

test('displayWait is on only in the cosmac preset', () => {
  assert.equal(PRESETS.cosmac.displayWait, true);
  for (const n of ['default', 'superchip', 'modern']) assert.equal(PRESETS[n].displayWait, false);
});

test('Dxyn stalls until a vblank tick under displayWait', () => {
  const m = new Machine({ quirks: 'cosmac' });
  m.loadRom(bytes([0xa000, 0xd011])); // I = font glyph 0 area, draw 1 row
  m.step();
  m.step();
  assert.equal(m.cpu.pc, 0x202); // stalled: pc rewound onto the Dxyn
  assert.equal(m.display.pixels?.some?.((p) => p) ?? false, false);
  m.advanceTime(TICK_MS);
  m.step();
  assert.equal(m.cpu.pc, 0x204);
  assert.equal(m.vblank, false); // consumed
});

test('without displayWait Dxyn draws immediately', () => {
  const m = new Machine();
  m.loadRom(bytes([0xa000, 0xd011]));
  m.step();
  m.step();
  assert.equal(m.cpu.pc, 0x204);
});

test('runRom halts on a jump-to-self loop', () => {
  const r = runRom(bytes([0x6005, 0x1202]));
  assert.equal(r.reason, 'halt');
  assert.equal(r.machine.cpu.getV(0), 5);
});

test('runRom limit, until and error reasons', () => {
  assert.equal(runRom(bytes([0x7001, 0x1200]), { maxCycles: 50 }).reason, 'limit');
  const u = runRom(bytes([0x7001, 0x1200]), { until: (m) => m.cpu.getV(0) >= 3 });
  assert.equal(u.reason, 'until');
  const e = runRom(bytes([0x0000]));
  assert.equal(e.reason, 'error');
  assert.match(e.error.message, /unknown opcode/);
});

test('runRom caps cosmac draws at one per frame and feeds keys', () => {
  // loop: draw, V1++, jump back. 60 frames of 12 cycles -> about 60 draws.
  const rom = bytes([0xa000, 0xd011, 0x7101, 0x1202]);
  const r = runRom(rom, { quirks: 'cosmac', maxCycles: 12 * 30 });
  assert.ok(r.machine.cpu.getV(1) <= 31 && r.machine.cpu.getV(1) >= 28, `V1=${r.machine.cpu.getV(1)}`);
  const k = runRom(bytes([0xe09e, 0x1200, 0x6107, 0x1206]).concat([]), { keys: { 0: [0] }, maxCycles: 100 });
  assert.equal(k.machine.keypad.keys[0], true);
});
