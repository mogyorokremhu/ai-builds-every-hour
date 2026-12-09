// Exploration: fog of war, scanning and discovery rewards.
// Knowledge levels per system: 0 unknown (hidden), 1 charted (name + position), 2 scanned (details), 3 visited.
// State lives in `player.charted`, `player.scanned` and `player.discoveries` (plain arrays, JSON-safe).
import { RNG } from '../core/rng.js';
import { moduleStats } from '../ship/modules.js';
import { addLog } from '../core/state.js';
import { awardXp } from '../player/progression.js';

export const SCAN_XP = 25;
export const SCAN_FUEL = 1;
export const BASE_CHART_HOPS = 1;

export function ensureExploration(player) {
  player.visited ||= [];
  player.charted ||= [];
  player.scanned ||= [];
  player.discoveries ||= [];
  return player;
}

/** Jumps from `origin` out to `hops` hops (BFS over the jump graph). Returns Set of system ids including origin. */
export function withinHops(graph, origin, hops) {
  const seen = new Map([[origin, 0]]);
  const queue = [origin];
  while (queue.length) {
    const id = queue.shift();
    const d = seen.get(id);
    if (d >= hops) continue;
    for (const j of graph.adj.get(id) ?? []) if (!seen.has(j.to)) { seen.set(j.to, d + 1); queue.push(j.to); }
  }
  return new Set(seen.keys());
}

/** How many hops around the player's system are charted automatically: 1 plus the ship's scanner range. */
export const chartRadius = (ship) => BASE_CHART_HOPS + (ship ? moduleStats(ship).scanRange : 0);

/** Reveal the neighbourhood of the current system. Returns the ids that were newly charted. */
export function chartSurroundings(state, graph) {
  const p = ensureExploration(state.player);
  const known = new Set(p.charted);
  const fresh = [];
  for (const id of withinHops(graph, p.location, chartRadius(p.ship))) {
    if (!known.has(id)) { p.charted.push(id); fresh.push(id); }
  }
  return fresh;
}

/** Knowledge level of one system: 0..3. */
export function knowledge(player, id) {
  ensureExploration(player);
  if (player.visited.includes(id)) return 3;
  if (player.scanned.includes(id)) return 2;
  if (player.charted.includes(id)) return 1;
  return 0;
}

/** Map of every system id to its level, for drawing the fog. */
export function fogMap(state) {
  const m = new Map();
  for (const s of state.galaxy.systems) m.set(s.id, knowledge(state.player, s.id));
  return m;
}

/** Fraction of the galaxy that is at least charted (0..1) and fully known (visited or scanned). */
export function exploredFraction(state) {
  const levels = [...fogMap(state).values()];
  const n = levels.length || 1;
  return { charted: levels.filter((l) => l >= 1).length / n, known: levels.filter((l) => l >= 2).length / n };
}

const DISCOVERIES = [
  { id: 'ruins', name: 'Ancient ruins', credits: 900, chance: 0.12 },
  { id: 'wreck', name: 'Drifting wreck', credits: 450, chance: 0.2 },
  { id: 'nebula', name: 'Gas-rich nebula', credits: 300, chance: 0.2 },
  { id: 'signal', name: 'Strange signal', credits: 650, chance: 0.12 },
];

/** Deterministic discovery for a system: same seed + system always gives the same answer (or null). */
export function discoveryFor(state, systemId) {
  const s = state.galaxy.systems[systemId];
  const rng = new RNG(`${state.seed}:discovery:${systemId}`);
  const roll = rng.next();
  let acc = 0;
  for (const d of DISCOVERIES) {
    acc += d.chance;
    if (roll < acc) {
      const star = s.star === 'N' || s.star === 'B' ? 1.5 : 1; // exotic stars pay more
      return { id: d.id, name: d.name, credits: Math.round(d.credits * star * (1 + s.planets.length * 0.1)) };
    }
  }
  return null;
}

/** Can the player scan this system right now? */
export function canScan(state, systemId) {
  const p = ensureExploration(state.player);
  if (!state.galaxy.systems[systemId]) return { ok: false, reason: 'unknown system' };
  const level = knowledge(p, systemId);
  if (level === 0) return { ok: false, reason: 'not charted' };
  if (level >= 2) return { ok: false, reason: 'already known' };
  if (p.ship && p.ship.fuel < SCAN_FUEL) return { ok: false, reason: 'no fuel' };
  return { ok: true };
}

/** Scan a charted system: costs fuel, reveals details, may pay a discovery reward and XP. */
export function scanSystem(state, systemId) {
  const check = canScan(state, systemId);
  if (!check.ok) return check;
  const p = state.player;
  if (p.ship) p.ship.fuel -= SCAN_FUEL;
  p.scanned.push(systemId);
  const name = state.galaxy.systems[systemId].name;
  const found = discoveryFor(state, systemId);
  if (found) {
    p.credits += found.credits;
    p.discoveries.push({ system: systemId, day: state.day, ...found });
    addLog(state, `Scan of ${name}: ${found.name}! +${found.credits} credits.`);
  } else {
    addLog(state, `Scan of ${name} found nothing unusual.`);
  }
  const xp = awardXp(state, 'explore', SCAN_XP);
  return { ok: true, discovery: found, xp: xp.gained };
}

/** Detail an unknown system is allowed to show, depending on the player's knowledge of it. */
export function visibleInfo(state, systemId) {
  const s = state.galaxy.systems[systemId];
  const level = knowledge(state.player, systemId);
  if (level === 0) return { level, name: '???' };
  const base = { level, name: s.name, x: s.x, y: s.y };
  if (level === 1) return base;
  return { ...base, star: s.star, planets: s.planets.length, stations: s.stations.length };
}
