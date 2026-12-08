import test from 'node:test';
import assert from 'node:assert/strict';
import { RNG } from '../src/core/rng.js';
import { generateGalaxy, STAR_TYPES } from '../src/world/galaxy.js';

test('RNG is deterministic per seed', () => {
  const a = new RNG('abc'), b = new RNG('abc'), c = new RNG('abd');
  const sa = Array.from({ length: 20 }, () => a.next());
  assert.deepEqual(sa, Array.from({ length: 20 }, () => b.next()));
  assert.notDeepEqual(sa, Array.from({ length: 20 }, () => c.next()));
  assert.ok(sa.every((v) => v >= 0 && v < 1));
});

test('int stays in range and hits both ends', () => {
  const r = new RNG(7);
  const seen = new Set(Array.from({ length: 500 }, () => r.int(3, 6)));
  assert.deepEqual([...seen].sort(), [3, 4, 5, 6]);
});

test('weighted pick follows weights; shuffle is a permutation', () => {
  const r = new RNG(1);
  let a = 0;
  for (let i = 0; i < 4000; i++) if (r.weighted([['a', 9], ['b', 1]]) === 'a') a++;
  assert.ok(a > 3400 && a < 3800);
  assert.deepEqual(r.shuffle([1, 2, 3, 4, 5, 6]).sort(), [1, 2, 3, 4, 5, 6]);
});

test('gaussian has roughly the requested mean and sd', () => {
  const r = new RNG(5);
  const xs = Array.from({ length: 5000 }, () => r.gaussian(10, 2));
  const m = xs.reduce((a, b) => a + b) / xs.length;
  const sd = Math.sqrt(xs.reduce((a, b) => a + (b - m) ** 2, 0) / xs.length);
  assert.ok(Math.abs(m - 10) < 0.15 && Math.abs(sd - 2) < 0.15);
});

test('galaxy: same seed identical, 60-90 systems, unique names, valid fields', () => {
  const g = generateGalaxy('hello');
  assert.deepEqual(g, generateGalaxy('hello'));
  assert.ok(g.systems.length >= 60 && g.systems.length <= 90);
  assert.equal(new Set(g.systems.map((s) => s.name)).size, g.systems.length);
  const types = new Set(STAR_TYPES.map((t) => t.id));
  for (const s of g.systems) {
    assert.ok(types.has(s.star));
    assert.ok(s.x >= 0 && s.x <= g.width && s.y >= 0 && s.y <= g.height);
  }
});

test('galaxy: different seeds differ; many seeds keep names unique', () => {
  assert.notDeepEqual(generateGalaxy(1), generateGalaxy(2));
  for (let seed = 0; seed < 20; seed++) {
    const g = generateGalaxy(seed);
    assert.equal(new Set(g.systems.map((s) => s.name)).size, g.systems.length);
  }
});
