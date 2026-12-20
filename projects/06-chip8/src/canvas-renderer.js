// Canvas renderer: paints a Display onto a 2D context. Works with any object offering
// fillStyle, fillRect() — so it can be tested with a fake context under Node.
import { WIDTH, HEIGHT } from './display.js';
import { getPalette, makePalette, colourRuns } from './palette.js';

export const THEMES = {
  green: { on: '#33ff66', off: '#04120a' },
  amber: { on: '#ffb000', off: '#140c00' },
  mono: { on: '#ffffff', off: '#000000' },
  paper: { on: '#1b1b1b', off: '#e8e2d0' },
};

/** Horizontal runs of lit pixels: [{x, y, w}] — fewer fillRect calls than one per pixel. */
export function litRuns(display) {
  const runs = [];
  for (let y = 0; y < display.height; y++) {
    let x = 0;
    while (x < display.width) {
      if (!display.pixels[y * display.width + x]) { x++; continue; }
      const start = x;
      while (x < display.width && display.pixels[y * display.width + x]) x++;
      runs.push({ x: start, y, w: x - start });
    }
  }
  return runs;
}

export class CanvasRenderer {
  /** @param {{fillStyle: string, fillRect: Function}} ctx @param {{scale?: number, theme?: string}} [opts] */
  constructor(ctx, { scale = 10, theme = 'green' } = {}) {
    this.ctx = ctx;
    this.scale = scale;
    this.setTheme(theme);
    this.frames = 0;
  }

  setTheme(name) {
    if (!THEMES[name]) throw new RangeError(`unknown theme ${name}`);
    this.theme = name;
    this.colors = THEMES[name];
    this.forceNext = true;
  }

  /** Use a four-colour XO-CHIP palette (name or array of 4 '#rrggbb'); null returns to the two-colour theme. */
  setPalette(p) {
    this.palette = p == null ? null : Array.isArray(p) ? makePalette(p) : getPalette(p);
    this.forceNext = true;
  }

  get width() { return (this.cols ?? WIDTH) * this.scale; }
  get height() { return (this.rows ?? HEIGHT) * this.scale; }

  /** Paint the display if it changed (or `force`). Returns true when something was drawn. */
  render(display, force = false) {
    if (!display.dirty && !force && !this.forceNext) return false;
    this.cols = display.width;
    this.rows = display.height;
    const { ctx, scale } = this;
    if (this.palette) {
      ctx.fillStyle = this.palette[0];
      ctx.fillRect(0, 0, this.width, this.height);
      const byColour = colourRuns(display);
      for (const c of [1, 2, 3]) {
        ctx.fillStyle = this.palette[c];
        for (const r of byColour[c]) ctx.fillRect(r.x * scale, r.y * scale, r.w * scale, scale);
      }
    } else {
      ctx.fillStyle = this.colors.off;
      ctx.fillRect(0, 0, this.width, this.height);
      ctx.fillStyle = this.colors.on;
      for (const r of litRuns(display)) ctx.fillRect(r.x * scale, r.y * scale, r.w * scale, scale);
    }
    display.dirty = false;
    this.forceNext = false;
    this.frames++;
    return true;
  }
}
