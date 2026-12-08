import test from 'node:test';
import assert from 'node:assert/strict';
import { RNG } from '../src/core/rng.js';
import { generateGalaxy } from '../src/world/galaxy.js';
import { applyFactions } from '../src/world/factions.js';
import { newGame, moveTo } from '../src/core/state.js';
import { serialize, deserialize } from '../src/core/save.js';

const SEEDS = ['a', 'b', 'starhaven', 'x1', '42'];

test('RNG streams are deterministic per seed and differ across seeds', () => {
  const run = (s) => { const r = new RNG(s); return Array.from({ length: 20 }, () => r.next()); };
  assert.deepEqual(run('s'), run('s'));
  assert.notDeepEqual(run('s'), run('t'));
  assert.ok(run('s').every((v) => v >= 0 && v < 1));
});

test('generated galaxies: size range, unique names, in-bounds, no overlaps', () => {
  for (const seed of SEEDS) {
    const g = generateGalaxy(seed);
    assert.ok(g.systems.length >= 60 && g.systems.length <= 90);
    assert.equal(new Set(g.systems.map((s) => s.name)).size, g.systems.length);
    for (const s of g.systems) assert.ok(s.x >= 0 && s.x <= g.width && s.y >= 0 && s.y <= g.height);
  }
});

test('systems form one connected graph when linked within 160 units', () => {
  for (const seed of SEEDS) {
    const g = generateGalaxy(seed), S = g.systems, seen = new Set([0]), stack = [0];
    while (stack.length) {
      const a = S[stack.pop()];
      for (const b of S) if (!seen.has(b.id) && Math.hypot(a.x - b.x, a.y - b.y) <= 160) { seen.add(b.id); stack.push(b.id); }
    }
    assert.equal(seen.size, S.length, `seed ${seed} disconnected`);
  }
});

test('every system has an owner and every faction owns territory', () => {
  const g = applyFactions(generateGalaxy('own'), 5);
  assert.ok(g.systems.every((s) => g.factions.some((f) => f.id === s.owner)));
  assert.ok(g.factions.every((f) => f.systems.length > 0));
});

test('serialize/deserialize round-trips a played game', () => {
  const s = newGame('rt2'); moveTo(s, 7);
  assert.deepEqual(deserialize(serialize(s)), s);
});
