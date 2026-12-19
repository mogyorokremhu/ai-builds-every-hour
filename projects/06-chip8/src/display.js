// 64x32 monochrome frame buffer with XOR sprite drawing.
export const WIDTH = 64;
export const HEIGHT = 32;
export const HIRES_WIDTH = 128;
export const HIRES_HEIGHT = 64;

export class Display {
  /** @param {{wrap?: boolean}} [options] wrap: pixels past an edge wrap around instead of being clipped */
  constructor({ wrap = false } = {}) {
    this.wrap = wrap;
    this.width = WIDTH;
    this.height = HEIGHT;
    this.hires = false; // SUPER-CHIP 128x64 mode (00FF on, 00FE off)
    this.pixels = new Uint8Array(WIDTH * HEIGHT); // plane 0 (alias of planes[0])
    this.planes = [this.pixels, new Uint8Array(WIDTH * HEIGHT)]; // XO-CHIP: plane 1 is the second bitplane
    this.plane = 1; // XO-CHIP drawing mask (Fn01): bit0 = plane 0, bit1 = plane 1
    this.dirty = false; // set whenever the buffer changes; renderers clear it
  }

  /** Planes selected by the current mask, as buffer indexes. */
  selected() {
    return [0, 1].filter((i) => (this.plane >> i) & 1);
  }

  /** Select the drawing bitplanes (Fn01): 0 none, 1 plane 0, 2 plane 1, 3 both. */
  setPlane(mask) {
    this.plane = mask & 3;
  }

  clear() {
    for (const i of this.selected()) this.planes[i].fill(0);
    this.dirty = true;
  }

  /** Switch between 64x32 and 128x64. Reallocates and clears the frame buffer. */
  setHires(on) {
    this.hires = !!on;
    this.width = this.hires ? HIRES_WIDTH : WIDTH;
    this.height = this.hires ? HIRES_HEIGHT : HEIGHT;
    this.pixels = new Uint8Array(this.width * this.height);
    this.planes = [this.pixels, new Uint8Array(this.width * this.height)];
    this.dirty = true;
  }

  get(x, y) {
    return this.pixels[y * this.width + x];
  }

  /** Colour index 0..3 of a pixel: plane 0 is bit 0, plane 1 is bit 1. */
  colour(x, y) {
    const i = y * this.width + x;
    return this.planes[0][i] | (this.planes[1][i] << 1);
  }

  /**
   * XOR one sprite onto the screen at (x, y). The start position wraps modulo the screen size;
   * pixels running past an edge are clipped, or wrapped when `this.wrap` is true (quirk). Returns 1 if any lit pixel was turned off (collision).
   * @param {ArrayLike<number>} rows sprite rows (bytes, or 16-bit words when width is 16), MSB = leftmost pixel
   * @param {number} [width] sprite width in pixels: 8 (default) or 16 (SUPER-CHIP big sprite)
   * @param {number} [plane] which bitplane buffer to draw on (0 or 1)
   */
  drawSprite(x, y, rows, width = 8, plane = 0) {
    const buf = this.planes[plane];
    const sx = x % this.width;
    const sy = y % this.height;
    let collision = 0;
    for (let r = 0; r < rows.length; r++) {
      let py = sy + r;
      if (py >= this.height) {
        if (!this.wrap) break;
        py %= this.height;
      }
      for (let c = 0; c < width; c++) {
        let px = sx + c;
        if (px >= this.width) {
          if (!this.wrap) break;
          px %= this.width;
        }
        if (!((rows[r] >> (width - 1 - c)) & 1)) continue;
        const i = py * this.width + px;
        if (buf[i]) collision = 1;
        buf[i] ^= 1;
      }
    }
    this.dirty = true;
    return collision;
  }

  /** Scroll the screen down by n rows (SCD); vacated rows are blank. */
  scrollDown(n) {
    const w = this.width, h = this.height;
    n = Math.min(n, h);
    if (n <= 0) return;
    for (const i of this.selected()) {
      const b = this.planes[i];
      b.copyWithin(n * w, 0, (h - n) * w);
      b.fill(0, 0, n * w);
    }
    this.dirty = true;
  }

  /** Scroll the screen right by `n` pixels (SCR uses 4); vacated columns are blank. */
  scrollRight(n = 4) {
    const w = this.width;
    for (let y = 0; y < this.height; y++) {
      const row = y * w;
      for (const i of this.selected()) {
        this.planes[i].copyWithin(row + n, row, row + w - n);
        this.planes[i].fill(0, row, row + n);
      }
    }
    this.dirty = true;
  }

  /** Scroll the screen left by `n` pixels (SCL uses 4); vacated columns are blank. */
  scrollLeft(n = 4) {
    const w = this.width;
    for (let y = 0; y < this.height; y++) {
      const row = y * w;
      for (const i of this.selected()) {
        this.planes[i].copyWithin(row, row + n, row + w);
        this.planes[i].fill(0, row + w - n, row + w);
      }
    }
    this.dirty = true;
  }

  /** Number of lit pixels. */
  count() {
    let n = 0;
    for (const p of this.pixels) n += p;
    return n;
  }
}
