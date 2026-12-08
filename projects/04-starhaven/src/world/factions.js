// Factions: 5 powers whose territories are grown from capital systems (multi-source BFS-by-distance).
import { RNG } from '../core/rng.js';

export const FACTION_DEFS = [
  { id: 'terran', name: 'Terran Concord', color: '#4fc3f7', trait: 'diplomatic', tax: 0.05 },
  { id: 'kharn', name: 'Kharn Dominion', color: '#e57373', trait: 'militaristic', tax: 0.12 },
  { id: 'guild', name: 'Free Traders Guild', color: '#ffd54f', trait: 'mercantile', tax: 0.02 },
  { id: 'sylvari', name: 'Sylvari Collective', color: '#81c784', trait: 'scientific', tax: 0.08 },
  { id: 'void', name: 'Void Syndicate', color: '#ba68c8', trait: 'criminal', tax: 0.0 },
];

const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);

/**
 * Assign every system an owner. Capitals are picked far apart (farthest-point sampling),
 * then each system joins the faction whose nearest owned system is closest, grown greedily
 * so territories stay contiguous.
 * Returns { factions: [{...def, capital, systems:[ids]}], owner: number-indexed array of faction ids }.
 */
export function assignFactions(galaxy, count = 5) {
  const rng = new RNG(`factions:${galaxy.seed}`);
  const defs = FACTION_DEFS.slice(0, Math.max(4, Math.min(count, FACTION_DEFS.length)));
  const S = galaxy.systems;
  const owner = new Array(S.length).fill(null);
  const capitals = [rng.int(0, S.length - 1)];
  while (capitals.length < defs.length) {
    let best = -1, bestD = -1;
    for (const s of S) {
      if (capitals.includes(s.id)) continue;
      const d = Math.min(...capitals.map((c) => dist(s, S[c])));
      if (d > bestD) { bestD = d; best = s.id; }
    }
    capitals.push(best);
  }
  const order = rng.shuffle(defs.map((_, i) => i));
  capitals.forEach((c, k) => { owner[c] = defs[order[k]].id; });

  // Greedy growth: repeatedly claim the unowned system nearest to any owned one.
  let unowned = S.length - capitals.length;
  while (unowned > 0) {
    let pick = null, pickD = Infinity;
    for (const s of S) {
      if (owner[s.id]) continue;
      for (const o of S) {
        if (!owner[o.id]) continue;
        const d = dist(s, o);
        if (d < pickD) { pickD = d; pick = { s, from: o.id }; }
      }
    }
    owner[pick.s.id] = owner[pick.from];
    unowned--;
  }
  const factions = defs.map((d) => ({
    ...d,
    capital: capitals[order.indexOf(defs.indexOf(d))],
    systems: S.filter((s) => owner[s.id] === d.id).map((s) => s.id),
  }));
  return { factions, owner };
}

/** Attach owner id to each system (mutates and returns the galaxy). */
export function applyFactions(galaxy, count) {
  const { factions, owner } = assignFactions(galaxy, count);
  galaxy.systems.forEach((s) => { s.owner = owner[s.id]; });
  galaxy.factions = factions;
  return galaxy;
}

/** Systems with at least one neighbour (within `range`) owned by someone else. */
export function borderSystems(galaxy, range = 120) {
  return galaxy.systems.filter((s) =>
    galaxy.systems.some((o) => o.owner !== s.owner && dist(s, o) <= range)).map((s) => s.id);
}
