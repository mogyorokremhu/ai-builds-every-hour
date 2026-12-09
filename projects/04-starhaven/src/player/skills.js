// Skill tree: four branches (trading, piloting, gunnery, engineering), 5 ranks each.
// State: `player.skills` = { skillId: rank }. Ranks cost 1 skill point (from level-ups) each.
// Effects are exposed as pure multiplier/bonus getters so other systems can opt in.
import { addLog } from '../core/state.js';

export const MAX_RANK = 5;

/** id -> {branch, name, desc, effect key, perRank value, requires:{skill, rank}|null, minLevel} */
export const SKILLS = {
  haggler:     { branch: 'trading', name: 'Haggler', desc: 'Better sell prices', effect: 'sellBonus', perRank: 0.02, requires: null, minLevel: 1 },
  bulkBuyer:   { branch: 'trading', name: 'Bulk Buyer', desc: 'Cheaper purchases', effect: 'buyDiscount', perRank: 0.015, requires: { skill: 'haggler', rank: 2 }, minLevel: 4 },
  cargoTetris: { branch: 'trading', name: 'Cargo Tetris', desc: 'Extra cargo space', effect: 'cargoBonus', perRank: 2, requires: { skill: 'bulkBuyer', rank: 2 }, minLevel: 8 },
  fuelSipper:  { branch: 'piloting', name: 'Fuel Sipper', desc: 'Jumps burn less fuel', effect: 'fuelSaving', perRank: 0.04, requires: null, minLevel: 1 },
  evasive:     { branch: 'piloting', name: 'Evasive Manoeuvres', desc: 'Enemy shots miss more', effect: 'evasion', perRank: 0.03, requires: { skill: 'fuelSipper', rank: 2 }, minLevel: 4 },
  slipstream:  { branch: 'piloting', name: 'Slipstream', desc: 'Lower encounter chance in transit', effect: 'encounterReduction', perRank: 0.05, requires: { skill: 'evasive', rank: 2 }, minLevel: 8 },
  marksman:    { branch: 'gunnery', name: 'Marksman', desc: 'Weapon damage up', effect: 'damageBonus', perRank: 0.04, requires: null, minLevel: 1 },
  quickLoader: { branch: 'gunnery', name: 'Quick Loader', desc: 'Faster weapon cooldowns', effect: 'cooldownCut', perRank: 0.03, requires: { skill: 'marksman', rank: 2 }, minLevel: 4 },
  critEye:     { branch: 'gunnery', name: 'Critical Eye', desc: 'Chance of double damage', effect: 'critChance', perRank: 0.02, requires: { skill: 'quickLoader', rank: 2 }, minLevel: 8 },
  tinkerer:    { branch: 'engineering', name: 'Tinkerer', desc: 'Cheaper repairs', effect: 'repairDiscount', perRank: 0.05, requires: null, minLevel: 1 },
  reinforced:  { branch: 'engineering', name: 'Reinforced Hull', desc: 'Extra hull points', effect: 'hullBonus', perRank: 0.04, requires: { skill: 'tinkerer', rank: 2 }, minLevel: 4 },
  overclock:   { branch: 'engineering', name: 'Overclock', desc: 'Stronger shields', effect: 'shieldBonus', perRank: 0.05, requires: { skill: 'reinforced', rank: 2 }, minLevel: 8 },
};

export const BRANCHES = ['trading', 'piloting', 'gunnery', 'engineering'];

export function ensureSkills(player) {
  player.skills ||= {};
  player.skillPoints ||= 0;
  return player;
}

export const rankOf = (player, id) => (player.skills && player.skills[id]) || 0;

/** Can the player buy the next rank? Returns {ok, reason?}. */
export function canLearn(player, level, id) {
  const sk = SKILLS[id];
  if (!sk) return { ok: false, reason: 'unknown skill' };
  ensureSkills(player);
  if (rankOf(player, id) >= MAX_RANK) return { ok: false, reason: 'max rank' };
  if (player.skillPoints < 1) return { ok: false, reason: 'no skill points' };
  if (level < sk.minLevel) return { ok: false, reason: `needs level ${sk.minLevel}` };
  if (sk.requires && rankOf(player, sk.requires.skill) < sk.requires.rank) {
    return { ok: false, reason: `needs ${SKILLS[sk.requires.skill].name} ${sk.requires.rank}` };
  }
  return { ok: true };
}

/** Spend one skill point on the next rank of a skill. */
export function learnSkill(state, id, level) {
  const p = ensureSkills(state.player);
  const c = canLearn(p, level, id);
  if (!c.ok) return c;
  p.skillPoints -= 1;
  p.skills[id] = rankOf(p, id) + 1;
  addLog(state, `Skill learned: ${SKILLS[id].name} rank ${p.skills[id]}.`);
  return { ok: true, rank: p.skills[id] };
}

/** Total value of an effect key across all skills (e.g. 'sellBonus' -> 0.06). */
export function effect(player, key) {
  let total = 0;
  for (const [id, sk] of Object.entries(SKILLS)) if (sk.effect === key) total += rankOf(player, id) * sk.perRank;
  return total;
}

export const sellMultiplier = (p) => 1 + effect(p, 'sellBonus');
export const buyMultiplier = (p) => 1 - effect(p, 'buyDiscount');
export const fuelMultiplier = (p) => 1 - effect(p, 'fuelSaving');
export const repairMultiplier = (p) => 1 - effect(p, 'repairDiscount');
export const extraCargo = (p) => Math.round(effect(p, 'cargoBonus'));

/** Free respec: refunds every spent point. Costs nothing but is logged. */
export function respec(state) {
  const p = ensureSkills(state.player);
  const spent = Object.values(p.skills).reduce((a, b) => a + b, 0);
  p.skills = {};
  p.skillPoints += spent;
  if (spent) addLog(state, `Skills reset: ${spent} points refunded.`);
  return spent;
}

/** Skills grouped by branch with current rank, for the UI. */
export function treeView(player, level) {
  ensureSkills(player);
  return BRANCHES.map((branch) => ({
    branch,
    skills: Object.entries(SKILLS).filter(([, s]) => s.branch === branch).map(([id, s]) => ({
      id, name: s.name, desc: s.desc, rank: rankOf(player, id), max: MAX_RANK, learnable: canLearn(player, level, id),
    })),
  }));
}
