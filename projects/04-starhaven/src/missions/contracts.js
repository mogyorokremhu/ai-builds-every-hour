// Contract generator: delivery, courier, bounty, exploration and escort jobs.
// Every contract is JSON-serialisable and guaranteed solvable: its route exists in the jump
// graph and the deadline leaves slack over the fastest travel time.
import { RNG } from '../core/rng.js';
import { GOODS } from '../economy/goods.js';
import { planRoute } from '../world/routes.js';

export const CONTRACT_TYPES = ['delivery', 'courier', 'bounty', 'exploration', 'escort'];

/** Per-type tuning: reward per jump, deadline slack multiplier, base pay. */
export const TYPE_RULES = {
  delivery:    { base: 120, perJump: 90,  slack: 2.0, minJumps: 1, maxJumps: 6 },
  courier:     { base: 80,  perJump: 70,  slack: 1.4, minJumps: 1, maxJumps: 5 },
  bounty:      { base: 250, perJump: 60,  slack: 2.5, minJumps: 1, maxJumps: 4 },
  exploration: { base: 150, perJump: 110, slack: 3.0, minJumps: 2, maxJumps: 7 },
  escort:      { base: 200, perJump: 130, slack: 1.8, minJumps: 2, maxJumps: 5 },
};

export const DIFFICULTIES = ['easy', 'normal', 'hard', 'deadly'];
export const DIFFICULTY_MULT = { easy: 1, normal: 1.4, hard: 2, deadly: 3 };

const CARGO = GOODS.filter((g) => g.legality !== 'contraband');

/** Reward in credits for a contract of `type` over `jumps` jumps at a difficulty. */
export function rewardFor(type, jumps, difficulty) {
  const r = TYPE_RULES[type];
  if (!r) throw new Error(`unknown contract type ${type}`);
  const m = DIFFICULTY_MULT[difficulty];
  if (!m) throw new Error(`unknown difficulty ${difficulty}`);
  return Math.round((r.base + r.perJump * jumps) * m / 5) * 5;
}

/** Deadline in days from acceptance: fastest travel time times slack (harder = tighter), min 3. */
export function deadlineFor(type, travelDays, difficulty) {
  const tight = { easy: 1.25, normal: 1, hard: 0.85, deadly: 0.75 }[difficulty];
  const slack = Math.max(1.15, TYPE_RULES[type].slack * tight);
  return Math.max(3, Math.ceil(travelDays * slack) + 1);
}

/** Systems reachable from `from` with a route of minJumps..maxJumps jumps. */
export function candidateTargets(graph, from, minJumps, maxJumps) {
  const out = [];
  for (const id of graph.adj.keys()) {
    if (id === from) continue;
    const route = planRoute(graph, from, id, 'time');
    if (route && route.jumps >= minJumps && route.jumps <= maxJumps) out.push({ id, route });
  }
  return out;
}

/**
 * Generate one contract offered at system `from`. Returns null when no destination fits.
 * `opts`: { type, difficulty, day }.
 */
export function generateContract(state, graph, from, rng, opts = {}) {
  const type = opts.type || rng.pick(CONTRACT_TYPES);
  const difficulty = opts.difficulty || rng.weighted([['easy', 4], ['normal', 3], ['hard', 2], ['deadly', 1]]);
  const rules = TYPE_RULES[type];
  const targets = candidateTargets(graph, from, rules.minJumps, rules.maxJumps);
  if (!targets.length) return null;
  const t = rng.pick(targets);
  const day = opts.day ?? state.day;
  const origin = state.galaxy.systems[from];
  const dest = state.galaxy.systems[t.id];
  const c = {
    id: `c${day}-${from}-${rng.int(1000, 9999)}`,
    type, difficulty, from, to: t.id,
    issuer: origin.owner,
    jumps: t.route.jumps,
    travelDays: t.route.days,
    fuelNeeded: t.route.fuel,
    deadline: deadlineFor(type, t.route.days, difficulty),
    reward: rewardFor(type, t.route.jumps, difficulty),
    status: 'offered',
    offeredDay: day,
  };
  if (type === 'delivery') {
    const g = rng.pick(CARGO);
    c.goodId = g.id;
    c.qty = rng.int(2, 8) * (difficulty === 'easy' ? 1 : 2);
    c.title = `Deliver ${c.qty} ${g.name} to ${dest.name}`;
  } else if (type === 'courier') {
    c.title = `Courier sealed package to ${dest.name}`;
  } else if (type === 'bounty') {
    c.targetShip = rng.pick(['pirate raider', 'smuggler', 'rogue drone', 'deserter']);
    c.title = `Hunt a ${c.targetShip} near ${dest.name}`;
  } else if (type === 'exploration') {
    c.title = `Survey ${dest.name} and report back`;
    c.returnTo = from;
  } else {
    c.escortShip = rng.pick(['freighter', 'pilgrim barge', 'mining tug']);
    c.title = `Escort a ${c.escortShip} to ${dest.name}`;
  }
  return c;
}
