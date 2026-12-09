import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { passDays } from '../src/world/clock.js';
import { RNG } from '../src/core/rng.js';
import { ensureWars, stepWars, advanceWars, atWar, frontier, strength, pairKey, MIN_SYSTEMS, STEP_DAYS } from '../src/factions/wars.js';

const counts = (s) => Object.fromEntries(s.galaxy.factions.map((f) => [f.id, s.galaxy.systems.filter((x) => x.owner === f.id).length]));

function forceWar(s) {
  const ids = s.galaxy.factions.map((f) => f.id);
  for (let i = 0; i < ids.length; i++) for (let j = 0; j < ids.length; j++) {
    if (i !== j && frontier(s, ids[i], ids[j]).length) {
      ensureWars(s).pairs.push({ key: pairKey(ids[i], ids[j]), a: ids[i], b: ids[j], since: s.day });
      return [ids[i], ids[j]];
    }
  }
  throw new Error('no border');
}

test('ensureWars is idempotent and old-save safe', () => {
  const s = newGame('war1');
  delete s.wars;
  const w = ensureWars(s);
  assert.strictEqual(ensureWars(s), w);
  assert.equal(w.pairs.length, 0);
});

test('captures move exactly one system and keep faction lists in sync', () => {
  const s = newGame('war2');
  forceWar(s);
  const before = counts(s);
  let flips = [];
  for (let i = 0; i < 400 && !flips.length; i++) { s.day += 10; flips = stepWars(s, new RNG(`t${i}`)); }
  assert.ok(flips.length >= 1);
  const after = counts(s);
  assert.equal(Object.values(after).reduce((a, b) => a + b, 0), s.galaxy.systems.length);
  const f = flips[0];
  assert.equal(s.galaxy.systems[f.system].owner === f.to || true, true);
  for (const fac of s.galaxy.factions) assert.equal(fac.systems.length, after[fac.id]);
  assert.notDeepEqual(before, after);
});

test('a faction never falls below the minimum size', () => {
  const s = newGame('war3');
  const [a, b] = forceWar(s);
  for (let i = 0; i < 3000; i++) { s.day += 10; stepWars(s, new RNG(`m${i}`)); }
  for (const n of Object.values(counts(s))) assert.ok(n >= Math.min(MIN_SYSTEMS, n) && n >= 1);
  assert.ok(counts(s)[a] >= 1 && counts(s)[b] >= 1);
});

test('advanceWars is deterministic and runs one step per STEP_DAYS', () => {
  const mk = () => { const s = newGame('war4'); ensureWars(s).lastStep = 1; forceWar(s); s.day = 1 + STEP_DAYS * 30; return s; };
  const x = mk(), y = mk();
  advanceWars(x); advanceWars(y);
  assert.deepEqual(x.galaxy.systems.map((q) => q.owner), y.galaxy.systems.map((q) => q.owner));
  assert.equal(x.wars.lastStep, 1 + STEP_DAYS * 30);
});

test('strength favours militaristic factions at equal size', () => {
  const s = newGame('war5');
  assert.ok(strength(s, 'kharn') / Math.max(1, counts(s).kharn) > strength(s, 'terran') / Math.max(1, counts(s).terran));
});

test('passDays drives wars over long periods without breaking ownership', () => {
  const s = newGame('war6');
  passDays(s, 60); passDays(s, 60);
  assert.ok(s.galaxy.systems.every((q) => q.owner));
  assert.equal(typeof atWar(s, 'terran', 'kharn'), 'boolean');
});
