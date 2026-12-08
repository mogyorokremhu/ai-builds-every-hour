// Game state: one plain, JSON-serialisable object holding the whole world and the player.
import { generateGalaxy } from '../world/galaxy.js';
import { applyFactions } from '../world/factions.js';

export const STATE_VERSION = 1;

/** Create a fresh game from a seed. Starts the player at a random system that has a station. */
export function newGame(seed = 'starhaven', { name = 'Captain', credits = 1000 } = {}) {
  const galaxy = applyFactions(generateGalaxy(seed), 5);
  const withStation = galaxy.systems.filter((s) => s.stations.length > 0);
  const start = (withStation.length ? withStation : galaxy.systems)[
    Math.abs(hash(String(seed))) % (withStation.length || galaxy.systems.length)
  ];
  return {
    version: STATE_VERSION,
    seed,
    day: 1,
    player: { name, credits, location: start.id, visited: [start.id] },
    galaxy,
    log: [],
  };
}

function hash(str) {
  let h = 2166136261;
  for (let i = 0; i < str.length; i++) h = Math.imul(h ^ str.charCodeAt(i), 16777619);
  return h | 0;
}

/** Advance the game clock by n days. */
export function advanceDays(state, n = 1) {
  state.day += n;
  return state;
}

/** Move the player to a system (no fuel/route rules yet — Phase 4 adds those). */
export function moveTo(state, systemId) {
  if (!state.galaxy.systems[systemId]) throw new Error(`unknown system ${systemId}`);
  state.player.location = systemId;
  if (!state.player.visited.includes(systemId)) state.player.visited.push(systemId);
  return state;
}

/** Append a message to the capped event log. */
export function addLog(state, text, max = 100) {
  state.log.push({ day: state.day, text });
  if (state.log.length > max) state.log.splice(0, state.log.length - max);
  return state;
}
