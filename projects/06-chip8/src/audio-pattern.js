// XO-CHIP audio: a 16-byte (128-bit) 1-bit sample pattern played in a loop at a pitch-controlled rate.
export const PATTERN_BYTES = 16;
export const PATTERN_BITS = 128;
export const DEFAULT_PITCH = 64; // 4000 Hz playback rate

/** Playback rate in bits per second for a pitch register value: 4000 * 2^((pitch - 64) / 48). */
export function pitchToRate(pitch) {
  return 4000 * 2 ** (((pitch & 0xff) - 64) / 48);
}

/** Pattern state held by the machine. */
export class AudioPattern {
  constructor() {
    this.reset();
  }

  reset() {
    this.bytes = new Uint8Array(PATTERN_BYTES);
    this.pitch = DEFAULT_PITCH;
    this.loaded = false;
  }

  /** Copy 16 bytes from `memory` starting at `addr` (reads wrap through Memory.read bounds checks). */
  load(memory, addr) {
    for (let i = 0; i < PATTERN_BYTES; i++) this.bytes[i] = memory.read(addr + i);
    this.loaded = true;
  }

  setPitch(value) {
    this.pitch = value & 0xff;
  }

  get rate() { return pitchToRate(this.pitch); }

  /** The bit (0/1) at position n of the loop, most significant bit of byte 0 first. */
  bit(n) {
    const i = ((n % PATTERN_BITS) + PATTERN_BITS) % PATTERN_BITS;
    return (this.bytes[i >> 3] >> (7 - (i & 7))) & 1;
  }

  /** Render `count` samples at `sampleRate` Hz as a Float32Array of -1/+1 (silence if nothing loaded). */
  render(count, sampleRate = 44100, startSample = 0) {
    const out = new Float32Array(count);
    if (!this.loaded) return out;
    const step = this.rate / sampleRate;
    for (let i = 0; i < count; i++) out[i] = this.bit(Math.floor((startSample + i) * step)) ? 1 : -1;
    return out;
  }

  toJSON() {
    return { pattern: Array.from(this.bytes), pitch: this.pitch, loaded: this.loaded };
  }

  restore(s) {
    this.reset();
    if (s && Array.isArray(s.pattern) && s.pattern.length === PATTERN_BYTES) {
      this.bytes.set(s.pattern.map((b) => b & 0xff));
      this.loaded = !!s.loaded;
    }
    if (s && Number.isInteger(s.pitch)) this.pitch = s.pitch & 0xff;
  }
}
