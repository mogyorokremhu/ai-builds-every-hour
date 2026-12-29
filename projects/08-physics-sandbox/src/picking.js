// Mouse picking 9.1: screen point -> world point -> body + local grab anchor, plus hover tracking.
import { pickBody } from './queries.js';
import { applyInv } from './transform.js';
import { STATIC } from './body.js';

/** Convert a screen point (canvas pixels) to a world point using the camera. */
export const screenToWorldPoint = (camera, sx, sy) => camera.screenToWorld({ x: sx, y: sy });

/**
 * Pick the body under a screen point.
 * opts.skipStatic: ignore static bodies (default false); opts.filter(body, shape) for custom rules.
 * Returns { body, world, local } or null; `local` is the hit point in the body's local frame
 * (the anchor a mouse joint should grab).
 */
export function pickAtScreen(world, camera, sx, sy, opts = {}) {
  const p = screenToWorldPoint(camera, sx, sy);
  const skip = opts.skipStatic;
  const filter = (b, s) => (!skip || b.type !== STATIC) && (!opts.filter || opts.filter(b, s));
  const body = pickBody(world, p, { filter });
  if (!body) return null;
  return { body, world: p, local: applyInv(body.xf, p) };
}

/** Tracks the hovered body across pointer moves and reports changes. */
export class HoverTracker {
  constructor(opts = {}) { this.opts = opts; this.hovered = null; }

  /** Update from a pointer position; returns { changed, body } (body null when over empty space). */
  update(world, camera, sx, sy) {
    const hit = pickAtScreen(world, camera, sx, sy, this.opts);
    const body = hit ? hit.body : null;
    const changed = body !== this.hovered;
    this.hovered = body;
    return { changed, body };
  }

  /** Forget the hover (pointer left the canvas or the body was removed). */
  clear() { const had = this.hovered !== null; this.hovered = null; return had; }
}
