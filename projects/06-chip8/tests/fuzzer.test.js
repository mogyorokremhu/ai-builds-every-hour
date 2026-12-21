import test from 'node:test';
import assert from 'node:assert/strict';
import { mulberry32, randomProgram, checkInvariants, fuzz, shrink, formatFuzzReport } from '../src/fuzzer.js';
import { Machine } from '../src/machine.js';

test('prng is deterministic and in [0,1)', () => {
  const a = mulberry32(5), b = mulberry32(5);
  for (let i = 0; i < 20; i++) { const x = a(); assert.equal(x, b()); assert.ok(x >= 0 && x < 1); }
});

test('randomProgram has the requested size and is reproducible', () => {
  const p = randomProgram(mulberry32(9), 10);
  assert.equal(p.length, 20);
  assert.deepEqual(p, randomProgram(mulberry32(9), 10));
});

test('checkInvariants flags a corrupted machine', () => {
  const m = new Machine();
  assert.deepEqual(checkInvariants(m), []);
  m.cpu.I = 0x2000;
  assert.deepEqual(checkInvariants(m), ['I=8192']);
});

test('fuzzing 300 random programs finds no crashes or violations', () => {
  const r = fuzz({ runs: 300, seed: 100 });
  assert.equal(r.runs, 300);
  assert.deepEqual(r.crashes, []);
  assert.deepEqual(r.violations, []);
  assert.ok(r.stackFaults > 0);
  assert.match(formatFuzzReport(r), /^fuzz: 300 runs/);
});

test('shrink drops trailing words while the predicate holds', () => {
  const rom = Uint8Array.from({ length: 10 }, (_, i) => i);
  assert.equal(shrink(rom, (r) => r.length >= 4).length, 4);
});
