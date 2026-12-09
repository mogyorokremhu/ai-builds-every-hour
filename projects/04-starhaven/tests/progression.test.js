import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { xpForLevel, levelFromXp, awardXp, progressInfo, tradeXp, combatXp, onArrive, onSale, MAX_LEVEL } from '../src/player/progression.js';

test('xp curve is strictly increasing and level inverts it', () => {
  for (let l = 2; l <= MAX_LEVEL; l++) {
    assert.ok(xpForLevel(l) > xpForLevel(l - 1));
    assert.equal(levelFromXp(xpForLevel(l)), l);
    assert.equal(levelFromXp(xpForLevel(l) - 1), l - 1);
  }
  assert.equal(levelFromXp(0), 1);
  assert.equal(levelFromXp(10 ** 9), MAX_LEVEL);
});

test('awardXp tracks sources, levels and skill points', () => {
  const s = newGame('xp1');
  const r = awardXp(s, 'trade', xpForLevel(3));
  assert.equal(r.level, 3);
  assert.equal(r.levelsGained, 2);
  assert.equal(s.player.skillPoints, 2);
  assert.equal(s.player.xpLog.trade, xpForLevel(3));
  assert.ok(s.log.some((l) => /level 3/.test(l.text)));
  assert.equal(awardXp(s, 'combat', -5).gained, 0);
});

test('progressInfo reports fraction into level', () => {
  const s = newGame('xp2');
  awardXp(s, 'explore', xpForLevel(2) + 5);
  const p = progressInfo(s.player);
  assert.equal(p.level, 2);
  assert.equal(p.into, 5);
  assert.ok(p.pct > 0 && p.pct < 1);
});

test('source formulas', () => {
  assert.equal(tradeXp(-100), 1);
  assert.equal(tradeXp(400), 11);
  assert.ok(combatXp('freighter') > combatXp('skiff'));
  const s = newGame('xp3');
  assert.equal(onSale(s, { ok: false }), null);
  assert.equal(onSale(s, { ok: true, profit: 80 }).gained, 3);
});

test('exploration xp only on first visit', () => {
  const s = newGame('xp4');
  assert.equal(onArrive(s, s.player.location), null);
  const other = s.galaxy.systems.find((x) => !s.player.visited.includes(x.id));
  assert.equal(onArrive(s, other.id).gained, 15);
  s.player.visited.push(other.id);
  assert.equal(onArrive(s, other.id), null);
});
