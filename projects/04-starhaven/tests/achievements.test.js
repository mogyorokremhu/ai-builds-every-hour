import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { ACHIEVEMENTS, checkAchievements, progressOf, unlockedCount } from '../src/player/achievements.js';
import { achievementsView } from '../src/ui/achievements.js';
import { xpForLevel } from '../src/player/progression.js';

test('there are at least 20 unique achievements with sane targets', () => {
  assert.ok(ACHIEVEMENTS.length >= 20);
  assert.equal(new Set(ACHIEVEMENTS.map((a) => a.id)).size, ACHIEVEMENTS.length);
  for (const a of ACHIEVEMENTS) assert.ok(a.target > 0 && a.name && a.desc);
});

test('fresh game unlocks nothing impossible and progress is bounded', () => {
  const s = newGame('ach1');
  checkAchievements(s);
  assert.ok(!s.player.achievements.wanderer);
  for (const a of ACHIEVEMENTS) { const p = progressOf(s, a); assert.ok(p.pct >= 0 && p.pct <= 1); }
});

test('wealth, level and mission achievements unlock once with the day recorded', () => {
  const s = newGame('ach2');
  s.day = 7; s.player.credits = 30000; s.player.xp = xpForLevel(6);
  s.missions = { active: [], history: [{ id: 'a', status: 'completed' }, { id: 'b', status: 'failed' }] };
  const fresh = checkAchievements(s).map((a) => a.id);
  for (const id of ['pocket_change', 'comfortable', 'learning_curve', 'contractor', 'hard_lesson']) assert.ok(fresh.includes(id), id);
  assert.ok(!fresh.includes('tycoon'));
  assert.equal(s.player.achievements.comfortable, 7);
  s.day = 9;
  assert.deepEqual(checkAchievements(s), []);
  assert.equal(s.player.achievements.comfortable, 7);
  assert.ok(s.log.some((l) => l.text.includes('Comfortable')));
});

test('unlocked achievements stay unlocked even if credits drop', () => {
  const s = newGame('ach3');
  s.player.credits = 6000; checkAchievements(s);
  s.player.credits = 0; checkAchievements(s);
  assert.ok(s.player.achievements.pocket_change != null);
  assert.equal(unlockedCount(s), Object.keys(s.player.achievements).length);
});

test('panel view sorts unlocked first and filters by category', () => {
  const s = newGame('ach4');
  s.player.credits = 6000; checkAchievements(s);
  const v = achievementsView(s);
  assert.equal(v.rows[0].unlocked, true);
  assert.equal(v.total, ACHIEVEMENTS.length);
  const w = achievementsView(s, 'wealth');
  assert.ok(w.rows.length && w.rows.every((r) => r.cat === 'wealth'));
});

test('faction and hull achievements read player state', () => {
  const s = newGame('ach5');
  s.player.rep = { a: 85, b: -80 };
  s.player.ship = { hull: 'courier' };
  const ids = checkAchievements(s).map((a) => a.id);
  for (const id of ['friend', 'allied', 'notorious', 'fleet_upgrade']) assert.ok(ids.includes(id), id);
});
