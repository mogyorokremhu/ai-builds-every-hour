// Data-driven travel encounters. Each template has weights, conditions and choices; each choice has
// outcomes (weighted) made of effects. Pure data + a tiny interpreter, so new encounters need no code.
import { addCargo } from '../ship/hold.js';
import { addLog } from '../core/state.js';

export const ENCOUNTERS = [
  {
    id: 'derelict', title: 'Drifting derelict', weight: 3,
    text: 'A dead freighter tumbles through the lanes, hull breached but holds intact.',
    choices: [
      { id: 'salvage', label: 'Board and salvage', outcomes: [
        [{ weight: 6, text: 'You strip her holds.', effects: [{ credits: [80, 260] }] },
         { weight: 3, text: 'Her reactor leaks; you scorch your own hull.', effects: [{ fuel: -2 }, { credits: [20, 60] }] },
         { weight: 1, text: 'Booby-trapped! You lose time repairing.', effects: [{ days: 2 }] }]][0] },
      { id: 'ignore', label: 'Fly on', outcomes: [{ weight: 1, text: 'You leave the wreck behind.', effects: [] }] },
    ],
  },
  {
    id: 'distress', title: 'Distress call', weight: 3, minFuel: 3,
    text: 'A stranded pilot begs for fuel. The signal is weak but real, you think.',
    choices: [
      { id: 'help', label: 'Transfer 3 fuel', cost: { fuel: 3 }, outcomes: [
        { weight: 7, text: 'Grateful, they pay you back and share a tip.', effects: [{ credits: [120, 300] }] },
        { weight: 3, text: 'A pirate ambush! They take what they can.', effects: [{ credits: [-150, -50] }] }] },
      { id: 'ignore', label: 'Ignore it', outcomes: [{ weight: 1, text: 'The signal fades behind you.', effects: [] }] },
    ],
  },
  {
    id: 'patrol', title: 'Patrol checkpoint', weight: 4,
    text: 'A faction patrol hails you for a routine scan.',
    choices: [
      { id: 'comply', label: 'Submit to the scan', outcomes: [
        { weight: 1, text: 'Cleared. They wave you through.', effects: [], when: 'clean' },
        { weight: 1, text: 'Contraband found! Cargo seized and a fine levied.', effects: [{ seizeIllegal: true }, { credits: [-300, -100] }], when: 'dirty' }] },
      { id: 'bribe', label: 'Offer a 100 credit bribe', cost: { credits: 100 }, outcomes: [
        { weight: 8, text: 'The officer pockets it and looks away.', effects: [] },
        { weight: 2, text: 'Bribery noted. You are fined extra.', effects: [{ credits: [-200, -100] }] }] },
    ],
  },
  {
    id: 'anomaly', title: 'Spatial anomaly', weight: 2,
    text: 'Sensors light up: a shimmering fold in space sits right on your route.',
    choices: [
      { id: 'enter', label: 'Skim through it', outcomes: [
        { weight: 4, text: 'The fold shortens your trip.', effects: [{ days: -1 }, { fuel: 1 }] },
        { weight: 4, text: 'You emerge with a strange relic in the hold.', effects: [{ cargo: ['artifacts', [1, 3]] }] },
        { weight: 2, text: 'Systems glitch and burn extra fuel.', effects: [{ fuel: -3 }] }] },
      { id: 'avoid', label: 'Detour around', outcomes: [{ weight: 1, text: 'A safe, slower arc.', effects: [{ days: 1 }] }] },
    ],
  },
];

const byId = Object.fromEntries(ENCOUNTERS.map((e) => [e.id, e]));
export const getEncounter = (id) => byId[id];

/** Chance that any encounter occurs on a jump of `days` days (more for long legs, capped). */
export const encounterChance = (days) => Math.min(0.6, 0.12 * Math.max(0, days));

/** Can this encounter appear for this state? */
export function eligible(enc, state) {
  const ship = state.player.ship;
  return !(enc.minFuel && ship && ship.fuel < enc.minFuel);
}

/** Roll for an encounter on a leg. Returns an encounter id or null. */
export function rollEncounter(state, days, rng) {
  if (!rng.chance(encounterChance(days))) return null;
  const pool = ENCOUNTERS.filter((e) => eligible(e, state)).map((e) => [e.id, e.weight]);
  return pool.length ? rng.weighted(pool) : null;
}

/** Can the player afford the choice's cost? */
export function canChoose(state, choice) {
  const c = choice.cost || {};
  const ship = state.player.ship;
  return (!c.credits || state.player.credits >= c.credits) && (!c.fuel || (ship && ship.fuel >= c.fuel));
}

function range(v, rng) { return Array.isArray(v) ? rng.int(v[0], v[1]) : v; }

/** Apply one effect to the state; returns a short description fragment. */
export function applyEffect(state, eff, rng) {
  const ship = state.player.ship; const notes = [];
  if (eff.credits !== undefined) {
    const n = range(eff.credits, rng);
    state.player.credits = Math.max(0, state.player.credits + n);
    notes.push(`${n >= 0 ? '+' : ''}${n} cr`);
  }
  if (eff.fuel !== undefined && ship) {
    const before = ship.fuel; ship.fuel = Math.max(0, ship.fuel + eff.fuel);
    notes.push(`${ship.fuel - before >= 0 ? '+' : ''}${ship.fuel - before} fuel`);
  }
  if (eff.days) { state.day = Math.max(1, state.day + eff.days); notes.push(`${eff.days > 0 ? '+' : ''}${eff.days} day`); }
  if (eff.cargo && ship) {
    const q = range(eff.cargo[1], rng);
    const got = addCargo(ship, eff.cargo[0], q);
    if (got) notes.push(`+${got} ${eff.cargo[0]}`);
  }
  if (eff.seizeIllegal && ship) { ship.hold = Object.fromEntries(Object.entries(ship.hold).filter(([id]) => !isIllegal(id))); notes.push('contraband seized'); }
  return notes;
}
import { getGood } from '../economy/goods.js';
function isIllegal(id) { try { return getGood(id).legality === 'contraband'; } catch { return false; } }
const hasIllegal = (ship) => !!ship && Object.keys(ship.hold || {}).some(isIllegal);

/** Resolve a choice: pay cost, pick a weighted outcome (respecting `when`), apply effects. */
export function resolveChoice(state, encId, choiceId, rng) {
  const enc = getEncounter(encId); const choice = enc && enc.choices.find((c) => c.id === choiceId);
  if (!choice) throw new Error(`unknown encounter choice ${encId}/${choiceId}`);
  if (!canChoose(state, choice)) return { ok: false, text: 'You cannot afford that.', notes: [] };
  const ship = state.player.ship;
  if (choice.cost && choice.cost.credits) state.player.credits -= choice.cost.credits;
  if (choice.cost && choice.cost.fuel && ship) ship.fuel -= choice.cost.fuel;
  const dirty = hasIllegal(ship);
  const pool = choice.outcomes.filter((o) => !o.when || (o.when === 'dirty') === dirty);
  const outcome = rng.weighted(pool.map((o) => [o, o.weight]));
  const notes = outcome.effects.flatMap((e) => applyEffect(state, e, rng));
  addLog(state, `${enc.title}: ${outcome.text}${notes.length ? ' (' + notes.join(', ') + ')' : ''}`);
  return { ok: true, text: outcome.text, notes, outcome };
}
