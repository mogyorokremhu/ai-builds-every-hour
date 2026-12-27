// Vec2: tiny immutable-style 2D vector helpers on plain {x, y} objects.

/** Create a vector. */
export const vec = (x = 0, y = 0) => ({ x, y });
export const ZERO = Object.freeze(vec(0, 0));

export const add = (a, b) => ({ x: a.x + b.x, y: a.y + b.y });
export const sub = (a, b) => ({ x: a.x - b.x, y: a.y - b.y });
export const scale = (a, s) => ({ x: a.x * s, y: a.y * s });
export const neg = (a) => ({ x: -a.x, y: -a.y });
export const dot = (a, b) => a.x * b.x + a.y * b.y;
/** 2D scalar cross product (z component of the 3D cross). */
export const cross = (a, b) => a.x * b.y - a.y * b.x;
/** Cross of a scalar angular velocity w with vector a: w x a. */
export const crossSV = (w, a) => ({ x: -w * a.y, y: w * a.x });
/** Cross of vector a with scalar w: a x w. */
export const crossVS = (a, w) => ({ x: w * a.y, y: -w * a.x });
export const lengthSq = (a) => a.x * a.x + a.y * a.y;
export const length = (a) => Math.hypot(a.x, a.y);
export const distance = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
export const distanceSq = (a, b) => lengthSq(sub(a, b));
/** Unit vector; the zero vector stays zero. */
export function normalize(a) {
  const l = length(a);
  return l > 1e-12 ? { x: a.x / l, y: a.y / l } : { x: 0, y: 0 };
}
/** Counter-clockwise perpendicular. */
export const perp = (a) => ({ x: -a.y, y: a.x });
export const lerp = (a, b, t) => ({ x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t });
export const equals = (a, b, eps = 1e-9) => Math.abs(a.x - b.x) <= eps && Math.abs(a.y - b.y) <= eps;
/** Project a onto b. */
export function project(a, b) {
  const d = lengthSq(b);
  return d > 1e-18 ? scale(b, dot(a, b) / d) : { x: 0, y: 0 };
}
/** Reflect a about unit normal n. */
export const reflect = (a, n) => sub(a, scale(n, 2 * dot(a, n)));
export const clampLength = (a, max) => {
  const l = length(a);
  return l > max && l > 0 ? scale(a, max / l) : { x: a.x, y: a.y };
};
