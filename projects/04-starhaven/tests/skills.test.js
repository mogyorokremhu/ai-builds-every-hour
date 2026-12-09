import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { SKILLS, BRANCHES, MAX_RANK, learnSkill, canLearn, effect, sellMultiplier, buyMultiplier, respec, treeView, rankOf } from '../src/player/skills.js';

test('tree has 4 branches of 3 skills with valid prerequisites', () => {
  for (const b of BRANCHES) assert.equal(Object.values(SKILLS).filter((s) => s.branch === b).length, 3);
  for (const s of Object.values(SKILLS)) if (s.requires) assert.ok(SKILLS[s.requires.skill]);
});

test('learning costs a point and respects prerequisites and level', () => {
  const s = newGame('sk1');
  s.player.skillPoints = 5;
  assert.equal(learnSkill(s, 'haggler', 1).rank, 1);
  assert.equal(s.player.skillPoints, 4);
  assert.match(canLearn(s.player, 10, 'bulkBuyer').reason, /Haggler/);
  learnSkill(s, 'haggler', 1);
  assert.match(canLearn(s.player, 1, 'bulkBuyer').reason, /level 4/);
  assert.ok(learnSkill(s, 'bulkBuyer', 4).ok);
  assert.equal(learnSkill(s, 'nope', 1).ok, false);
});

test('no points or max rank blocks learning', () => {
  const s = newGame('sk2');
  assert.equal(learnSkill(s, 'marksman', 1).reason, 'no points'.replace('no points', 'no skill points'));
  s.player.skillPoints = 10;
  for (let i = 0; i < MAX_RANK; i++) learnSkill(s, 'marksman', 1);
  assert.equal(learnSkill(s, 'marksman', 1).reason, 'max rank');
  assert.ok(Math.abs(effect(s.player, 'damageBonus') - 0.2) < 1e-9);
});

test('multipliers reflect ranks and respec refunds', () => {
  const s = newGame('sk3');
  s.player.skillPoints = 4;
  learnSkill(s, 'haggler', 1); learnSkill(s, 'haggler', 1); learnSkill(s, 'bulkBuyer', 4);
  assert.ok(Math.abs(sellMultiplier(s.player) - 1.04) < 1e-9);
  assert.ok(buyMultiplier(s.player) < 1);
  assert.equal(respec(s), 3);
  assert.equal(s.player.skillPoints, 4);
  assert.equal(rankOf(s.player, 'haggler'), 0);
  assert.equal(sellMultiplier(s.player), 1);
});

test('treeView lists every skill', () => {
  const s = newGame('sk4');
  const v = treeView(s.player, 1);
  assert.equal(v.length, 4);
  assert.equal(v.flatMap((b) => b.skills).length, 12);
});
