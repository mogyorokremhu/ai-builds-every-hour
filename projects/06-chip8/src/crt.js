// CRT effect: scanlines, phosphor glow halo and an edge vignette drawn on top of a CanvasRenderer.
// Works with any ctx offering fillStyle, globalAlpha and fillRect(), so it is testable under Node.
import { litRuns } from './canvas-renderer.js';
import { hexToRgb } from './themes.js';

export const CRT_DEFAULTS = Object.freeze({ scanlines: 0.35, glow: 0.18, vignette: 0.4, glowRadius: 1 });

/** Merge and validate options (all strengths are 0..1, glowRadius a whole number of cells 0..3). */
export function crtOptions(opts = {}) {
  const o = { ...CRT_DEFAULTS, ...opts };
  for (const k of ['scanlines', 'glow', 'vignette']) {
    if (typeof o[k] !== 'number' || !(o[k] >= 0 && o[k] <= 1)) throw new RangeError(`${k} must be 0..1`);
  }
  if (!Number.isInteger(o.glowRadius) || o.glowRadius < 0 || o.glowRadius > 3) throw new RangeError('glowRadius must be 0..3');
  return o;
}

/** Dark horizontal lines: one every `scale` pixels, thickness a third of a cell. */
export function scanlineRects(width, height, scale) {
  const thick = Math.max(1, Math.round(scale / 3));
  const rects = [];
  for (let y = scale - thick; y < height; y += scale) rects.push({ x: 0, y, w: width, h: Math.min(thick, height - y) });
  return rects;
}

/** Vignette as concentric dark frames: [{x, y, w, h, alpha}] drawn as 4 strips per ring. */
export function vignetteStrips(width, height, strength, rings = 4) {
  const strips = [];
  if (strength <= 0) return strips;
  const step = Math.max(1, Math.floor(Math.min(width, height) / 40));
  for (let i = 0; i < rings; i++) {
    const d = i * step, t = step;
    const alpha = strength * (1 - i / rings) * 0.5;
    strips.push({ x: d, y: d, w: width - 2 * d, h: t, alpha });
    strips.push({ x: d, y: height - d - t, w: width - 2 * d, h: t, alpha });
    strips.push({ x: d, y: d + t, w: t, h: height - 2 * d - 2 * t, alpha });
    strips.push({ x: width - d - t, y: d + t, w: t, h: height - 2 * d - 2 * t, alpha });
  }
  return strips;
}

/** Glow halos: each lit run grown by `radius` cells, in pixels. */
export function glowRects(display, scale, radius) {
  if (radius <= 0) return [];
  return litRuns(display).map((r) => ({
    x: (r.x - radius) * scale, y: (r.y - radius) * scale,
    w: (r.w + 2 * radius) * scale, h: (1 + 2 * radius) * scale,
  }));
}

/** Wraps a CanvasRenderer; call `render(display)` instead of renderer.render(). */
export class CrtEffect {
  constructor(renderer, opts = {}) {
    this.renderer = renderer;
    this.enabled = true;
    this.options = crtOptions(opts);
    this.overlays = 0;
  }

  configure(opts) { this.options = crtOptions({ ...this.options, ...opts }); this.renderer.forceNext = true; }

  setEnabled(on) { this.enabled = !!on; this.renderer.forceNext = true; }

  /** Render the frame and, when it was repainted, lay the effect over it. Returns true if drawn. */
  render(display, force = false) {
    const lit = this.enabled ? this.#glowSource(display) : null;
    const drew = this.renderer.render(display, force);
    if (!drew || !this.enabled) return drew;
    const { ctx, scale, width, height } = this.renderer;
    const o = this.options;
    const on = (this.renderer.colors && this.renderer.colors.on) || '#ffffff';
    const prev = ctx.globalAlpha;
    if (o.glow > 0 && lit.length) {
      const [r, g, b] = hexToRgb(on);
      ctx.fillStyle = `rgb(${r},${g},${b})`;
      ctx.globalAlpha = o.glow;
      for (const q of lit) ctx.fillRect(q.x, q.y, q.w, q.h);
    }
    if (o.scanlines > 0) {
      ctx.fillStyle = '#000000';
      ctx.globalAlpha = o.scanlines;
      for (const q of scanlineRects(width, height, scale)) ctx.fillRect(q.x, q.y, q.w, q.h);
    }
    ctx.fillStyle = '#000000';
    for (const q of vignetteStrips(width, height, o.vignette)) {
      ctx.globalAlpha = q.alpha;
      ctx.fillRect(q.x, q.y, q.w, q.h);
    }
    ctx.globalAlpha = prev === undefined ? 1 : prev;
    this.overlays++;
    return true;
  }

  #glowSource(display) {
    return glowRects(display, this.renderer.scale, this.options.glowRadius);
  }
}
