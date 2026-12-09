import test from 'node:test';
import assert from 'node:assert/strict';
import { generateGalaxy } from '../src/world/galaxy.js';
import { buildJumpGraph, edgeBetween } from '../src/world/jumps.js';
import { planRoute, firstUnaffordableLeg } from '../src/world/routes.js';
import { RNG } from '../src/core/rng.js';
import { ENCOUNTERS, encounterChance, rollEncounter } from '../src/world/encounters.js';

const g = generateGalaxy('starhaven');
const graph = buildJumpGraph(g);
const ids = g.systems.map((s) => s.id);

// Reference Bellman-Ford to check Dijkstra optimality independently.
function bellman(from, key) {
  const d = new Map(ids.map((i) => [i, Infinity]));
  d.set(from, 0);
  for (let n = 0; n < ids.length; n++) {
    let changed = false;
    for (const e of graph.edges) {
      for (const [a, b] of [[e.a, e.b], [e.b, e.a]]) {
        if (d.get(a) + e[key] < d.get(b)) { d.set(b, d.get(a) + e[key]); changed = true; }
      }
    }
    if (!changed) break;
  }
  return d;
}

test('fuel and time routes are optimal versus Bellman-Ford', () => {
  for (const from of ids.slice(0, 6)) {
    const fuel = bellman(from, 'fuel'), days = bellman(from, 'days');
    for (const to of ids.filter((_, i) => i % 7 === 0)) {
      assert.equal(planRoute(graph, from, to, 'fuel').fuel, fuel.get(to));
      assert.equal(planRoute(graph, from, to, 'time').days, days.get(to));
    }
  }
});

test('route totals equal the sum of its legs and paths are valid', () => {
  for (const to of ids.filter((_, i) => i % 5 === 0)) {
    const r = planRoute(graph, ids[0], to, 'fuel');
    let fuel = 0, days = 0;
    for (let i = 0; i < r.path.length - 1; i++) {
      const e = edgeBetween(graph, r.path[i], r.path[i + 1]);
      assert.ok(e, 'consecutive systems are linked');
      fuel += e.fuel; days += e.days;
    }
    assert.equal(r.fuel, fuel);
    assert.equal(r.days, days);
    assert.equal(r.jumps, r.path.length - 1);
  }
  assert.deepEqual(planRoute(graph, ids[0], ids[0]).path, [ids[0]]);
  assert.equal(planRoute(graph, ids[0], 99999), null);
  assert.throws(() => planRoute(graph, ids[0], ids[1], 'warp'));
});

test('fuel accounting: unaffordable leg index matches cumulative cost', () => {
  const to = ids.find((i) => planRoute(graph, ids[0], i, 'fuel').jumps >= 3);
  const r = planRoute(graph, ids[0], to, 'fuel');
  assert.equal(firstUnaffordableLeg(graph, r, r.fuel), -1);
  assert.ok(firstUnaffordableLeg(graph, r, r.fuel - 1) >= 0);
  assert.equal(firstUnaffordableLeg(graph, r, 0), 0);
  const leg = edgeBetween(graph, r.path[0], r.path[1]).fuel;
  const idx = firstUnaffordableLeg(graph, r, leg);
  assert.ok(idx >= 1 || r.jumps === 1);
});

test('encounter chance rises with days and is capped', () => {
  assert.equal(encounterChance(0), 0);
  assert.ok(encounterChance(2) > encounterChance(1));
  assert.equal(encounterChance(100), 0.6);
});

test('encounter frequency matches the chance (statistical)', () => {
  const state = { player: { ship: { fuel: 50 } } };
  const rng = new RNG('freq');
  const N = 6000;
  let hits = 0;
  for (let i = 0; i < N; i++) if (rollEncounter(state, 3, rng)) hits++;
  const p = encounterChance(3), sd = Math.sqrt(p * (1 - p) / N);
  assert.ok(Math.abs(hits / N - p) < 5 * sd, `got ${hits / N}, want ${p}`);
});

test('encounter mix follows weights and respects fuel conditions', () => {
  const rich = { player: { ship: { fuel: 50 } } }, dry = { player: { ship: { fuel: 0 } } };
  const rng = new RNG('mix');
  const counts = {};
  for (let i = 0; i < 8000; i++) {
    const id = rollEncounter(rich, 100, rng);
    counts[id] = (counts[id] || 0) + 1;
  }
  const total = ENCOUNTERS.reduce((a, e) => a + e.weight, 0);
  const n = ENCOUNTERS.reduce((a, e) => a + (counts[e.id] || 0), 0);
  for (const e of ENCOUNTERS) {
    assert.ok(Math.abs(counts[e.id] / n - e.weight / total) < 0.03, e.id);
  }
  for (let i = 0; i < 500; i++) assert.notEqual(rollEncounter(dry, 100, rng), 'distress');
});

test('rollEncounter is deterministic for a given seed', () => {
  const state = { player: { ship: { fuel: 10 } } };
  const run = () => { const r = new RNG('det'); return Array.from({ length: 50 }, () => rollEncounter(state, 4, r)); };
  assert.deepEqual(run(), run());
});
