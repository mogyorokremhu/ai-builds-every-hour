// Cache-friendly constraint ordering (task 18.4).
// Sequential-impulse solvers touch two bodies per contact. Ordering contacts so consecutive ones share
// bodies (and bodies are visited in index order) keeps body data hot in cache. Ordering never changes
// the set of constraints, only the sweep order, so results stay deterministic for a given order.

const uidOf = (b) => (b.uid !== undefined ? b.uid : b.id);

/** Canonical pair key: smaller body id first, as a [lo, hi] tuple. */
export function pairKey(c) {
  const a = uidOf(c.bodyA), b = uidOf(c.bodyB);
  return a < b ? [a, b] : [b, a];
}

/** Sort by (lo, hi) body id: all contacts of the lowest body come first. Returns a new array. */
export function orderByBodyPair(contacts) {
  return contacts
    .map((c, i) => ({ c, k: pairKey(c), i }))
    .sort((p, q) => p.k[0] - q.k[0] || p.k[1] - q.k[1] || p.i - q.i)
    .map((p) => p.c);
}

/** Greedy chain: start at the first contact, then repeatedly pick an unused contact sharing a body
 *  with the last one (lowest original index wins), falling back to the next unused one. */
export function orderGreedyChain(contacts) {
  const n = contacts.length;
  const used = new Array(n).fill(false);
  const byBody = new Map();
  contacts.forEach((c, i) => {
    for (const id of pairKey(c)) {
      if (!byBody.has(id)) byBody.set(id, []);
      byBody.get(id).push(i);
    }
  });
  const out = [];
  let cursor = 0, last = -1;
  while (out.length < n) {
    let pick = -1;
    if (last >= 0) {
      for (const id of pairKey(contacts[last])) {
        for (const i of byBody.get(id)) if (!used[i] && (pick < 0 || i < pick)) pick = i;
      }
    }
    if (pick < 0) { while (used[cursor]) cursor++; pick = cursor; }
    used[pick] = true; out.push(contacts[pick]); last = pick;
  }
  return out;
}

/** Bottom-up stacking order: contacts whose lower body sits lower (larger y, y-down) solve first.
 *  `yOf(body)` defaults to body.pos.y. Good for stacks: support propagates upward in one sweep. */
export function orderBottomUp(contacts, yOf = (b) => b.pos.y) {
  return contacts
    .map((c, i) => ({ c, y: Math.max(yOf(c.bodyA), yOf(c.bodyB)), i }))
    .sort((p, q) => q.y - p.y || p.i - q.i)
    .map((p) => p.c);
}

/** Locality score: total jump in body ids between consecutive constraints (lower is better) and
 *  the count of consecutive pairs that share a body. */
export function localityScore(contacts) {
  let jump = 0, shared = 0;
  for (let i = 1; i < contacts.length; i++) {
    const a = pairKey(contacts[i - 1]), b = pairKey(contacts[i]);
    jump += Math.abs(b[0] - a[0]) + Math.abs(b[1] - a[1]);
    if (a[0] === b[0] || a[0] === b[1] || a[1] === b[0] || a[1] === b[1]) shared++;
  }
  return { jump, shared, pairs: Math.max(0, contacts.length - 1) };
}

/** Apply a named strategy ('pair' | 'chain' | 'bottomUp' | 'none'). */
export function orderContacts(contacts, strategy = 'pair', opts = {}) {
  switch (strategy) {
    case 'pair': return orderByBodyPair(contacts);
    case 'chain': return orderGreedyChain(contacts);
    case 'bottomUp': return orderBottomUp(contacts, opts.yOf);
    case 'none': return contacts.slice();
    default: throw new Error(`unknown ordering strategy: ${strategy}`);
  }
}
