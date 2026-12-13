// Instruction-per-second benchmark: runs a ROM for a fixed number of cycles and reports throughput.
// The clock is injectable so tests are deterministic; the default is performance.now().
import { Machine } from './machine.js';

/** Median of a numeric array (does not mutate). */
export function median(values) {
  if (!values.length) throw new RangeError('median of empty list');
  const s = [...values].sort((a, b) => a - b);
  const mid = s.length >> 1;
  return s.length % 2 ? s[mid] : (s[mid - 1] + s[mid]) / 2;
}

/**
 * Run `rom` for `cycles` instructions, `rounds` times (fresh machine each round).
 * Returns per-round instructions-per-second plus min / median / max.
 * A ROM that halts early (unknown opcode) still counts the instructions it did execute.
 * @param {Uint8Array|number[]} rom
 * @param {{cycles?: number, rounds?: number, quirks?: string|object, now?: () => number}} [opts]
 */
export function benchmarkRom(rom, { cycles = 200000, rounds = 3, quirks = 'default', now = () => performance.now() } = {}) {
  if (!Number.isInteger(cycles) || cycles < 1) throw new RangeError('cycles must be a positive integer');
  if (!Number.isInteger(rounds) || rounds < 1) throw new RangeError('rounds must be a positive integer');
  const samples = [];
  for (let r = 0; r < rounds; r++) {
    const m = new Machine({ quirks });
    m.loadRom(rom);
    const t0 = now();
    let ran = 0;
    try {
      while (ran < cycles) { m.step(); ran++; }
    } catch (e) {
      if (e.name !== 'UnknownOpcodeError') throw e;
    }
    const ms = Math.max(now() - t0, 1e-6);
    samples.push({ ran, ms, ips: (ran / ms) * 1000 });
  }
  const ips = samples.map((s) => s.ips);
  return { samples, min: Math.min(...ips), median: median(ips), max: Math.max(...ips) };
}

/** "1.23M" / "845k" / "950" style formatting. */
export function formatIps(ips) {
  if (ips >= 1e6) return `${(ips / 1e6).toFixed(2)}M`;
  if (ips >= 1e3) return `${(ips / 1e3).toFixed(0)}k`;
  return ips.toFixed(0);
}

/** How many times faster than a "real" 500 Hz CHIP-8 the emulator runs. */
export const speedupOver = (ips, hz = 500) => ips / hz;
