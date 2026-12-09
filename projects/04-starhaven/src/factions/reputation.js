// Reputation per faction: integer -100..100 with named standings.
import { FACTION_DEFS } from '../world/factions.js';

export const REP_MIN = -100;
export const REP_MAX = 100;

/** Standings from worst to best; `min` is the inclusive lower bound. */
export const STANDINGS = [
  { id: 'hunted', name: 'Hunted', min: -100 },
  { id: 'hostile', name: 'Hostile', min: -75 },
  { id: 'unfriendly', name: 'Unfriendly', min: -40 },
  { id: 'neutral', name: 'Neutral', min: -10 },
  { id: 'friendly', name: 'Friendly', min: 15 },
  { id: 'trusted', name: 'Trusted', min: 45 },
  { id: 'allied', name: 'Allied', min: 80 },
];

const clamp = (v) => Math.max(REP_MIN, Math.min(REP_MAX, Math.round(v)));

/** Create the reputation table (all neutral, 0) for the given faction ids. */
export function initReputation(ids = FACTION_DEFS.map((f) => f.id)) {
  return Object.fromEntries(ids.map((id) => [id, 0]));
}

/** Make sure `state.player.rep` exists (older saves lack it) and return it. */
export function ensureReputation(state) {
  if (!state.player.rep) {
    const ids = state.galaxy.factions ? state.galaxy.factions.map((f) => f.id) : undefined;
    state.player.rep = initReputation(ids);
  }
  return state.player.rep;
}

/** Named standing for a numeric reputation value. */
export function standingFor(value) {
  const v = clamp(value);
  let found = STANDINGS[0];
  for (const s of STANDINGS) if (v >= s.min) found = s;
  return found;
}

export function getRep(state, factionId) {
  const rep = ensureReputation(state);
  if (!(factionId in rep)) throw new Error(`unknown faction ${factionId}`);
  return rep[factionId];
}

/** Standing of the player with a faction. */
export function getStanding(state, factionId) {
  return standingFor(getRep(state, factionId));
}

/**
 * Change reputation by `delta`. Returns { before, after, changed, standingBefore, standingAfter }.
 * `changed` is the real (post-clamp) delta.
 */
export function changeRep(state, factionId, delta) {
  const rep = ensureReputation(state);
  const before = getRep(state, factionId);
  const after = clamp(before + delta);
  rep[factionId] = after;
  return {
    before, after, changed: after - before,
    standingBefore: standingFor(before), standingAfter: standingFor(after),
  };
}

/** Slowly pull every reputation toward 0 (forgiveness / fading fame): `amount` points per call. */
export function decayReputation(state, amount = 1) {
  const rep = ensureReputation(state);
  for (const id of Object.keys(rep)) {
    const v = rep[id];
    rep[id] = v > 0 ? Math.max(0, v - amount) : Math.min(0, v + amount);
  }
  return rep;
}
