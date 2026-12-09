// Enemy AI behaviours for combat. Each behaviour is a policy `(battle, side) => action`,
// ready to pass as `createBattle(..., { policy })`. The behaviour is chosen from the enemy's
// faction trait, with small hull-based overrides (see `behaviourFor`).
import { BOOST_COST, EVADE_COST, fleeChance } from './loop.js';
import { expectedDamage } from './model.js';

const frac = (c) => (c.hull + c.armour + c.shield) / (c.maxHull + c.maxArmour + c.maxShield);
const canFire = (c) => c.weapons.some((w) => c.energy >= w.energy);
const FIRE = { type: 'fire' };

/** Aggressive: always shoots; only runs when almost dead; never talks. */
export function aggressive(b, side) {
  const me = side === 'player' ? b.player : b.enemy;
  const foe = side === 'player' ? b.enemy : b.player;
  if (frac(me) < 0.12 && fleeChance(me, foe) > 0.5) return { type: 'flee' };
  if (canFire(me)) return FIRE;
  return me.energy >= EVADE_COST ? { type: 'evade' } : { type: 'boost' };
}

/** Cautious: shields up when hurt, flees below 40% integrity, hails early when outgunned. */
export function cautious(b, side) {
  const me = side === 'player' ? b.player : b.enemy;
  const foe = side === 'player' ? b.enemy : b.player;
  if (frac(me) < 0.4) return { type: 'flee' };
  if (b.turn <= 2 && expectedDamage(foe, me) > expectedDamage(me, foe)) return { type: 'hail' };
  if (me.shield < me.maxShield * 0.5 && me.energy >= BOOST_COST) return { type: 'boost' };
  if (canFire(me) && me.energy >= 4) return FIRE;
  return me.energy >= EVADE_COST ? { type: 'evade' } : { type: 'boost' };
}

/** Opportunist: presses a weak foe, runs from a strong one, otherwise hangs back evading. */
export function opportunist(b, side) {
  const me = side === 'player' ? b.player : b.enemy;
  const foe = side === 'player' ? b.enemy : b.player;
  const mine = expectedDamage(me, foe);
  const theirs = expectedDamage(foe, me);
  if (frac(foe) < 0.5 && canFire(me)) return FIRE;
  if (theirs > mine * 1.5 && frac(me) < 0.7) return { type: 'flee' };
  if (me.energy >= EVADE_COST && !me.evading && frac(me) < frac(foe)) return { type: 'evade' };
  return canFire(me) ? FIRE : { type: 'boost' };
}

export const BEHAVIOURS = { aggressive, cautious, opportunist };

const TRAIT_BEHAVIOUR = {
  militaristic: 'aggressive', criminal: 'opportunist', mercantile: 'cautious',
  diplomatic: 'cautious', scientific: 'cautious',
};

/**
 * Pick a behaviour name from a faction trait and the enemy's hull class.
 * Heavy hulls (armour >= 300) get bolder, tiny hulls (armour < 80) get more careful.
 */
export function behaviourFor(trait, combatant = null) {
  let name = TRAIT_BEHAVIOUR[trait] ?? 'opportunist';
  if (combatant) {
    if (combatant.maxHull >= 300 && name === 'cautious') name = 'opportunist';
    else if (combatant.maxHull < 80 && name === 'aggressive') name = 'opportunist';
  }
  return name;
}

/** Convenience: the policy function for a faction trait + combatant. */
export function policyFor(trait, combatant = null) {
  return BEHAVIOURS[behaviourFor(trait, combatant)];
}
