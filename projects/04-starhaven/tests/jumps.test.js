import test from 'node:test';
import assert from 'node:assert/strict';
import { generateGalaxy } from '../src/world/galaxy.js';
import { buildJumpGraph, jumpsFrom, edgeBetween, isConnected, fuelCost, jumpDays } from '../src/world/jumps.js';
import { planRoute, firstUnaffordableLeg } from '../src/world/routes.js';

const SEEDS = ['a', 'b', 'starhaven', 'x1', '42'];

test('jump graph is connected, symmetric and deterministic', () => {
  for (const s of SEEDS) {
    const g = generateGalaxy(s);
    const a = buildJumpGraph(g), b = buildJumpGraph(g);
    assert.ok(isConnected(a));
    assert.deepEqual(a.edges, b.edges);
    for (const e of a.edges) {
      assert.equal(edgeBetween(a, e.a, e.b).fuel, edgeBetween(a, e.b, e.a).fuel);
      assert.ok(e.fuel >= 1 && e.days >= 1 && e.distance > 0);
    }
  }
});
test('every system has at least one jump; filter by fuel works', () => {
  const g = generateGalaxy('a'); const gr = buildJumpGraph(g);
  for (const s of g.systems) assert.ok(jumpsFrom(gr, s.id).length >= 1);
  assert.equal(jumpsFrom(gr, 0, 0).length, 0);
});
test('cost helpers scale with distance', () => {
  assert.ok(fuelCost(120) > fuelCost(60));
  assert.equal(fuelCost(1), 1);
  assert.ok(jumpDays(100) >= jumpDays(30));
});
test('Dijkstra is optimal: matches Bellman-Ford on fuel and time', () => {
  const g = generateGalaxy('starhaven'); const gr = buildJumpGraph(g);
  const n = g.systems.length;
  for (const [mode, key] of [['fuel', 'fuel'], ['time', 'days']]) {
    const d = Array(n).fill(Infinity); d[0] = 0;
    for (let i = 0; i < n; i++) for (const e of gr.edges) {
      d[e.a] = Math.min(d[e.a], d[e.b] + e[key]);
      d[e.b] = Math.min(d[e.b], d[e.a] + e[key]);
    }
    for (let t = 0; t < n; t += 7) assert.equal(planRoute(gr, 0, t, mode)[key], d[t]);
  }
});
test('route accounting and edge cases', () => {
  const gr = buildJumpGraph(generateGalaxy('b'));
  const r = planRoute(gr, 0, 10);
  assert.equal(r.path[0], 0); assert.equal(r.path.at(-1), 10); assert.equal(r.jumps, r.path.length - 1);
  let f = 0; for (let i = 0; i < r.jumps; i++) f += edgeBetween(gr, r.path[i], r.path[i + 1]).fuel;
  assert.equal(f, r.fuel);
  assert.deepEqual(planRoute(gr, 3, 3).path, [3]);
  assert.equal(planRoute(gr, 0, 9999), null);
  assert.throws(() => planRoute(gr, 0, 1, 'x'));
  assert.equal(firstUnaffordableLeg(gr, r, r.fuel), -1);
  assert.ok(firstUnaffordableLeg(gr, r, 0) === 0);
});
