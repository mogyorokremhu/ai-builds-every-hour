import test from 'node:test';
import assert from 'node:assert/strict';
import { BENCH_SCENES, buildBenchWorld, runBench, runAllBenches, benchRows } from '../src/bench_scenes.js';

test('same seed gives the same final hash', () => {
  const a = runBench('rain', { count: 20, steps: 30 }), b = runBench('rain', { count: 20, steps: 30 });
  assert.equal(a.hash, b.hash);
});

test('different seeds differ', () => {
  const a = runBench('scatter', { count: 20, steps: 10, seed: 1 }), b = runBench('scatter', { count: 20, steps: 10, seed: 2 });
  assert.notEqual(a.hash, b.hash);
});

test('scene body counts and unknown scene', () => {
  for (const n of Object.keys(BENCH_SCENES)) assert.equal(buildBenchWorld(n, 15).bodies.length, 16);
  assert.throws(() => buildBenchWorld('nope'));
});

test('runAllBenches and rows use the injected clock', () => {
  let t = 0;
  const res = runAllBenches({ count: 5, steps: 3, now: () => (t += 2) });
  assert.equal(res.length, 3);
  assert.equal(res[0].ms, 2);
  assert.match(benchRows(res)[0], /hash=[0-9a-f]{8}/);
});
