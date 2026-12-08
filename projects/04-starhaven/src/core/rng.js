// Seeded RNG (mulberry32) with helpers. Deterministic: same seed -> same sequence.

/** Hash any string/number seed into a 32-bit unsigned integer (FNV-1a style). */
export function hashSeed(seed) {
  const s = String(seed);
  let h = 2166136261 >>> 0;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = Math.imul(h, 16777619) >>> 0;
  }
  return h >>> 0;
}

export class RNG {
  constructor(seed = 1) {
    this.state = hashSeed(seed);
  }

  /** Float in [0, 1). */
  next() {
    this.state = (this.state + 0x6d2b79f5) >>> 0;
    let t = this.state;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  }

  /** Integer in [min, max] inclusive. */
  int(min, max) {
    return min + Math.floor(this.next() * (max - min + 1));
  }

  /** Float in [min, max). */
  float(min = 0, max = 1) {
    return min + this.next() * (max - min);
  }

  /** True with probability p. */
  chance(p) {
    return this.next() < p;
  }

  /** Uniformly pick an element of an array. */
  pick(arr) {
    if (!arr.length) throw new Error('pick from empty array');
    return arr[Math.floor(this.next() * arr.length)];
  }

  /** Pick from [[item, weight], ...] proportionally to weight. */
  weighted(entries) {
    const total = entries.reduce((a, e) => a + e[1], 0);
    if (!(total > 0)) throw new Error('weights must sum to > 0');
    let r = this.next() * total;
    for (const [item, w] of entries) {
      if ((r -= w) < 0) return item;
    }
    return entries[entries.length - 1][0];
  }

  /** Fisher-Yates shuffle; returns a new array. */
  shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(this.next() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  /** Normally distributed number (Box-Muller). */
  gaussian(mean = 0, sd = 1) {
    let u = 0;
    while (u === 0) u = this.next();
    const v = this.next();
    return mean + sd * Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
  }

  /** Independent child generator derived from this one and a label. */
  fork(label) {
    return new RNG(`${this.state}:${label}`);
  }
}
