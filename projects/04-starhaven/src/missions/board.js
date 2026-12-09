// Contract boards: each station-bearing system offers a small, deterministic list of contracts
// that refreshes every REFRESH_DAYS game days. Board size and difficulty scale with the system.
import { RNG } from '../core/rng.js';
import { buildJumpGraph } from '../world/jumps.js';
import { generateContract, DIFFICULTIES } from './contracts.js';

export const REFRESH_DAYS = 10;
export const MAX_BOARD = 6;

/** Which refresh window a day belongs to. */
export const windowOf = (day) => Math.floor((Math.max(1, day) - 1) / REFRESH_DAYS);

/** Number of offers a system carries (0 without a station): stations and population raise it. */
export function boardSize(system) {
  if (!system.stations || !system.stations.length) return 0;
  const pop = system.planets.reduce((a, p) => a + p.population, 0);
  return Math.min(MAX_BOARD, 2 + system.stations.length + (pop > 6 ? 1 : 0) + (pop > 12 ? 1 : 0));
}

/** Difficulty pool: frontier/criminal territory skews harsher, other systems skew easier. */
export function difficultyBias(state, system) {
  const f = state.galaxy.factions.find((x) => x.id === system.owner);
  const harsh = f && (f.trait === 'criminal' || f.trait === 'militaristic');
  return harsh ? ['normal', 'hard', 'deadly'] : DIFFICULTIES.slice(0, 3);
}

function graphFor(state) {
  if (!state._graph || state._graphSeed !== state.seed) {
    Object.defineProperty(state, '_graph', { value: buildJumpGraph(state.galaxy), enumerable: false, writable: true, configurable: true });
    Object.defineProperty(state, '_graphSeed', { value: state.seed, enumerable: false, writable: true, configurable: true });
  }
  return state._graph;
}

/** Contracts offered at a system for the current window. Same seed + window -> same list. */
export function boardFor(state, systemId, day = state.day) {
  const sys = state.galaxy.systems[systemId];
  const n = boardSize(sys);
  if (!n) return [];
  const graph = graphFor(state);
  const win = windowOf(day);
  const rng = new RNG(`${state.seed}:board:${systemId}:${win}`);
  const pool = difficultyBias(state, sys);
  const start = win * REFRESH_DAYS + 1;
  const out = [];
  for (let i = 0; i < n * 3 && out.length < n; i++) {
    const c = generateContract(state, graph, systemId, rng, { difficulty: rng.pick(pool), day: start });
    if (c && !out.some((o) => o.id === c.id)) out.push(c);
  }
  return out;
}

/** Days until this system's board changes. */
export const daysToRefresh = (day) => REFRESH_DAYS - ((Math.max(1, day) - 1) % REFRESH_DAYS);
