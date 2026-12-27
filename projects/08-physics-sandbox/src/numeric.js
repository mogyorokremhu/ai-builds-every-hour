// Small numeric helpers.
export const EPS = 1e-9;
export const clamp = (x, lo, hi) => (x < lo ? lo : x > hi ? hi : x);
export const approx = (a, b, eps = EPS) => Math.abs(a - b) <= eps * Math.max(1, Math.abs(a), Math.abs(b));
/** Wrap an angle into (-pi, pi]. */
export function wrapAngle(a) {
  const t = Math.PI * 2;
  let r = a - t * Math.floor((a + Math.PI) / t);
  if (r <= -Math.PI) r += t;
  return r;
}
/** Hermite smoothstep between edges e0 and e1. */
export function smoothstep(e0, e1, x) {
  const t = clamp((x - e0) / (e1 - e0), 0, 1);
  return t * t * (3 - 2 * t);
}
export const lerp = (a, b, t) => a + (b - a) * t;
/** Inverse lerp: where x sits between a and b (unclamped). */
export const invLerp = (a, b, x) => (x - a) / (b - a);
/** Move a toward b by at most d. */
export const approach = (a, b, d) => (Math.abs(b - a) <= d ? b : a + Math.sign(b - a) * d);
