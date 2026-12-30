// Editor selection model 12.1: a set of selected body ids, click-select, highlight boxes and change events.
import { pickAtScreen } from './picking.js';
import { computeAABB } from './shapes.js';
import { union } from './aabb.js';
import { getBody } from './world.js';

/** Selection of body ids with a primary (most recently selected) body and change listeners. */
export class Selection {
  constructor() { this.ids = new Set(); this.primary = null; this.listeners = []; }

  /** Subscribe to changes; returns an unsubscribe function. */
  onChange(fn) { this.listeners.push(fn); return () => { this.listeners = this.listeners.filter((f) => f !== fn); }; }
  _emit() { for (const fn of this.listeners) fn(this); }

  has(id) { return this.ids.has(id); }
  get size() { return this.ids.size; }
  list() { return [...this.ids]; }

  /** Replace the selection with one id (or nothing when id is null). */
  set(id) {
    const same = this.ids.size === (id === null ? 0 : 1) && (id === null || this.ids.has(id));
    this.ids.clear();
    if (id !== null) this.ids.add(id);
    this.primary = id;
    if (!same) this._emit();
  }
  add(id) { if (this.ids.has(id)) { this.primary = id; return; } this.ids.add(id); this.primary = id; this._emit(); }
  remove(id) {
    if (!this.ids.delete(id)) return;
    if (this.primary === id) this.primary = this.ids.size ? [...this.ids].pop() : null;
    this._emit();
  }
  toggle(id) { if (this.ids.has(id)) this.remove(id); else this.add(id); }
  clear() { if (!this.ids.size) return; this.ids.clear(); this.primary = null; this._emit(); }

  /** Drop ids whose bodies no longer exist in the world. */
  prune(world) { for (const id of this.list()) if (!getBody(world, id)) this.remove(id); }
}

/**
 * Click-select at a screen point. Additive (shift) toggles the hit; otherwise the hit replaces
 * the selection and a miss clears it. Returns the picked body or null.
 */
export function selectAt(sel, world, camera, sx, sy, opts = {}) {
  const hit = pickAtScreen(world, camera, sx, sy, opts);
  if (!hit) { if (!opts.additive) sel.clear(); return null; }
  if (opts.additive) sel.toggle(hit.body.id); else sel.set(hit.body.id);
  return hit.body;
}

/** World-space AABB of all shapes of a body. */
export function bodyBounds(body) {
  let box = null;
  for (const sh of body.shapes) { const a = computeAABB(sh.shape, body.xf); box = box ? union(box, a) : a; }
  return box;
}

/** Highlight rectangles (screen space, padded) for every selected body; primary flagged. */
export function highlightRects(sel, world, camera, pad = 4) {
  const out = [];
  for (const id of sel.ids) {
    const b = getBody(world, id);
    const bb = b && bodyBounds(b);
    if (!bb) continue;
    const p0 = camera.worldToScreen({ x: bb.min.x, y: bb.max.y });
    const p1 = camera.worldToScreen({ x: bb.max.x, y: bb.min.y });
    const x = Math.min(p0.x, p1.x) - pad, y = Math.min(p0.y, p1.y) - pad;
    out.push({ id, x, y, w: Math.abs(p1.x - p0.x) + 2 * pad, h: Math.abs(p1.y - p0.y) + 2 * pad, primary: id === sel.primary });
  }
  return out;
}

/** Draw dashed highlight rectangles on a canvas-like context. */
export function drawSelection(ctx, sel, world, camera) {
  ctx.save();
  ctx.lineWidth = 2;
  ctx.setLineDash?.([6, 3]);
  for (const r of highlightRects(sel, world, camera)) {
    ctx.strokeStyle = r.primary ? '#ffb703' : '#8ecae6';
    ctx.strokeRect(r.x, r.y, r.w, r.h);
  }
  ctx.restore();
}
