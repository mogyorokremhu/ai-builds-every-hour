// Rot2: a rotation stored as cached sin/cos so repeated rotations avoid trig.

/** Create a rotation from an angle in radians. */
export function rot(angle = 0) {
  return { s: Math.sin(angle), c: Math.cos(angle) };
}
export const IDENTITY = Object.freeze({ s: 0, c: 1 });

/** Angle in (-pi, pi]. */
export const angleOf = (r) => Math.atan2(r.s, r.c);
/** Rotate vector v by r. */
export const rotate = (r, v) => ({ x: r.c * v.x - r.s * v.y, y: r.s * v.x + r.c * v.y });
/** Rotate vector v by the inverse of r. */
export const rotateInv = (r, v) => ({ x: r.c * v.x + r.s * v.y, y: -r.s * v.x + r.c * v.y });
/** Inverse rotation. */
export const inverse = (r) => ({ s: -r.s, c: r.c });
/** Compose: apply b first, then a (a * b). */
export const mul = (a, b) => ({ s: a.s * b.c + a.c * b.s, c: a.c * b.c - a.s * b.s });
/** Relative rotation a^-1 * b. */
export const mulInv = (a, b) => ({ s: a.c * b.s - a.s * b.c, c: a.c * b.c + a.s * b.s });
/** Re-normalise to counter float drift after many compositions. */
export function normalized(r) {
  const m = Math.hypot(r.s, r.c) || 1;
  return { s: r.s / m, c: r.c / m };
}
/** Integrate by angular velocity w over dt (small-angle, then renormalise). */
export function integrate(r, w, dt) {
  const a = w * dt;
  return normalized({ s: r.s + a * r.c, c: r.c - a * r.s });
}
/** Normalised lerp between rotations, for render interpolation. */
export function nlerp(a, b, t) {
  return normalized({ s: a.s + (b.s - a.s) * t, c: a.c + (b.c - a.c) * t });
}
