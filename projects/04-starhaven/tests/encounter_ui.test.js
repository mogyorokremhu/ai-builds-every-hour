import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { ENCOUNTERS } from '../src/world/encounters.js';
import { beginEncounter, encounterView, chooseEncounter } from '../src/ui/encounter.js';
import { createShip, STARTER_HULL } from '../src/ship/hulls.js';
import { saveGame, loadGame } from '../src/core/save.js';

const game = (seed = 'enc') => { const s = newGame(seed); s.player.ship = createShip(STARTER_HULL); s.player.ship.fuel = 10; return s; };

test('short legs never roll, long legs sometimes do and the result is deterministic', () => {
  const s = game(); assert.equal(beginEncounter(s, 0), null); assert.equal(s.pendingEncounter, undefined);
  let hits = 0;
  for (let d = 1; d <= 200; d++) { const t = game(); t.day = d; if (beginEncounter(t, 5)) hits++; }
  assert.ok(hits > 60 && hits < 160, `hits ${hits}`);
  const a = game(); a.day = 7; const b = game(); b.day = 7;
  assert.equal(beginEncounter(a, 5), beginEncounter(b, 5));
});
test('view lists choices and disables unaffordable ones', () => {
  const s = game(); s.pendingEncounter = { id: 'patrol' }; s.player.credits = 50;
  const v = encounterView(s);
  assert.equal(v.choices.length, 2);
  const bribe = v.choices.find((c) => c.id === 'bribe');
  assert.ok(bribe.disabled && bribe.reason.includes('100'));
  assert.equal(chooseEncounter(s, 'bribe').ok, false); assert.ok(s.pendingEncounter);
});
test('choosing resolves, logs and clears the pending encounter', () => {
  const s = game(); s.pendingEncounter = { id: 'anomaly' };
  const r = chooseEncounter(s, 'avoid');
  assert.ok(r.ok); assert.equal(s.pendingEncounter, undefined); assert.equal(encounterView(s), null);
  assert.ok(s.log.at(-1).text.startsWith('Spatial anomaly'));
  assert.equal(chooseEncounter(s, 'avoid'), null);
});
test('every encounter choice resolves for a well-funded player', () => {
  for (const e of ENCOUNTERS) for (const c of e.choices) {
    const s = game(); s.player.credits = 1000; s.pendingEncounter = { id: e.id };
    assert.ok(chooseEncounter(s, c.id).ok, `${e.id}/${c.id}`);
  }
});
test('a pending encounter survives save/load', () => {
  const mem = {}; const storage = { getItem: (k) => mem[k] ?? null, setItem: (k, v) => { mem[k] = v; } };
  const s = game(); s.pendingEncounter = { id: 'derelict' };
  saveGame(s, storage); assert.equal(loadGame(storage).pendingEncounter.id, 'derelict');
});
test('patrol seizes contraband when the hold is dirty', async () => {
  const s = game(); s.player.credits = 1000; s.player.ship.hold = { nanites: 2, food: 1 }; s.pendingEncounter = { id: 'patrol' };
  const r = chooseEncounter(s, 'comply');
  assert.ok(r.ok); assert.equal(s.player.ship.hold.nanites, undefined); assert.equal(s.player.ship.hold.food, 1);
});
