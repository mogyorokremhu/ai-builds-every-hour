// Seeded deterministic RNG (mulberry32) plus helpers used by tests, demos and scene generators.

/** Create a generator; call it to get floats in [0, 1). Same seed => same sequence. */
export function mulberry32(seed) {
  let a = seed >>> 0;
  const next = () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  return next;
}

/** Float in [lo, hi). */
export const range = (rng, lo, hi) => lo + (hi - lo) * rng();
/** Integer in [lo, hi] inclusive. */
export const int = (rng, lo, hi) => lo + Math.floor(rng() * (hi - lo + 1));
/** Random element of a non-empty array. */
export const pick = (rng, arr) => arr[Math.floor(rng() * arr.length)];
/** Uniform random unit vector. */
export function unitVector(rng) {
  const a = rng() * Math.PI * 2;
  return { x: Math.cos(a), y: Math.sin(a) };
}
/** Uniform random point inside an AABB-like {min,max}. */
export const pointIn = (rng, box) => ({
  x: range(rng, box.min.x, box.max.x),
  y: range(rng, box.min.y, box.max.y),
});
/** In-place Fisher-Yates shuffle; returns the array. */
export function shuffle(rng, arr) {
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(rng() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}
