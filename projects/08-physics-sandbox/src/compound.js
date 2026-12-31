// Compound bodies: build one body from several parts, each with its own local offset, angle and density.
import { createBody, addShape } from './body.js';
import { circle, box, massData, computeAABB } from './shapes.js';
import { apply } from './transform.js';

/** Offset a primitive shape by a local position and extra rotation (boxes only can rotate; circles just move). */
export function placeShape(shape, offset = { x: 0, y: 0 }, angle = 0) {
  const c = Math.cos(angle), s = Math.sin(angle);
  const rot = (p) => ({ x: p.x * c - p.y * s, y: p.x * s + p.y * c });
  if (shape.type === 'circle') {
    const p = rot(shape.center);
    return circle(shape.r, { x: p.x + offset.x, y: p.y + offset.y });
  }
  if (shape.type === 'box') {
    const p = rot(shape.center);
    return box(shape.hx, shape.hy, { x: p.x + offset.x, y: p.y + offset.y }, shape.angle + angle);
  }
  if (shape.verts) {
    return { ...shape, verts: shape.verts.map((v) => { const p = rot(v); return { x: p.x + offset.x, y: p.y + offset.y }; }) };
  }
  throw new TypeError(`cannot place shape of type ${shape.type}`);
}

/**
 * Create a compound body. parts: [{ shape, offset?, angle?, density? }].
 * Other opts are passed to createBody (position, angle, type, ...).
 */
export function createCompound(parts, opts = {}) {
  if (!parts || parts.length === 0) throw new RangeError('compound needs at least one part');
  const b = createBody({ ...opts, shapes: [] });
  for (const p of parts) addShape(b, placeShape(p.shape, p.offset, p.angle ?? 0), p.density ?? opts.density ?? 1);
  b.userData = { ...(opts.userData ?? {}), compound: true, partCount: parts.length };
  return b;
}

/** Per-part mass breakdown: [{ index, mass, fraction, center }] in body space. */
export function partMasses(b) {
  const mds = b.shapes.map(({ shape, density }) => massData(shape, density));
  const total = mds.reduce((a, m) => a + m.mass, 0) || 1;
  return mds.map((m, index) => ({ index, mass: m.mass, fraction: m.mass / total, center: { ...m.center } }));
}

/** Index of the part whose world AABB contains the world point, or -1. */
export function partAt(b, wp) {
  for (let i = b.shapes.length - 1; i >= 0; i--) {
    const box2 = computeAABB(b.shapes[i].shape, b.xf);
    if (wp.x >= box2.min.x && wp.x <= box2.max.x && wp.y >= box2.min.y && wp.y <= box2.max.y) return i;
  }
  return -1;
}

/** Common compound builders. */
export const compounds = {
  /** Dumbbell: two circles joined by a bar along x. */
  dumbbell(r = 0.3, spacing = 0.8, opts = {}) {
    return createCompound([
      { shape: circle(r), offset: { x: -spacing, y: 0 } },
      { shape: circle(r), offset: { x: spacing, y: 0 } },
      { shape: box(spacing, r * 0.2), density: 0.5 },
    ], opts);
  },
  /** T shape: horizontal bar over a vertical stem. */
  tee(w = 1, h = 1, t = 0.2, opts = {}) {
    return createCompound([
      { shape: box(w, t), offset: { x: 0, y: h } },
      { shape: box(t, h) },
    ], opts);
  },
  /** Plus shape. */
  cross(len = 1, t = 0.2, opts = {}) {
    return createCompound([{ shape: box(len, t) }, { shape: box(t, len) }], opts);
  },
};

/** World-space centre of mass of a compound (convenience). */
export const compoundCenter = (b) => apply(b.xf, b.localCenter);
