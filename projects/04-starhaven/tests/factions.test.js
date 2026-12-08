import test from 'node:test';
import assert from 'node:assert/strict';
import { generateGalaxy } from '../src/world/galaxy.js';
import { applyFactions, borderSystems, FACTION_DEFS } from '../src/world/factions.js';

test('every system is owned and each faction has territory + its capital', () => {
  const g = applyFactions(generateGalaxy(7), 5);
  assert.equal(g.factions.length, 5);
  assert.ok(g.systems.every((s) => FACTION_DEFS.some((f) => f.id === s.owner)));
  for (const f of g.factions) {
    assert.ok(f.systems.length >= 1);
    assert.ok(f.systems.includes(f.capital));
  }
  assert.equal(g.factions.reduce((n, f) => n + f.systems.length, 0), g.systems.length);
});

test('faction assignment is deterministic', () => {
  const a = applyFactions(generateGalaxy(42), 5).systems.map((s) => s.owner);
  const b = applyFactions(generateGalaxy(42), 5).systems.map((s) => s.owner);
  assert.deepEqual(a, b);
});

test('count is clamped to 4..5 and borders exist', () => {
  const g = applyFactions(generateGalaxy(3), 2);
  assert.equal(g.factions.length, 4);
  assert.ok(borderSystems(g).length > 0);
});
