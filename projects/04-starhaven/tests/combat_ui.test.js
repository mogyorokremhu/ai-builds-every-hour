import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { createShip, STARTER_HULL } from '../src/ship/hulls.js';
import { statusBars, battleView, startFight, settleFight } from '../src/ui/combat.js';
import { playerTurn } from '../src/combat/loop.js';

const game = () => { const s = newGame('cui'); s.player.ship = createShip(STARTER_HULL); return s; };

test('status bars are percentages clamped to 0..100', () => {
  const b = startFight(game(), 'skiff');
  b.player.hull = -5; b.player.maxShield = 40; b.player.shield = 120;
  const bars = Object.fromEntries(statusBars(b.player).map((x) => [x.key, x.pct]));
  assert.equal(bars.hull, 0); assert.equal(bars.shield, 100); assert.equal(bars.energy, 100);
});
test('view lists five buttons, disables unusable ones and shows the flee chance', () => {
  const b = startFight(game(), 'skiff');
  const v = battleView(b);
  assert.deepEqual(v.buttons.map((x) => x.id), ['fire', 'boost', 'evade', 'flee', 'hail']);
  assert.match(v.buttons.find((x) => x.id === 'flee').hint, /% to escape/);
  b.player.energy = 0;
  const v2 = battleView(b);
  assert.ok(v2.buttons.find((x) => x.id === 'boost').disabled && !v2.buttons.find((x) => x.id === 'flee').disabled);
});
test('log is capped and finished battles disable every button and explain the outcome', () => {
  const b = startFight(game(), 'skiff');
  for (let i = 0; i < 30 && !b.over; i++) playerTurn(b, { type: 'fire' });
  const v = battleView(b, 5);
  assert.ok(v.log.length <= 5);
  if (b.over) { assert.ok(v.buttons.every((x) => x.disabled)); assert.ok(v.summary.length > 0); }
});
test('startFight is deterministic and settleFight returns text without throwing', () => {
  const a = startFight(game(), 'skiff'), c = startFight(game(), 'skiff');
  for (let i = 0; i < 10 && !a.over; i++) { playerTurn(a, { type: 'fire' }); playerTurn(c, { type: 'fire' }); }
  assert.deepEqual(a.log, c.log);
  a.over = true; a.outcome = 'truce';
  assert.equal(typeof settleFight(game(), a), 'string');
});
