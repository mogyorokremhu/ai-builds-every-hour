// Standing effects: price multipliers, docking rights and patrol hostility, derived from reputation.
import { standingFor } from './reputation.js';

/** Price multiplier for buying (and the inverse-ish sell bonus) by standing id. */
const PRICE_MOD = {
  hunted: 1.35, hostile: 1.2, unfriendly: 1.08, neutral: 1.0,
  friendly: 0.97, trusted: 0.93, allied: 0.88,
};

/** Can the player dock at a station owned by a faction where they have this reputation? */
export function canDock(rep) {
  return standingFor(rep).id !== 'hunted';
}

/** Docking fee in credits for a given reputation (0 for friends, surcharge for the disliked). */
export function dockingFee(rep, base = 20) {
  const id = standingFor(rep).id;
  const mult = { hunted: Infinity, hostile: 3, unfriendly: 1.5, neutral: 1, friendly: 0.5, trusted: 0, allied: 0 }[id];
  return mult === Infinity ? null : Math.round(base * mult);
}

/** Price multiplier applied on top of the market price when buying from this faction. */
export function buyPriceMultiplier(rep) {
  return PRICE_MOD[standingFor(rep).id];
}

/** Selling pays better to friends and worse to enemies (mirror of the buy modifier, softer). */
export function sellPriceMultiplier(rep) {
  return 1 + (1 - PRICE_MOD[standingFor(rep).id]) * 0.6;
}

/**
 * Patrol hostility: chance (0..1) that a patrol encounter in this faction's space turns into an attack.
 * `contraband` raises it for everyone but the criminal-friendly.
 */
export function patrolAttackChance(rep, { contraband = false } = {}) {
  const base = { hunted: 0.95, hostile: 0.7, unfriendly: 0.3, neutral: 0.08, friendly: 0.02, trusted: 0, allied: 0 }[standingFor(rep).id];
  const bump = contraband && base < 0.9 ? 0.25 : 0;
  return Math.min(1, base + bump);
}

/** Summary used by UI/tooltips. */
export function describeEffects(rep) {
  const s = standingFor(rep);
  const fee = dockingFee(rep);
  return {
    standing: s.name,
    docking: fee === null ? 'Refused' : fee === 0 ? 'Free' : `${fee} cr`,
    buy: `${Math.round((buyPriceMultiplier(rep) - 1) * 100)}%`,
    patrol: `${Math.round(patrolAttackChance(rep) * 100)}% attack`,
  };
}
