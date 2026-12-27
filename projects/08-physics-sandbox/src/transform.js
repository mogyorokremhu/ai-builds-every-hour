// Transform: rigid transform = rotation + translation (p' = R * p + position).
import { rot, mul, mulInv, rotate, rotateInv, inverse as rotInverse, angleOf } from './rot2.js';

/** Create a transform from a position {x,y} and an angle in radians. */
export function xf(position = { x: 0, y: 0 }, angle = 0) {
  return { p: { x: position.x, y: position.y }, q: rot(angle) };
}
export const identity = () => ({ p: { x: 0, y: 0 }, q: { s: 0, c: 1 } });

/** Local point -> world point. */
export function apply(t, v) {
  const r = rotate(t.q, v);
  return { x: r.x + t.p.x, y: r.y + t.p.y };
}
/** World point -> local point (inverse of apply). */
export function applyInv(t, v) {
  return rotateInv(t.q, { x: v.x - t.p.x, y: v.y - t.p.y });
}
/** Rotate a direction vector only (no translation). */
export const applyVector = (t, v) => rotate(t.q, v);
export const applyVectorInv = (t, v) => rotateInv(t.q, v);

/** Inverse transform, so that apply(inverse(t), apply(t, v)) == v. */
export function inverse(t) {
  const q = rotInverse(t.q);
  const p = rotate(q, t.p);
  return { p: { x: -p.x, y: -p.y }, q };
}
/** Compose: apply b first, then a (a * b). */
export function compose(a, b) {
  const p = rotate(a.q, b.p);
  return { p: { x: p.x + a.p.x, y: p.y + a.p.y }, q: mul(a.q, b.q) };
}
/** Relative transform a^-1 * b (b expressed in a's local frame). */
export function composeInv(a, b) {
  return {
    p: rotateInv(a.q, { x: b.p.x - a.p.x, y: b.p.y - a.p.y }),
    q: mulInv(a.q, b.q),
  };
}
export const angle = (t) => angleOf(t.q);
export function equals(a, b, eps = 1e-9) {
  return Math.abs(a.p.x - b.p.x) <= eps && Math.abs(a.p.y - b.p.y) <= eps &&
    Math.abs(a.q.s - b.q.s) <= eps && Math.abs(a.q.c - b.q.c) <= eps;
}
