// Mission rewards beyond the base payout: standing-based credit bonuses and rare module drops.
// Rare modules go straight into a free slot, otherwise into the player's vault (`player.vault`).
import { RNG } from '../core/rng.js';
import { RARE_MODULES, getModule } from '../ship/modules.js';
import { canInstall } from '../ship/shipyard.js';
import { ensureShip } from '../ship/overview.js';
import { getRep } from '../factions/reputation.js';
import { addLog } from '../core/state.js';

/** Chance that completing a contract of this difficulty drops a rare module. */
export const DROP_CHANCE = { easy: 0, normal: 0.04, hard: 0.18, deadly: 0.45 };
/** Guaranteed module for finishing a story chain. */
export const STORY_MODULES = { 'lost-signal': 'survey-array', 'ghost-fleet': 'aegis-core', 'the-long-haul': 'void-pod' };
export const MAX_BONUS_PCT = 0.25;

/** Extra credits (fraction of the base reward) for being liked by the issuer: 0 below rep 10, up to +25% at 100. */
export function standingBonusPct(rep) {
  if (rep < 10) return 0;
  return Math.min(MAX_BONUS_PCT, Math.round((rep / 100) * MAX_BONUS_PCT * 100) / 100);
}

/** Deterministic drop roll for one contract: returns a module id or null. */
export function rollModuleDrop(state, contract) {
  const p = DROP_CHANCE[contract.difficulty] || 0;
  if (!p) return null;
  const rng = new RNG(`${state.seed}:drop:${contract.id}`);
  if (!rng.chance(p)) return null;
  return rng.pick(RARE_MODULES).id;
}

export const ensureVault = (state) => (state.player.vault ||= []);

/** Install a module if it fits, else store it in the vault. Returns {id, name, where}. */
export function grantModule(state, moduleId) {
  const m = getModule(moduleId);
  const ship = ensureShip(state.player);
  let where = 'vault';
  if (canInstall(ship, moduleId).ok) { ship.modules.push(moduleId); where = 'installed'; }
  else ensureVault(state).push(moduleId);
  addLog(state, `Reward: ${m.name} (${where})`);
  return { id: moduleId, name: m.name, where };
}

/** Move a vault module onto the ship if possible. */
export function installFromVault(state, moduleId) {
  const v = ensureVault(state);
  const i = v.indexOf(moduleId);
  if (i < 0) return { ok: false, reason: 'not in vault' };
  const ship = ensureShip(state.player);
  const c = canInstall(ship, moduleId);
  if (!c.ok) return c;
  v.splice(i, 1); ship.modules.push(moduleId);
  return { ok: true };
}

/** Called when a contract is paid: adds the standing bonus and any module drop. */
export function settleBonus(state, contract) {
  let credits = 0;
  if (contract.issuer) {
    credits = Math.round(contract.reward * standingBonusPct(getRep(state, contract.issuer)) / 5) * 5;
    state.player.credits += credits;
  }
  const id = rollModuleDrop(state, contract);
  return { credits, module: id ? grantModule(state, id) : null };
}
