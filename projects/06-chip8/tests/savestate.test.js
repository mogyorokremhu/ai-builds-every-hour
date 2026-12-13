import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { saveState, loadState, stringifyState, parseState, SAVE_VERSION } from '../src/savestate.js';

// V0 += 1; draw font glyph at (V0,0); loop; also set timers first.
const rom = [0x60, 0x00, 0xa0, 0x50, 0x61, 0x00, 0x62, 0x1e, 0xf2, 0x15, 0x70, 0x03, 0xd1, 0x15, 0x12, 0x0a];
const fresh = () => { const m = new Machine(); m.loadRom(rom); return m; };

test('round trip through JSON restores identical state', () => {
  const a = fresh();
  a.run(40);
  a.keypad.press(3); a.keypad.press(9);
  const text = stringifyState(a);
  const b = new Machine();
  loadState(b, parseState(text));
  assert.deepEqual(saveState(b), saveState(a));
  assert.equal(b.keypad.mask(), a.keypad.mask());
});

test('restored machine continues exactly like the original', () => {
  const a = fresh();
  a.run(25);
  const b = new Machine();
  loadState(b, saveState(a));
  a.run(60); b.run(60);
  assert.deepEqual(Array.from(b.display.pixels), Array.from(a.display.pixels));
  assert.deepEqual(saveState(b), saveState(a));
});

test('loading rewinds a machine that kept running', () => {
  const m = fresh();
  m.run(20);
  const snap = saveState(m);
  m.run(100);
  loadState(m, snap);
  assert.deepEqual(saveState(m), snap);
});

test('quirks and timers survive', () => {
  const a = fresh();
  a.setQuirks('superchip');
  a.timers.delay = 17; a.timers.sound = 5;
  const b = new Machine();
  loadState(b, saveState(a));
  assert.equal(b.timers.delay, 17);
  assert.equal(b.timers.sound, 5);
  assert.deepEqual(b.quirks, a.quirks);
});

test('malformed saves are rejected without touching the machine', () => {
  const m = fresh();
  m.run(5);
  const before = saveState(m);
  const good = saveState(m);
  for (const bad of [null, { ...good, version: 99 }, { ...good, memory: 'zz' }, { ...good, cpu: { ...good.cpu, pc: 5000 } }, { ...good, display: '00' }]) {
    assert.throws(() => loadState(m, bad), /save state/);
  }
  assert.deepEqual(saveState(m), before);
  assert.equal(good.version, SAVE_VERSION);
});
