// Cxkk: Vx = random byte AND kk. The RNG is injectable (machine.rng) so tests are deterministic.

/** Small seedable PRNG (mulberry32) returning bytes. */
export function seededRng(seed = 1) {
  let s = seed >>> 0;
  return () => {
    s = (s + 0x6d2b79f5) >>> 0;
    let t = s;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) & 0xff;
  };
}

export const randomOps = {
  RND(m, d) {
    m.cpu.setV(d.x, m.rng() & d.kk);
  },
};
