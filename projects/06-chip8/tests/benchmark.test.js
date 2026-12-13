import { test } from 'node:test';
import assert from 'node:assert/strict';
import { benchmarkRom, median, formatIps, speedupOver } from '../src/benchmark.js';

// 1200: JP 0x200 — an endless loop on a single instruction.
const LOOP = new Uint8Array([0x12, 0x00]);
// 0xFFFF is not a valid opcode.
const BAD = new Uint8Array([0x60, 0x01, 0xff, 0xff]);

function fakeClock(stepMs) {
  let t = 0;
  return () => { const v = t; t += stepMs; return v; };
}

test('median handles odd, even and empty lists', () => {
  assert.equal(median([3, 1, 2]), 2);
  assert.equal(median([4, 1, 2, 3]), 2.5);
  assert.throws(() => median([]), RangeError);
});

test('deterministic clock gives exact IPS', () => {
  const r = benchmarkRom(LOOP, { cycles: 1000, rounds: 3, now: fakeClock(10) });
  assert.equal(r.samples.length, 3);
  for (const s of r.samples) { assert.equal(s.ran, 1000); assert.equal(s.ips, 100000); }
  assert.equal(r.median, 100000);
});

test('a ROM that crashes still reports executed instructions', () => {
  const r = benchmarkRom(BAD, { cycles: 50, rounds: 1, now: fakeClock(1) });
  assert.equal(r.samples[0].ran, 1);
});

test('real clock yields a positive finite rate', () => {
  const r = benchmarkRom(LOOP, { cycles: 5000, rounds: 2 });
  assert.ok(Number.isFinite(r.median) && r.median > 0);
  assert.ok(r.min <= r.median && r.median <= r.max);
});

test('argument validation', () => {
  assert.throws(() => benchmarkRom(LOOP, { cycles: 0 }), RangeError);
  assert.throws(() => benchmarkRom(LOOP, { rounds: 1.5 }), RangeError);
});

test('formatting and speedup', () => {
  assert.equal(formatIps(1234567), '1.23M');
  assert.equal(formatIps(845000), '845k');
  assert.equal(formatIps(950), '950');
  assert.equal(speedupOver(5000), 10);
});
