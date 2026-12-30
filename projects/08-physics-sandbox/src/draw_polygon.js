// Draw-polygon tool: click to add vertices, the shape must stay convex, click the first vertex (or finish) to close.
import { isConvex, area, signedArea } from './polygon.js';
import { polygon } from './polyshape.js';
import { createBody } from './body.js';

const snapTo = (v, g) => (g > 0 ? Math.round(v / g) * g + 0 : v);

/** True when appending `pt` keeps the (open) vertex list convex when closed, simple and non-degenerate. */
export function canAppend(pts, pt) {
  const next = [...pts, pt];
  if (next.length < 3) return true;
  if (Math.abs(signedArea(next)) < 1e-9) return false;
  return isConvex(next);
}

export class DrawPolygonTool {
  constructor({ grid = 0.5, maxVerts = 16, closeRadius = 0.3, minArea = 0.01 } = {}) {
    Object.assign(this, { grid, maxVerts, closeRadius, minArea });
    this.points = [];
    this.hover = null;
    this.reason = null; // last rejection reason, for UI feedback
  }

  /** Move the preview cursor; returns the snapped point. */
  move(world) {
    this.hover = { x: snapTo(world.x, this.grid), y: snapTo(world.y, this.grid) };
    return this.hover;
  }

  /** True when `world` is near enough to the first vertex to close the shape. */
  nearStart(world) {
    if (this.points.length < 3) return false;
    return Math.hypot(world.x - this.points[0].x, world.y - this.points[0].y) <= this.closeRadius;
  }

  /** Click: add a vertex, or close/finish. Returns {status, body?}. status: added | rejected | closed. */
  click(world, opts = {}) {
    if (this.nearStart(world)) return this.finish(opts);
    const pt = { x: snapTo(world.x, this.grid), y: snapTo(world.y, this.grid) };
    this.reason = null;
    const last = this.points[this.points.length - 1];
    if (last && last.x === pt.x && last.y === pt.y) { this.reason = 'duplicate'; return { status: 'rejected', reason: this.reason }; }
    if (this.points.length >= this.maxVerts) { this.reason = 'too-many'; return { status: 'rejected', reason: this.reason }; }
    if (!canAppend(this.points, pt)) { this.reason = 'not-convex'; return { status: 'rejected', reason: this.reason }; }
    this.points.push(pt);
    return { status: 'added', count: this.points.length };
  }

  /** Remove the last vertex (Backspace). */
  undo() { return this.points.pop() ?? null; }

  cancel() { this.points = []; this.hover = null; this.reason = null; }

  /** Close the polygon into a dynamic body positioned at its centroid. */
  finish({ type = 'dynamic', ...bodyOpts } = {}) {
    if (this.points.length < 3) { this.reason = 'too-few'; return { status: 'rejected', reason: this.reason }; }
    if (area(this.points) < this.minArea) { this.reason = 'too-small'; return { status: 'rejected', reason: this.reason }; }
    const shape = polygon(this.points, this.maxVerts);
    const c = shape.center;
    const local = polygon(shape.verts.map((p) => ({ x: p.x - c.x, y: p.y - c.y })), this.maxVerts);
    const body = createBody({ type, position: { x: c.x, y: c.y }, shapes: [local], ...bodyOpts });
    this.cancel();
    return { status: 'closed', body };
  }

  /** Preview geometry: placed vertices, hover point and whether the hover would be accepted. */
  preview() {
    const ok = this.hover ? canAppend(this.points, this.hover) : true;
    return { points: this.points.slice(), hover: this.hover, valid: ok };
  }
}

/** Draw the in-progress polygon in world space (camera supplies worldToScreen). */
export function drawPolygonPreview(ctx, tool, camera) {
  const { points, hover, valid } = tool.preview();
  if (!points.length) return;
  const s = (p) => camera.worldToScreen(p);
  ctx.save();
  ctx.lineWidth = 2;
  ctx.strokeStyle = valid ? '#4ade80' : '#f87171';
  ctx.beginPath();
  points.forEach((p, i) => { const q = s(p); i ? ctx.lineTo(q.x, q.y) : ctx.moveTo(q.x, q.y); });
  if (hover) { const q = s(hover); ctx.lineTo(q.x, q.y); }
  ctx.stroke();
  ctx.fillStyle = '#fff';
  for (const p of points) { const q = s(p); ctx.fillRect(q.x - 3, q.y - 3, 6, 6); }
  ctx.restore();
}
