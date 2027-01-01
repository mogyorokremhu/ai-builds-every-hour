// Phase 19.6: sandbox challenge cards. Short free-play goals ("stack 5 boxes", "keep 10 bodies awake for 5 s")
// drawn from a seeded deck and checked against a snapshot of the world that the sandbox feeds in each tick.

/** Small deterministic PRNG (mulberry32) so a seed always yields the same hand. */
export function makeRng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/**
 * Card catalogue. Each card has a `check(stats, state)` that returns progress in [0,1]; the card is done at 1.
 * `stats` = { bodyCount, stackHeight, maxSpeed, awakeCount, jointCount, totalEnergy, time, highestY }.
 * `state` is a per-card scratch object that survives between ticks (used by "hold for N seconds" cards).
 */
export const CARD_CATALOGUE = [
  { id: 'crowd', title: 'Crowd control', text: 'Have 20 bodies in the world', points: 1,
    check: (s) => Math.min(1, s.bodyCount / 20) },
  { id: 'tower', title: 'Skyscraper', text: 'Build a stack 6 bodies tall', points: 2,
    check: (s) => Math.min(1, s.stackHeight / 6) },
  { id: 'linked', title: 'Chain gang', text: 'Connect 8 joints', points: 2,
    check: (s) => Math.min(1, s.jointCount / 8) },
  { id: 'still', title: 'Zen garden', text: 'Keep everything asleep for 3 seconds', points: 2,
    check: (s, st) => {
      if (s.bodyCount > 0 && s.awakeCount === 0) st.held = (st.held ?? 0) + s.dt; else st.held = 0;
      return Math.min(1, st.held / 3);
    } },
  { id: 'speed', title: 'Need for speed', text: 'Get a body moving faster than 30 m/s', points: 1,
    check: (s) => Math.min(1, s.maxSpeed / 30) },
  { id: 'busy', title: 'Busy bees', text: 'Keep 10 bodies awake for 4 seconds', points: 3,
    check: (s, st) => {
      if (s.awakeCount >= 10) st.held = (st.held ?? 0) + s.dt; else st.held = 0;
      return Math.min(1, st.held / 4);
    } },
  { id: 'high', title: 'Sky high', text: 'Lift a body 15 m above the ground', points: 2,
    check: (s) => Math.min(1, s.highestY / 15) },
];

/** Draw `count` distinct cards from the catalogue using a seed. */
export function drawHand(seed, count = 3, catalogue = CARD_CATALOGUE) {
  if (count > catalogue.length) throw new Error('not enough cards');
  const rng = makeRng(seed);
  const pool = [...catalogue];
  const hand = [];
  while (hand.length < count) {
    const i = Math.floor(rng() * pool.length);
    const [card] = pool.splice(i, 1);
    hand.push({ card, progress: 0, done: false, state: {} });
  }
  return { seed, hand, score: 0, time: 0 };
}

/** Feed one tick of stats. Returns the ids of cards completed on this tick. */
export function updateCards(deck, stats, dt) {
  deck.time += dt;
  const finished = [];
  for (const slot of deck.hand) {
    if (slot.done) continue;
    slot.progress = Math.max(0, Math.min(1, slot.card.check({ ...stats, dt }, slot.state)));
    if (slot.progress >= 1) {
      slot.done = true;
      deck.score += slot.card.points;
      finished.push(slot.card.id);
    }
  }
  return finished;
}

/** Replace a card (for example a skipped one) with an unused card from the catalogue; costs one point. */
export function swapCard(deck, index, catalogue = CARD_CATALOGUE) {
  const slot = deck.hand[index];
  if (!slot) throw new Error('no such card');
  if (slot.done) return false;
  const used = new Set(deck.hand.map((s) => s.card.id));
  const fresh = catalogue.filter((c) => !used.has(c.id));
  if (fresh.length === 0) return false;
  const rng = makeRng(deck.seed + index + Math.floor(deck.time * 1000));
  deck.hand[index] = { card: fresh[Math.floor(rng() * fresh.length)], progress: 0, done: false, state: {} };
  deck.score = Math.max(0, deck.score - 1);
  return true;
}

export const allDone = (deck) => deck.hand.every((s) => s.done);

/** Text rendering of the hand, one line per card with a progress bar. */
export function renderHand(deck, width = 10) {
  return deck.hand.map((s) => {
    const fill = Math.round(s.progress * width);
    const bar = '#'.repeat(fill) + '.'.repeat(width - fill);
    return `${s.done ? '[x]' : '[ ]'} ${s.card.title.padEnd(16)} [${bar}] ${s.card.text} (+${s.card.points})`;
  });
}
