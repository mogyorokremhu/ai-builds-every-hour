import test from 'node:test';
import assert from 'node:assert/strict';
import { BROADPHASES, makeScene, diffPairs, benchmark, formatBench, findPairsTree } from '../src/broadphase_bench.js';
import { fatBox, createFatCache, refreshBody } from '../src/fatcache.js';
import { findPairsBrute } from '../src/broadphase_brute.js';

for (const seed of [1, 2, 3, 4, 5]) {
  test(`all broadphases agree with brute force (seed ${seed})`, () => {
    const bodies = makeScene(150, seed), ref = BROADPHASES.brute(bodies);
    assert.ok(ref.length > 0);
    for (const [name, fn] of Object.entries(BROADPHASES)) {
      const d = diffPairs(ref, fn(bodies));
      assert.ok(d.equal, `${name} differs: missing ${d.missing.slice(0, 3)} extra ${d.extra.slice(0, 3)}`);
    }
  });
}
test('agree after bodies move', () => {
  const bodies = makeScene(120, 9);
  for (const b of bodies) { b.xf.p.x += 1.5; b.xf.p.y -= 0.7; }
  const ref = findPairsBrute(bodies);
  for (const fn of Object.values(BROADPHASES)) assert.ok(diffPairs(ref, fn(bodies)).equal);
});
test('agree with fattened boxes', () => {
  const bodies = makeScene(100, 3), cache = createFatCache(0.2);
  for (const b of bodies) refreshBody(cache, b);
  const boxOf = (b) => fatBox(cache, b);
  const ref = findPairsBrute(bodies, boxOf), tree = findPairsTree(bodies, boxOf);
  assert.ok(diffPairs(ref, tree).equal);
});
test('diffPairs reports missing and extra', () => {
  const d = diffPairs([[1, 2], [3, 4]], [[3, 4], [5, 6]]);
  assert.deepEqual(d, { equal: false, missing: ['1:2'], extra: ['5:6'] });
});
test('makeScene is deterministic', () => {
  const a = makeScene(20, 7), b = makeScene(20, 7);
  assert.deepEqual(a.map((x) => x.xf.p), b.map((x) => x.xf.p));
});
test('benchmark uses injected clock and flags correctness', () => {
  let t = 0;
  const rows = benchmark(60, { reps: 2, now: () => (t += 1) });
  assert.equal(rows.length, 4);
  assert.ok(rows.every((r) => r.correct && r.ms === 1));
  assert.match(formatBench(rows), /brute/);
});
