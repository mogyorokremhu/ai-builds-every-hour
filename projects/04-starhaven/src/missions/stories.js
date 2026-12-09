// Story chains: three hand-written multi-step arcs. Each step is a goto / deliver / hunt objective;
// destination systems are picked deterministically from the jump graph when a chain is started, so
// every chain is always completable. Progress lives in `state.stories` = { active: [], done: [] }.
import { RNG } from '../core/rng.js';
import { buildJumpGraph } from '../world/jumps.js';
import { candidateTargets } from './contracts.js';
import { addCargo, removeCargo, freeVolume } from '../ship/hold.js';
import { ensureShip } from '../ship/overview.js';
import { changeRep } from '../factions/reputation.js';
import { addLog } from '../core/state.js';
import { grantModule, STORY_MODULES } from './rewards.js';

/** Step kinds: goto (just arrive), deliver (carry goods, hand over on arrival), hunt (kill, then arrive). */
export const CHAINS = [
  {
    id: 'lost-signal', title: 'The Lost Signal', giver: 'sylvari',
    intro: 'A Sylvari researcher asks you to trace a repeating signal that predates the jump gates.',
    steps: [
      { kind: 'goto', jumps: [1, 3], text: 'Follow the signal to its first relay.', credits: 150, rep: 1 },
      { kind: 'deliver', jumps: [1, 3], goodId: 'electron', qty: 4, text: 'Carry decoder parts to the next relay.', credits: 250, rep: 1 },
      { kind: 'goto', jumps: [2, 4], text: 'Listen at the third relay for the full message.', credits: 300, rep: 2 },
      { kind: 'goto', jumps: [1, 3], text: 'Return the recording to the researcher\'s lab.', credits: 700, rep: 4, final: true },
    ],
  },
  {
    id: 'ghost-fleet', title: 'Ghost Fleet', giver: 'kharn',
    intro: 'The Dominion wants raiders flying stolen colours hunted down before the border cracks.',
    steps: [
      { kind: 'goto', jumps: [1, 3], text: 'Scout the raiders\' last known anchorage.', credits: 200, rep: 1 },
      { kind: 'hunt', jumps: [1, 3], target: 'pirate', text: 'Destroy a raider and report to the garrison.', credits: 450, rep: 2 },
      { kind: 'deliver', jumps: [2, 4], goodId: 'weapons', qty: 3, text: 'Hand captured guns to the Dominion quartermaster.', credits: 400, rep: 2 },
      { kind: 'hunt', jumps: [1, 3], target: 'pirate', text: 'Break the raider captain at the final redoubt.', credits: 600, rep: 3 },
      { kind: 'goto', jumps: [1, 3], text: 'Report victory at the war council.', credits: 900, rep: 5, final: true },
    ],
  },
  {
    id: 'the-long-haul', title: 'The Long Haul', giver: 'guild',
    intro: 'The Guild is building a trade route nobody believes in. Prove them wrong, one stop at a time.',
    steps: [
      { kind: 'deliver', jumps: [1, 3], goodId: 'food', qty: 6, text: 'Stock the first waystation with food.', credits: 200, rep: 1 },
      { kind: 'deliver', jumps: [2, 4], goodId: 'machinery', qty: 4, text: 'Haul machinery to the second waystation.', credits: 350, rep: 1 },
      { kind: 'goto', jumps: [2, 4], text: 'Survey the far terminus.', credits: 300, rep: 1 },
      { kind: 'goto', jumps: [2, 4], text: 'Sign the charter at the Guild exchange.', credits: 800, rep: 4, final: true },
    ],
  },
];

export const getChain = (id) => CHAINS.find((c) => c.id === id) || null;

export function ensureStories(state) {
  if (!state.stories) state.stories = { active: [], done: [] };
  return state.stories;
}

function graphFor(state) {
  if (!state._graph || state._graphSeed !== state.seed) {
    Object.defineProperty(state, '_graph', { value: buildJumpGraph(state.galaxy), enumerable: false, writable: true, configurable: true });
    Object.defineProperty(state, '_graphSeed', { value: state.seed, enumerable: false, writable: true, configurable: true });
  }
  return state._graph;
}

/**
 * Pick one destination per step: each lies within the step's jump range of the previous stop.
 * Widens the range if the neighbourhood is empty. Returns an array of system ids, or null.
 */
export function planLocations(state, chain, startId) {
  const graph = graphFor(state);
  const rng = new RNG(`${state.seed}:story:${chain.id}:${startId}`);
  const locs = [];
  let from = startId;
  for (const step of chain.steps) {
    let [lo, hi] = step.jumps;
    let pool = [];
    for (let widen = 0; widen < 6 && !pool.length; widen++) pool = candidateTargets(graph, from, lo, hi + widen);
    if (!pool.length) return null;
    pool.sort((a, b) => (a.id < b.id ? -1 : 1));
    from = rng.pick(pool).id;
    locs.push(from);
  }
  return locs;
}

/** Chains the player can begin right now (station here, not active, not finished). */
export function availableChains(state) {
  const st = ensureStories(state);
  const sys = state.galaxy.systems.find((s) => s.id === state.player.location);
  if (!sys || !sys.stations || !sys.stations.length) return [];
  return CHAINS.filter((c) => !st.active.some((a) => a.chainId === c.id) && !st.done.includes(c.id));
}

/** Begin a chain at the current system. */
export function startChain(state, chainId) {
  const st = ensureStories(state);
  const chain = getChain(chainId);
  if (!chain) return { ok: false, reason: 'unknown chain' };
  if (st.done.includes(chainId)) return { ok: false, reason: 'already finished' };
  if (st.active.some((a) => a.chainId === chainId)) return { ok: false, reason: 'already active' };
  if (!availableChains(state).some((c) => c.id === chainId)) return { ok: false, reason: 'needs a station' };
  const locs = planLocations(state, chain, state.player.location);
  if (!locs) return { ok: false, reason: 'no route' };
  const run = { chainId, step: 0, locs, startedDay: state.day, hunted: false };
  const first = chain.steps[0];
  if (first.kind === 'deliver') {
    const ship = ensureShip(state.player);
    if (freeVolume(ship) < first.qty) return { ok: false, reason: 'not enough cargo space' };
    addCargo(ship, first.goodId, first.qty);
  }
  st.active.push(run);
  addLog(state, `Story begun: ${chain.title}`);
  return { ok: true, run };
}

/** Current objective of a run as plain data. */
export function currentStep(run) {
  const chain = getChain(run.chainId);
  const step = chain.steps[run.step];
  return { chain, step, index: run.step, total: chain.steps.length, target: run.locs[run.step] };
}

function loadStepCargo(state, run) {
  const step = getChain(run.chainId).steps[run.step];
  if (step && step.kind === 'deliver') addCargo(ensureShip(state.player), step.goodId, step.qty);
}

/** Report a kill; marks hunt steps for that ship kind as satisfied. Returns how many runs advanced. */
export function storyKill(state, kind) {
  let n = 0;
  for (const run of ensureStories(state).active) {
    const { step } = currentStep(run);
    if (step.kind === 'hunt' && !run.hunted && String(kind).includes(step.target)) { run.hunted = true; n++; }
  }
  return n;
}

/** Call on arrival: advances any run whose current step ends here. Returns [{chain, step, credits, rep, finished, module}]. */
export function storyArrive(state, systemId) {
  const st = ensureStories(state);
  const out = [];
  for (const run of [...st.active]) {
    for (;;) {
      const { chain, step, target } = currentStep(run);
      if (systemId !== target) break;
      if (step.kind === 'hunt' && !run.hunted) break;
      if (step.kind === 'deliver') {
        const ship = ensureShip(state.player);
        if ((ship.hold[step.goodId] || 0) < step.qty) break;
        removeCargo(ship, step.goodId, step.qty);
      }
      state.player.credits += step.credits;
      changeRep(state, chain.giver, step.rep);
      run.step++; run.hunted = false;
      const finished = run.step >= chain.steps.length;
      const module = step.final && STORY_MODULES[chain.id] ? grantModule(state, STORY_MODULES[chain.id]) : null;
      out.push({ chain, step, credits: step.credits, rep: step.rep, finished, module });
      addLog(state, `${chain.title}: ${step.text} (+${step.credits} cr)`);
      if (finished) {
        st.active = st.active.filter((r) => r !== run);
        st.done.push(chain.id);
        addLog(state, `Story complete: ${chain.title}`);
        break;
      }
      loadStepCargo(state, run);
      break; // one step per arrival, even if the next target equals this system
    }
  }
  return out;
}

/** Abandon a chain; it can be restarted later. Held story cargo is dumped. */
export function abandonChain(state, chainId) {
  const st = ensureStories(state);
  const run = st.active.find((r) => r.chainId === chainId);
  if (!run) return { ok: false, reason: 'not active' };
  const step = getChain(chainId).steps[run.step];
  if (step.kind === 'deliver') {
    const ship = ensureShip(state.player);
    const have = ship.hold[step.goodId] || 0;
    if (have) removeCargo(ship, step.goodId, Math.min(have, step.qty));
  }
  st.active = st.active.filter((r) => r !== run);
  return { ok: true };
}
