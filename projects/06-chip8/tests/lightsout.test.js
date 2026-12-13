import test from 'node:test';
import assert from 'node:assert/strict';
import { assembleToBytes } from '../src/asm/index.js';
import { runRom } from '../src/rom-runner.js';
import { LIGHTS_SOURCE, lightsNeighbours } from '../src/homebrew/lightsout.js';
import { builtinNames, builtinRom } from '../src/rom-loader.js';

const rom = assembleToBytes(LIGHTS_SOURCE);
const boardAddr = 0x200 + rom.length - 16;
const board = (m) => Array.from({ length: 16 }, (_, i) => m.memory.read(boardAddr + i));

test('lights out assembles and is a built-in', () => {
  assert.ok(rom.length > 150 && rom.length < 500, `size ${rom.length}`);
  assert.ok(builtinNames().includes('lights out'));
  assert.deepEqual([...builtinRom('lights out').bytes], [...rom]);
});

test('neighbour helper: corner, edge and centre cells', () => {
  assert.deepEqual(lightsNeighbours(0).sort((a, b) => a - b), [0, 1, 4]);
  assert.deepEqual(lightsNeighbours(2).sort((a, b) => a - b), [1, 2, 3, 6]);
  assert.deepEqual(lightsNeighbours(5).sort((a, b) => a - b), [1, 4, 5, 6, 9]);
  assert.deepEqual(lightsNeighbours(15).sort((a, b) => a - b), [11, 14, 15]);
});

test('scrambled start: some lights on, ROM waits for a key', () => {
  const r = runRom(rom, { maxCycles: 20000, until: (m) => m.waitingForKey });
  assert.equal(r.reason, 'until');
  const b = board(r.machine);
  assert.ok(b.some((v) => v === 1));
  assert.ok(b.every((v) => v === 0 || v === 1));
});

test('pressing a key flips exactly its neighbourhood', () => {
  for (const key of [0, 6, 15]) {
    const r = runRom(rom, { maxCycles: 20000, until: (m) => m.waitingForKey });
    const m = r.machine;
    const before = board(m);
    m.keypad.press(key);
    for (let i = 0; i < 4000 && m.cpu.getV(0xa) === 0; i++) m.step();
    assert.equal(m.cpu.getV(0xa), 1, `key ${key} counted as a move`);
    const flipped = new Set(board(m).map((v, i) => (v !== before[i] ? i : -1)).filter((i) => i >= 0));
    assert.deepEqual([...flipped].sort((a, b) => a - b), lightsNeighbours(key).sort((a, b) => a - b));
  }
});

test('display agrees with the board: an unlit cell keeps its outline corner pixel', () => {
  const r = runRom(rom, { maxCycles: 20000, until: (m) => m.waitingForKey });
  const b = board(r.machine);
  b.forEach((v, i) => {
    const x = 12 + (i & 3) * 10, y = (i >> 2) * 8;
    assert.equal(r.machine.display.get(x, y), v === 0 ? 1 : 0, `cell ${i}`);
    assert.equal(r.machine.display.get(x + 1, y + 1), v === 1 ? 1 : 0, `cell ${i} inner`);
  });
});

test('solving the board wins: the move count shows and the ROM halts', () => {
  const r = runRom(rom, { maxCycles: 20000, until: (m) => m.waitingForKey });
  const m = r.machine;
  const b = board(m);
  let sol = null;
  for (let mask = 1; mask < 1 << 16 && !sol; mask++) {
    const t = b.slice();
    for (let k = 0; k < 16; k++) if (mask & (1 << k)) for (const c of lightsNeighbours(k)) t[c] ^= 1;
    if (t.every((v) => v === 0)) sol = mask;
  }
  assert.ok(sol, 'scrambled boards are solvable');
  let presses = 0;
  for (let k = 0; k < 16; k++) {
    if (!(sol & (1 << k))) continue;
    m.keypad.clear(); m.keypad.press(k);
    for (let i = 0; i < 4000 && m.cpu.getV(0xa) === presses; i++) m.step();
    presses++;
    m.keypad.clear();
    for (let i = 0; i < 200; i++) m.step();
  }
  for (let i = 0; i < 400; i++) m.step();
  assert.ok(board(m).every((v) => v === 0));
  assert.equal(m.cpu.getV(0xa), presses);
  assert.equal(m.cpu.getV(6), presses & 15);
});
