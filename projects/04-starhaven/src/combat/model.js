// Combat model: hull/shield/armour layers, damage types, hit chance and a per-turn energy budget.
// Pure functions over plain objects so the turn loop (next task) and the tests stay simple.
import { getHull } from '../ship/hulls.js';
import { getModule, moduleStats } from '../ship/modules.js';

export const DAMAGE_TYPES = ['energy', 'kinetic', 'explosive'];

/** Weapon module id -> combat profile. `damage` itself comes from the module catalogue. */
export const WEAPON_PROFILES = {
  'pulse-laser':  { type: 'energy',    accuracy: 0.85, energy: 2, shieldMult: 1.0, armourMult: 0.6 },
  'rail-cannon':  { type: 'kinetic',   accuracy: 0.65, energy: 4, shieldMult: 0.5, armourMult: 1.2 },
  'missile-rack': { type: 'explosive', accuracy: 0.75, energy: 3, shieldMult: 0.8, armourMult: 1.0 },
};

export const BASE_ENERGY = 6;      // energy per turn for any ship
export const ENERGY_PER_SLOT = 1;  // bigger hulls have more reactor capacity
export const SHIELD_REGEN = 0.15;  // fraction of max shield restored per turn if not hit

/** Build a combatant from a ship instance (player or template). */
export function makeCombatant(ship, { name = ship.hull, evasion } = {}) {
  const hull = getHull(ship.hull);
  const stats = moduleStats(ship);
  const weapons = ship.modules.filter((id) => getModule(id).type === 'weapon')
    .map((id) => ({ id, damage: getModule(id).effect.damage, ...WEAPON_PROFILES[id] }));
  return {
    name, hullId: hull.id,
    hull: hull.armour, maxHull: hull.armour,       // structural integrity
    armour: Math.round(hull.armour * 0.5), maxArmour: Math.round(hull.armour * 0.5),
    shield: stats.shield, maxShield: stats.shield,
    weapons,
    energyMax: BASE_ENERGY + ENERGY_PER_SLOT * hull.slots,
    energy: BASE_ENERGY + ENERGY_PER_SLOT * hull.slots,
    evasion: evasion ?? Math.max(0.05, Math.min(0.4, 0.35 - hull.armour / 600)),
    boosted: false, evading: false,
  };
}

export const isDestroyed = (c) => c.hull <= 0;

/** Chance for `weapon` to hit `target`. Clamped to 5%..95%. */
export function hitChance(weapon, target) {
  const evasion = target.evasion + (target.evading ? 0.25 : 0);
  return Math.max(0.05, Math.min(0.95, weapon.accuracy - evasion));
}

/**
 * Apply a hit of `weapon` to `target`: shields absorb first (scaled by shieldMult), then armour
 * (armourMult), then hull. Returns a breakdown { shield, armour, hull, total }. Mutates target.
 */
export function applyDamage(target, weapon) {
  let dmg = weapon.damage;
  if (target.boosted) dmg *= 0.7; // boosted shields soften every hit
  const out = { shield: 0, armour: 0, hull: 0 };
  if (target.shield > 0) {
    const used = Math.min(target.shield, dmg * weapon.shieldMult); // shield points burned (mult<1 = weak vs shields)
    out.shield = Math.round(used);
    target.shield -= used;
    dmg -= used / weapon.shieldMult;
    if (dmg <= 0.0001) { target.shield = Math.round(target.shield * 100) / 100; return { ...out, total: out.shield }; }
  }
  if (target.armour > 0) {
    const used = Math.min(target.armour, dmg * weapon.armourMult);
    out.armour = Math.round(used);
    target.armour -= used;
    dmg -= used / weapon.armourMult;
  }
  if (dmg > 0.0001) {
    out.hull = Math.round(dmg);
    target.hull = Math.max(0, target.hull - dmg);
  }
  return { ...out, total: out.shield + out.armour + out.hull };
}

/** Fire one weapon of `attacker` at `target`. Spends energy; returns { fired, hit, damage }. */
export function fireWeapon(attacker, weaponIndex, target, rng) {
  const w = attacker.weapons[weaponIndex];
  if (!w || attacker.energy < w.energy) return { fired: false, hit: false, damage: null };
  attacker.energy -= w.energy;
  if (!rng.chance(hitChance(w, target))) return { fired: true, hit: false, damage: null };
  return { fired: true, hit: true, damage: applyDamage(target, w) };
}

/** Start-of-turn upkeep: refill energy, regenerate shield, clear one-turn stances. */
export function startTurn(c) {
  c.energy = c.energyMax;
  c.shield = Math.min(c.maxShield, c.shield + Math.round(c.maxShield * SHIELD_REGEN));
  c.boosted = false; c.evading = false;
}

/** Expected damage per turn if every weapon could fire (ignores energy). For AI/balance heuristics. */
export const expectedDamage = (attacker, target) =>
  attacker.weapons.reduce((a, w) => a + w.damage * hitChance(w, target), 0);
