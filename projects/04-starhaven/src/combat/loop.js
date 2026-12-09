// Turn-based combat loop. A battle is plain data; `act()` applies one action for a side and
// `playerTurn()` runs a full round (player action, then the enemy's chosen action).
// Actions: fire, boost (shield boost), evade, flee, hail. Enemy AI plugs in via `battle.policy`.
import { fireWeapon, startTurn, isDestroyed } from './model.js';

export const ACTIONS = ['fire', 'boost', 'evade', 'flee', 'hail'];
export const BOOST_COST = 2;
export const EVADE_COST = 1;
export const MAX_TURNS = 40;

/** Create a battle between two combatants. `policy(battle, side)` returns an action object. */
export function createBattle(player, enemy, rng, { policy = defaultPolicy, hailAccept = 0.2 } = {}) {
  const b = { player, enemy, rng, policy, hailAccept, turn: 1, over: false, outcome: null, log: [] };
  startTurn(player); startTurn(enemy);
  return b;
}

const sides = (b, side) => (side === 'player' ? [b.player, b.enemy] : [b.enemy, b.player]);
const say = (b, side, text) => b.log.push({ turn: b.turn, side, text });

function finish(b, outcome) { b.over = true; b.outcome = outcome; return b; }

/** Fallback AI: fire everything affordable, otherwise boost. */
export function defaultPolicy(b, side) {
  const [me] = sides(b, side);
  return me.weapons.some((w) => me.energy >= w.energy) ? { type: 'fire' } : { type: 'boost' };
}

/** Chance that `me` escapes `foe`: better evasion and a smaller-reactor foe help (uses max energy so move order is irrelevant); clamped 10%..90%. */
export function fleeChance(me, foe) {
  const base = 0.4 + (me.evasion - foe.evasion) * 1.5 + (me.energyMax - foe.energyMax) * 0.02;
  return Math.max(0.1, Math.min(0.9, base));
}

/** Apply one action for `side`. Returns the result object (also written to the log). */
export function act(b, side, action) {
  if (b.over) return { ok: false, reason: 'battle over' };
  const [me, foe] = sides(b, side);
  const name = me.name;
  switch (action.type) {
    case 'fire': {
      let fired = 0, hits = 0, total = 0;
      const picks = action.weapon == null ? me.weapons.map((_, i) => i) : [action.weapon];
      for (const i of picks) {
        const r = fireWeapon(me, i, foe, b.rng);
        if (!r.fired) continue;
        fired++;
        if (r.hit) { hits++; total += r.damage.total; }
        if (isDestroyed(foe)) break;
      }
      if (!fired) return { ok: false, reason: 'no energy or weapons' };
      say(b, side, `${name} fires ${fired} shot(s): ${hits} hit for ${total} damage`);
      if (isDestroyed(foe)) { say(b, side, `${foe.name} is destroyed`); finish(b, side === 'player' ? 'victory' : 'defeat'); }
      return { ok: true, fired, hits, damage: total };
    }
    case 'boost':
      if (me.energy < BOOST_COST) return { ok: false, reason: 'not enough energy' };
      me.energy -= BOOST_COST; me.boosted = true;
      say(b, side, `${name} boosts shields (-30% damage this turn)`);
      return { ok: true };
    case 'evade':
      if (me.energy < EVADE_COST) return { ok: false, reason: 'not enough energy' };
      me.energy -= EVADE_COST; me.evading = true;
      say(b, side, `${name} takes evasive action`);
      return { ok: true };
    case 'flee': {
      const p = fleeChance(me, foe);
      const escaped = b.rng.chance(p);
      say(b, side, escaped ? `${name} escapes` : `${name} fails to break away`);
      if (escaped) finish(b, side === 'player' ? 'fled' : 'enemy-fled');
      me.energy = 0;
      return { ok: true, escaped, chance: p };
    }
    case 'hail': {
      const accepted = b.rng.chance(b.hailAccept);
      say(b, side, accepted ? `${foe.name} agrees to a truce` : `${foe.name} ignores the hail`);
      if (accepted) finish(b, 'truce');
      me.energy = Math.max(0, me.energy - 1);
      return { ok: true, accepted };
    }
    default:
      return { ok: false, reason: `unknown action ${action.type}` };
  }
}

/** Run one full round: the player acts, then the enemy (unless the battle ended). */
export function playerTurn(b, action) {
  const res = act(b, 'player', action);
  if (!res.ok) return res;
  if (!b.over) {
    const eAct = b.policy(b, 'enemy') || { type: 'boost' };
    const eRes = act(b, 'enemy', eAct);
    if (!eRes.ok) act(b, 'enemy', { type: 'evade' });
  }
  if (!b.over) {
    if (b.turn >= MAX_TURNS) finish(b, 'stalemate');
    else { b.turn++; startTurn(b.player); startTurn(b.enemy); }
  }
  return res;
}

/** Actions currently usable by the player (for UI buttons). */
export function availableActions(b) {
  if (b.over) return [];
  const p = b.player;
  const out = ['flee', 'hail'];
  if (p.weapons.some((w) => p.energy >= w.energy)) out.unshift('fire');
  if (p.energy >= BOOST_COST) out.splice(out.length - 2, 0, 'boost');
  if (p.energy >= EVADE_COST) out.splice(out.length - 2, 0, 'evade');
  return out;
}
