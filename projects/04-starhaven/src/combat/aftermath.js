// Combat aftermath: loot, salvage, bounties and death/insurance rules. Pure functions over the
// plain battle/player objects; the combat UI (next task) just displays the returned summaries.
import { getHull } from '../ship/hulls.js';
import { getModule } from '../ship/modules.js';
import { addCargo, freeVolume } from '../ship/hold.js';
import { getGood } from '../economy/goods.js';
import { tradeInValue } from '../ship/shipyard.js';

export const SALVAGE_RATE = 0.05;      // credits per hull price unit for scrap
export const MODULE_DROP_CHANCE = 0.25; // per enemy module
export const CARGO_DROP_RATE = 0.5;     // fraction of enemy cargo that survives
export const BOUNTY_PER_ARMOUR = 6;     // base bounty by hull armour class
export const INSURANCE_RATE = 0.05;     // premium as fraction of ship value
export const PAYOUT_RATE = 0.7;         // fraction of ship value paid after destruction
export const UNINSURED_LOSS = 0.5;      // fraction of credits lost when destroyed uninsured

/** Scrap credits for wrecking a ship of this hull (scales with hull price). */
export const salvageValue = (hullId) => Math.round(getHull(hullId).price * SALVAGE_RATE);

/** Bounty for destroying a ship. `wanted` ships (pirates etc.) pay double; patrols pay nothing. */
export function bountyFor(hullId, { wanted = false, lawful = false } = {}) {
  if (lawful) return 0;
  const base = getHull(hullId).armour * BOUNTY_PER_ARMOUR;
  return wanted ? base * 2 : base;
}

/** Roll the loot of a destroyed enemy: { credits, modules[], cargo{} }. Deterministic per rng. */
export function rollLoot(enemyShip, rng) {
  const modules = enemyShip.modules.filter(() => rng.chance(MODULE_DROP_CHANCE));
  const cargo = {};
  for (const [id, qty] of Object.entries(enemyShip.hold || {})) {
    const q = Math.floor(qty * CARGO_DROP_RATE * rng.float(0.5, 1));
    if (q > 0) cargo[id] = q;
  }
  return { credits: salvageValue(enemyShip.hull), modules, cargo };
}

/**
 * Pay out a victory to `player`: credits (scrap + bounty), loot cargo that fits the hold
 * (leftovers are reported, not lost silently) and recovered modules (sold for scrap if no slot).
 */
export function collectVictory(player, enemyShip, rng, opts = {}) {
  const loot = rollLoot(enemyShip, rng);
  const bounty = bountyFor(enemyShip.hull, opts);
  const out = { scrap: loot.credits, bounty, cargo: {}, left: {}, modulesKept: [], modulesSold: [], credits: 0 };
  for (const [id, qty] of Object.entries(loot.cargo)) {
    const fit = Math.min(qty, Math.floor(freeVolume(player.ship) / getGood(id).volume));
    if (fit > 0) { addCargo(player.ship, id, fit); out.cargo[id] = fit; }
    if (fit < qty) out.left[id] = qty - fit;
  }
  for (const id of loot.modules) {
    const slots = getHull(player.ship.hull).slots - player.ship.modules.length;
    if (slots > 0) { player.ship.modules.push(id); out.modulesKept.push(id); }
    else { out.modulesSold.push(id); out.credits += Math.floor(getModule(id).price * 0.25); }
  }
  out.credits += out.scrap + out.bounty;
  player.credits += out.credits;
  return out;
}

/** Yearly-style premium for insuring the current ship (bought at a station). */
export const insurancePremium = (ship) => Math.round(tradeInValue(ship) * INSURANCE_RATE);

/** Buy insurance: sets player.insured. Throws if broke or already covered. */
export function buyInsurance(player) {
  if (player.insured) throw new Error('already insured');
  const cost = insurancePremium(player.ship);
  if (player.credits < cost) throw new Error('not enough credits');
  player.credits -= cost;
  player.insured = { hull: player.ship.hull, value: tradeInValue(player.ship) };
  return cost;
}

/**
 * Handle the player's ship being destroyed. Insured: payout of PAYOUT_RATE x insured value,
 * a fresh starter ship is provided. Uninsured: lose half the credits, start with a bare starter ship.
 * Cargo is always lost. Returns a summary for the UI.
 */
export function handleDeath(player, createShip, starterHull = 'skiff') {
  const lost = { hull: player.ship.hull, cargo: { ...player.ship.hold }, modules: [...player.ship.modules] };
  let payout = 0, creditsLost = 0;
  if (player.insured) {
    payout = Math.round(player.insured.value * PAYOUT_RATE);
    player.credits += payout;
  } else {
    creditsLost = Math.floor(player.credits * UNINSURED_LOSS);
    player.credits -= creditsLost;
  }
  const wasInsured = !!player.insured;
  player.insured = null;
  player.ship = createShip(starterHull);
  return { wasInsured, payout, creditsLost, lost };
}

/** Pick the aftermath handler for a finished battle outcome. */
export function resolveOutcome(b) {
  switch (b.outcome) {
    case 'victory': return 'loot';
    case 'defeat': return 'death';
    default: return 'none'; // fled, enemy-fled, truce, stalemate
  }
}
