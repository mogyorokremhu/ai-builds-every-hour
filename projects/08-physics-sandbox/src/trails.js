// Body trails and a motion-blur toggle for the canvas renderer.

/** Ring-buffer trail store: remembers the last `maxPoints` positions per body id. */
export class TrailStore {
  constructor(maxPoints = 60, minDistance = 0.05) {
    this.maxPoints = maxPoints;
    this.minDistance = minDistance;
    this.trails = new Map();
    this.enabled = true;
  }

  /** Record a position; skips points closer than minDistance to the last one. */
  record(id, x, y) {
    if (!this.enabled) return false;
    let t = this.trails.get(id);
    if (!t) { t = []; this.trails.set(id, t); }
    const last = t[t.length - 1];
    if (last && Math.hypot(x - last.x, y - last.y) < this.minDistance) return false;
    t.push({ x, y });
    if (t.length > this.maxPoints) t.shift();
    return true;
  }

  /** Record every body of a world (expects world.bodies with id and position {x,y}). */
  recordWorld(world) {
    for (const b of world.bodies) {
      const p = b.position ?? b.pos;
      if (p) this.record(b.id, p.x, p.y);
    }
  }

  get(id) { return this.trails.get(id) ?? []; }
  remove(id) { this.trails.delete(id); }
  clear() { this.trails.clear(); }
  toggle() { this.enabled = !this.enabled; if (!this.enabled) this.clear(); return this.enabled; }
}

/** Draw one trail as a fading polyline (older segments more transparent). */
export function drawTrail(ctx, camera, points, color = '#6cf', width = 2) {
  if (points.length < 2) return 0;
  ctx.lineWidth = width;
  ctx.strokeStyle = color;
  const prev = ctx.globalAlpha;
  for (let i = 1; i < points.length; i++) {
    const a = camera.worldToScreen(points[i - 1]);
    const b = camera.worldToScreen(points[i]);
    ctx.globalAlpha = (i / points.length) * 0.8;
    ctx.beginPath();
    ctx.moveTo(a.x, a.y);
    ctx.lineTo(b.x, b.y);
    ctx.stroke();
  }
  ctx.globalAlpha = prev;
  return points.length - 1;
}

/** Motion-blur toggle: instead of clearing, paint a translucent background so old frames fade. */
export class MotionBlur {
  constructor(strength = 0.35) { this.enabled = false; this.strength = strength; }
  toggle() { this.enabled = !this.enabled; return this.enabled; }
  /** Alpha of the veil painted each frame (1 = full clear). */
  clearAlpha() { return this.enabled ? 1 - Math.min(0.95, Math.max(0, this.strength)) : 1; }
  /** Clear or fade the frame. */
  beginFrame(ctx, width, height, bg = '#12151c') {
    const prev = ctx.globalAlpha;
    ctx.globalAlpha = this.clearAlpha();
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, width, height);
    ctx.globalAlpha = prev;
  }
}
