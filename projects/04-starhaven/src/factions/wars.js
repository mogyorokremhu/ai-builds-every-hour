// Faction wars: borders shift slowly. Every STEP_DAYS a faction at war may take a border system
// from its enemy; odds depend on relative strength (systems owned + militaristic bonus).
import { RNG } from '../core/rng.js';

export const STEP_DAYS = 10;
export const BORDER_RANGE = 120;
export const MIN_SYSTEMS = 4; // a faction never drops below this many systems
export const TRAIT_BONUS = { militaristic: 1.3, criminal: 1.05, diplomatic: 0.9, mercantile: 0.9, scientific: 1 };

const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);

/** Create war bookkeeping on the state (idempotent, old saves safe). */
export function ensureWars(state) {
  if (!state.wars) state.wars = { pairs: [], history: [], lastStep: state.day || 1 };
  return state.wars;
}

export const pairKey = (a, b) => (a < b ? `${a}|${b}` : `${b}|${a}`);
export const atWar = (state, a, b) => ensureWars(state).pairs.some((p) => p.key === pairKey(a, b));

/** Military strength of a faction: systems owned times trait bonus. */
export function strength(state, factionId) {
  const g = state.galaxy;
  const n = g.systems.filter((s) => s.owner === factionId).length;
  const f = g.factions.find((x) => x.id === factionId);
  return n * (TRAIT_BONUS[f && f.trait] || 1);
}

/** Border systems of `a` that touch systems of `b`: [{system, from}] sorted by id. */
export function frontier(state, a, b, range = BORDER_RANGE) {
  const S = state.galaxy.systems;
  const out = [];
  for (const s of S) {
    if (s.owner !== b) continue;
    const near = S.filter((o) => o.owner === a && dist(s, o) <= range);
    if (near.length) out.push({ system: s.id, support: near.length });
  }
  return out.sort((p, q) => p.system - q.system);
}

/** Possibly declare/end wars between factions that share a border. */
export function updateDiplomacy(state, rng) {
  const w = ensureWars(state);
  const ids = state.galaxy.factions.map((f) => f.id);
  for (let i = 0; i < ids.length; i++) for (let j = i + 1; j < ids.length; j++) {
    const a = ids[i], b = ids[j], key = pairKey(a, b);
    const idx = w.pairs.findIndex((p) => p.key === key);
    if (idx >= 0) {
      const p = w.pairs[idx];
      if (state.day - p.since >= 30 && rng.next() < 0.08) {
        w.pairs.splice(idx, 1);
        w.history.push({ day: state.day, type: 'peace', a, b });
      }
    } else if (w.pairs.length < 2 && frontier(state, a, b).length && rng.next() < 0.04) {
      w.pairs.push({ key, a, b, since: state.day });
      w.history.push({ day: state.day, type: 'war', a, b });
    }
  }
}

/** One war step: for each war the stronger side (weighted roll) may capture one frontier system. */
export function stepWars(state, rng) {
  const w = ensureWars(state);
  updateDiplomacy(state, rng);
  const flips = [];
  for (const p of w.pairs) {
    const sa = strength(state, p.a), sb = strength(state, p.b);
    const attacker = rng.next() < sa / (sa + sb) ? p.a : p.b;
    const defender = attacker === p.a ? p.b : p.a;
    if (rng.next() > 0.35) continue; // most steps are stalemates
    const owned = state.galaxy.systems.filter((s) => s.owner === defender).length;
    if (owned <= MIN_SYSTEMS) continue;
    const fr = frontier(state, attacker, defender);
    if (!fr.length) continue;
    const pick = fr.reduce((best, c) => (c.support > best.support ? c : best), fr[0]);
    const sys = state.galaxy.systems[pick.system];
    sys.owner = attacker;
    for (const f of state.galaxy.factions) {
      f.systems = state.galaxy.systems.filter((s) => s.owner === f.id).map((s) => s.id);
    }
    const ev = { day: state.day, type: 'capture', system: sys.id, from: defender, to: attacker };
    w.history.push(ev);
    flips.push(ev);
  }
  if (w.history.length > 100) w.history.splice(0, w.history.length - 100);
  w.lastStep = state.day;
  return flips;
}

/** Run as many STEP_DAYS wars steps as have elapsed since the last one. Deterministic per (seed, day). */
export function advanceWars(state) {
  const w = ensureWars(state);
  const flips = [];
  while (state.day - w.lastStep >= STEP_DAYS) {
    const day = w.lastStep + STEP_DAYS;
    const saved = state.day;
    state.day = day;
    flips.push(...stepWars(state, new RNG(`${state.seed}:war:${day}`)));
    state.day = saved;
    w.lastStep = day;
  }
  return flips;
}
