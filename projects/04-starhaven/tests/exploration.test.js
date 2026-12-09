import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame, moveTo } from '../src/core/state.js';
import { buildJumpGraph } from '../src/world/jumps.js';
import { ensureShip } from '../src/ship/overview.js';
import { serialize, deserialize } from '../src/core/save.js';
import {
  chartSurroundings, knowledge, fogMap, scanSystem, canScan, discoveryFor, visibleInfo, withinHops, exploredFraction, chartRadius,
} from '../src/world/exploration.js';

function setup(seed = 'fog1') {
  const state = newGame(seed);
  ensureShip(state.player);
  return { state, graph: buildJumpGraph(state.galaxy) };
}

test('charting reveals only the neighbourhood', () => {
  const { state, graph } = setup();
  const fresh = chartSurroundings(state, graph);
  const expected = withinHops(graph, state.player.location, chartRadius(state.player.ship));
  assert.deepEqual(new Set(fresh), expected);
  assert.ok(fresh.length < state.galaxy.systems.length);
  assert.equal(chartSurroundings(state, graph).length, 0);
  const far = state.galaxy.systems.find((s) => !expected.has(s.id));
  assert.equal(knowledge(state.player, far.id), 0);
  assert.equal(visibleInfo(state, far.id).name, '???');
});

test('scanner modules widen the chart radius', () => {
  const { state, graph } = setup();
  const base = chartSurroundings(state, graph).length;
  const s2 = setup().state;
  s2.player.ship.modules.push('deep-scanner');
  assert.ok(chartSurroundings(s2, graph).length > base);
});

test('scanning costs fuel, upgrades knowledge and is deterministic', () => {
  const { state, graph } = setup();
  chartSurroundings(state, graph);
  const target = [...withinHops(graph, state.player.location, 1)].find((id) => id !== state.player.location);
  const fuel = state.player.ship.fuel, credits = state.player.credits;
  const r = scanSystem(state, target);
  assert.ok(r.ok);
  assert.equal(state.player.ship.fuel, fuel - 1);
  assert.equal(knowledge(state.player, target), 2);
  assert.equal(r.discovery ? state.player.credits - credits : 0, r.discovery?.credits ?? 0);
  assert.deepEqual(discoveryFor(state, target), discoveryFor(setup().state, target));
  assert.equal(scanSystem(state, target).reason, 'already known');
  assert.ok('planets' in visibleInfo(state, target));
});

test('cannot scan hidden systems or without fuel', () => {
  const { state, graph } = setup();
  chartSurroundings(state, graph);
  const hidden = state.galaxy.systems.find((s) => knowledge(state.player, s.id) === 0);
  assert.equal(canScan(state, hidden.id).reason, 'not charted');
  const near = [...withinHops(graph, state.player.location, 1)].find((id) => id !== state.player.location);
  state.player.ship.fuel = 0;
  assert.equal(canScan(state, near).reason, 'no fuel');
});

test('visiting gives level 3 and fog persists through save/load', () => {
  const { state, graph } = setup('fog2');
  chartSurroundings(state, graph);
  const near = [...withinHops(graph, state.player.location, 1)].find((id) => id !== state.player.location);
  scanSystem(state, near);
  moveTo(state, near);
  assert.equal(knowledge(state.player, near), 3);
  const loaded = deserialize(serialize(state));
  assert.deepEqual([...fogMap(loaded)], [...fogMap(state)]);
  assert.deepEqual(loaded.player.scanned, state.player.scanned);
  const f = exploredFraction(state);
  assert.ok(f.charted > 0 && f.charted <= 1 && f.known <= f.charted);
});

test('discovery rates are sane across systems', () => {
  const { state } = setup('fog3');
  const found = state.galaxy.systems.filter((s) => discoveryFor(state, s.id)).length;
  assert.ok(found > 0 && found < state.galaxy.systems.length);
});
