import test from 'node:test';
import assert from 'node:assert/strict';
import { newGame } from '../src/core/state.js';
import { saveGame, loadGame, MemoryStorage } from '../src/core/save.js';
import { xpForLevel, levelFromXp, MAX_LEVEL } from '../src/player/progression.js';
import { ensureExploration, knowledge, exploredFraction } from '../src/world/exploration.js';
import { learnSkill, rankOf } from '../src/player/skills.js';

test('XP curve is strictly increasing and inverts through levelFromXp', () => {
  for (let l = 2; l <= MAX_LEVEL; l++) {
    assert.ok(xpForLevel(l) > xpForLevel(l - 1));
    assert.equal(levelFromXp(xpForLevel(l)), l);
    assert.equal(levelFromXp(xpForLevel(l) - 1), l - 1);
  }
});

test('settings, skills and fog of war survive a save/load round trip', () => {
  const s = newGame('persist', { difficulty: 'hard', start: 'explorer' });
  ensureExploration(s.player);
  learnSkill(s, 'haggler', 1);
  const before = exploredFraction(s);
  const store = new MemoryStorage();
  saveGame(s, store);
  const back = loadGame(store);
  assert.deepEqual(back.settings, { difficulty: 'hard', start: 'explorer' });
  assert.equal(rankOf(back.player, 'haggler'), 1);
  assert.deepEqual(exploredFraction(back), before);
  const id = s.player.location;
  assert.equal(knowledge(back.player, id), knowledge(s.player, id));
});
