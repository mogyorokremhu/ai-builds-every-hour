import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { RNG } from '../src/core/rng.js';
import { ENCOUNTERS, getEncounter, rollEncounter, encounterChance, resolveChoice, canChoose } from '../src/world/encounters.js';

const fresh = () => { const s = newGame('enc'); s.player.ship = { fuel: 10, hold: {} }; return s; };

test('data is well formed', () => {
  const ids = new Set();
  for (const e of ENCOUNTERS) {
    assert.ok(!ids.has(e.id)); ids.add(e.id);
    assert.ok(e.choices.length >= 2);
    for (const c of e.choices) assert.ok(c.outcomes.length > 0 && c.outcomes.every((o) => o.weight > 0));
  }
});
test('chance grows with days and is capped', () => {
  assert.equal(encounterChance(0), 0);
  assert.ok(encounterChance(2) > encounterChance(1));
  assert.equal(encounterChance(99), 0.6);
});
test('roll frequency matches chance', () => {
  const s = fresh(); const rng = new RNG('freq'); let hits = 0; const N = 4000;
  for (let i = 0; i < N; i++) if (rollEncounter(s, 2, rng)) hits++;
  assert.ok(Math.abs(hits / N - encounterChance(2)) < 0.04);
});
test('distress call needs fuel', () => {
  const s = fresh(); s.player.ship.fuel = 1; const rng = new RNG('lowfuel');
  for (let i = 0; i < 500; i++) assert.notEqual(rollEncounter(s, 5, rng), 'distress');
});
test('choices with a cost deduct it and refuse if unaffordable', () => {
  const s = fresh(); s.player.credits = 50;
  const bribe = getEncounter('patrol').choices.find((c) => c.id === 'bribe');
  assert.equal(canChoose(s, bribe), false);
  assert.equal(resolveChoice(s, 'patrol', 'bribe', new RNG(1)).ok, false);
  assert.equal(s.player.credits, 50);
});
test('resolution is deterministic and logs', () => {
  const a = fresh(), b = fresh();
  const ra = resolveChoice(a, 'derelict', 'salvage', new RNG('x')), rb = resolveChoice(b, 'derelict', 'salvage', new RNG('x'));
  assert.deepEqual(ra.notes, rb.notes); assert.deepEqual(a.player, b.player);
  assert.ok(a.log.length === 1);
});
test('ignoring is always harmless', () => {
  const s = fresh(); const before = JSON.stringify(s.player);
  resolveChoice(s, 'derelict', 'ignore', new RNG(2)); assert.equal(JSON.stringify(s.player), before);
});
