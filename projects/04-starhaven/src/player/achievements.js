// Achievements: 24 goals derived from existing state (no extra bookkeeping hooks needed).
// Unlocked ones are stored in `player.achievements` = { id: dayUnlocked }.
import { levelFromXp } from './progression.js';
import { addLog } from '../core/state.js';

const completed = (s) => ((s.missions && s.missions.history) || []).filter((c) => c.status === 'completed').length;
const failed = (s) => ((s.missions && s.missions.history) || []).filter((c) => c.status === 'failed').length;
const lvl = (s) => levelFromXp(s.player.xp || 0);
const xpSrc = (s, k) => (s.player.xpLog && s.player.xpLog[k]) || 0;
const skillRanks = (s) => Object.values(s.player.skills || {}).reduce((a, b) => a + b, 0);
const maxRep = (s) => Math.max(-100, ...Object.values(s.player.rep || { x: 0 }));
const minRep = (s) => Math.min(100, ...Object.values(s.player.rep || { x: 0 }));
const frac = (s) => {
  const n = s.galaxy.systems.length || 1;
  return (s.player.visited || []).length / n;
};

/** id, name, description, category, target (for progress bars) and a `value(state)` that returns current progress. */
export const ACHIEVEMENTS = [
  { id: 'first_steps', name: 'First Steps', cat: 'explore', desc: 'Visit 3 systems.', target: 3, value: (s) => (s.player.visited || []).length },
  { id: 'wanderer', name: 'Wanderer', cat: 'explore', desc: 'Visit 15 systems.', target: 15, value: (s) => (s.player.visited || []).length },
  { id: 'cartographer', name: 'Cartographer', cat: 'explore', desc: 'Visit a quarter of the galaxy.', target: 25, value: (s) => Math.round(frac(s) * 100) },
  { id: 'surveyor', name: 'Surveyor', cat: 'explore', desc: 'Scan 5 systems.', target: 5, value: (s) => (s.player.scanned || []).length },
  { id: 'treasure_hunter', name: 'Treasure Hunter', cat: 'explore', desc: 'Make 3 discoveries.', target: 3, value: (s) => (s.player.discoveries || []).length },
  { id: 'pocket_change', name: 'Pocket Change', cat: 'wealth', desc: 'Hold 5,000 credits.', target: 5000, value: (s) => s.player.credits },
  { id: 'comfortable', name: 'Comfortable', cat: 'wealth', desc: 'Hold 25,000 credits.', target: 25000, value: (s) => s.player.credits },
  { id: 'tycoon', name: 'Tycoon', cat: 'wealth', desc: 'Hold 100,000 credits.', target: 100000, value: (s) => s.player.credits },
  { id: 'merchant', name: 'Merchant', cat: 'trade', desc: 'Earn 500 trade XP.', target: 500, value: (s) => xpSrc(s, 'trade') },
  { id: 'magnate', name: 'Magnate', cat: 'trade', desc: 'Earn 5,000 trade XP.', target: 5000, value: (s) => xpSrc(s, 'trade') },
  { id: 'first_blood', name: 'First Blood', cat: 'combat', desc: 'Earn any combat XP.', target: 1, value: (s) => Math.min(1, xpSrc(s, 'combat')) },
  { id: 'warrior', name: 'Warrior', cat: 'combat', desc: 'Earn 1,000 combat XP.', target: 1000, value: (s) => xpSrc(s, 'combat') },
  { id: 'ace', name: 'Ace', cat: 'combat', desc: 'Earn 5,000 combat XP.', target: 5000, value: (s) => xpSrc(s, 'combat') },
  { id: 'contractor', name: 'Contractor', cat: 'missions', desc: 'Complete a contract.', target: 1, value: completed },
  { id: 'reliable', name: 'Reliable', cat: 'missions', desc: 'Complete 10 contracts.', target: 10, value: completed },
  { id: 'legend_for_hire', name: 'Legend for Hire', cat: 'missions', desc: 'Complete 30 contracts.', target: 30, value: completed },
  { id: 'learning_curve', name: 'Learning Curve', cat: 'progress', desc: 'Reach level 5.', target: 5, value: lvl },
  { id: 'veteran', name: 'Veteran', cat: 'progress', desc: 'Reach level 15.', target: 15, value: lvl },
  { id: 'master', name: 'Master', cat: 'progress', desc: 'Reach level 30.', target: 30, value: lvl },
  { id: 'specialist', name: 'Specialist', cat: 'progress', desc: 'Learn 5 skill ranks.', target: 5, value: skillRanks },
  { id: 'polymath', name: 'Polymath', cat: 'progress', desc: 'Learn 25 skill ranks.', target: 25, value: skillRanks },
  { id: 'friend', name: 'Friend of the Fleet', cat: 'factions', desc: 'Reach Friendly (15) with a faction.', target: 15, value: maxRep },
  { id: 'allied', name: 'Sworn Ally', cat: 'factions', desc: 'Reach Allied (80) with a faction.', target: 80, value: maxRep },
  { id: 'notorious', name: 'Notorious', cat: 'factions', desc: 'Fall to Hostile (-75) with a faction.', target: 75, value: (s) => Math.max(0, -minRep(s)) },
  { id: 'fleet_upgrade', name: 'Fleet Upgrade', cat: 'ship', desc: 'Fly a hull other than the starter skiff.', target: 1, value: (s) => (s.player.ship && s.player.ship.hull !== 'skiff' ? 1 : 0) },
  { id: 'hard_lesson', name: 'Hard Lesson', cat: 'missions', desc: 'Fail a contract (everyone does).', target: 1, value: failed },
];

export const ACHIEVEMENT_COUNT = ACHIEVEMENTS.length;

export function ensureAchievements(player) {
  player.achievements ||= {};
  return player.achievements;
}

/** Progress for one achievement: {value, target, pct, done}. */
export function progressOf(state, a) {
  const v = Math.max(0, Number(a.value(state)) || 0);
  return { value: Math.min(v, a.target), target: a.target, pct: Math.min(1, v / a.target), done: v >= a.target };
}

/** Check every achievement; unlock new ones and log them. Returns the list of newly unlocked achievements. */
export function checkAchievements(state) {
  const got = ensureAchievements(state.player);
  const fresh = [];
  for (const a of ACHIEVEMENTS) {
    if (got[a.id] != null) continue;
    if (progressOf(state, a).done) {
      got[a.id] = state.day;
      fresh.push(a);
      addLog(state, `Achievement unlocked: ${a.name}.`);
    }
  }
  return fresh;
}

export const unlockedCount = (state) => Object.keys(ensureAchievements(state.player)).length;
