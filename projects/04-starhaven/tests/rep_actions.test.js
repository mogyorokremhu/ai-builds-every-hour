import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { getRep } from '../src/factions/reputation.js';
import { applyAction, onTrade, onKill, ACTION_RULES } from '../src/factions/actions.js';

test('smuggling lowers rep, capped per action', () => {
  const s = newGame('act');
  const r = onTrade(s, 'slaves', 50, 'terran');
  assert.equal(r[0].changed, -20);
  assert.equal(getRep(s, 'terran'), -20);
});

test('legal goods change nothing', () => {
  const s = newGame('act');
  assert.deepEqual(onTrade(s, 'food', 5, 'terran'), []);
});

test('void syndicate likes black market business', () => {
  const s = newGame('act');
  onTrade(s, 'nanites', 2, 'void');
  assert.equal(getRep(s, 'void'), 4);
});

test('killing a patrol is a big hit and pleases the victim\'s rivals', () => {
  const s = newGame('act');
  const r = onKill(s, 'patrol', 'kharn');
  assert.equal(getRep(s, 'kharn'), -25);
  assert.ok(getRep(s, 'terran') > 0 && getRep(s, 'sylvari') > 0);
  assert.ok(r.length >= 3);
});

test('contract completion helps client, annoys its rivals', () => {
  const s = newGame('act');
  applyAction(s, 'completeContract', { faction: 'terran' });
  assert.equal(getRep(s, 'terran'), 8);
  assert.ok(getRep(s, 'kharn') < 0);
});

test('unknown action throws; pirates give small thanks', () => {
  const s = newGame('act');
  assert.throws(() => applyAction(s, 'nope', { faction: 'terran' }));
  onKill(s, 'pirate', 'guild');
  assert.equal(getRep(s, 'guild'), ACTION_RULES.killPirate.delta);
});
