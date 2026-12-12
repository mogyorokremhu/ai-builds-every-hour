// 16-key hex keypad state (keys 0x0..0xF).
export class Keypad {
  constructor() {
    this.keys = new Array(16).fill(false);
  }

  #check(k) {
    if (!Number.isInteger(k) || k < 0 || k > 15) throw new RangeError(`bad key ${k}`);
  }

  press(k) { this.#check(k); this.keys[k] = true; }
  release(k) { this.#check(k); this.keys[k] = false; }
  isDown(k) { return this.keys[k & 0xf]; }
  clear() { this.keys.fill(false); }

  /** Lowest pressed key, or -1 when none. */
  firstDown() { return this.keys.indexOf(true); }

  /** Bitmask of pressed keys (bit k = key k). */
  mask() { return this.keys.reduce((m, down, k) => (down ? m | (1 << k) : m), 0); }
}
