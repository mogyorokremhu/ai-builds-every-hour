// 64x32 monochrome frame buffer with XOR sprite drawing.
export const WIDTH = 64;
export const HEIGHT = 32;

export class Display {
  /** @param {{wrap?: boolean}} [options] wrap: pixels past an edge wrap around instead of being clipped */
  constructor({ wrap = false } = {}) {
    this.wrap = wrap;
    this.pixels = new Uint8Array(WIDTH * HEIGHT);
    this.dirty = false; // set whenever the buffer changes; renderers clear it
  }

  clear() {
    this.pixels.fill(0);
    this.dirty = true;
  }

  get(x, y) {
    return this.pixels[y * WIDTH + x];
  }

  /**
   * XOR one sprite onto the screen at (x, y). The start position wraps modulo the screen size;
   * pixels running past an edge are clipped, or wrapped when `this.wrap` is true (quirk). Returns 1 if any lit pixel was turned off (collision).
   * @param {ArrayLike<number>} rows sprite bytes, one per row, MSB = leftmost pixel
   */
  drawSprite(x, y, rows) {
    const sx = x % WIDTH;
    const sy = y % HEIGHT;
    let collision = 0;
    for (let r = 0; r < rows.length; r++) {
      let py = sy + r;
      if (py >= HEIGHT) {
        if (!this.wrap) break;
        py %= HEIGHT;
      }
      for (let c = 0; c < 8; c++) {
        let px = sx + c;
        if (px >= WIDTH) {
          if (!this.wrap) break;
          px %= WIDTH;
        }
        if (!((rows[r] >> (7 - c)) & 1)) continue;
        const i = py * WIDTH + px;
        if (this.pixels[i]) collision = 1;
        this.pixels[i] ^= 1;
      }
    }
    this.dirty = true;
    return collision;
  }

  /** Number of lit pixels. */
  count() {
    let n = 0;
    for (const p of this.pixels) n += p;
    return n;
  }
}
