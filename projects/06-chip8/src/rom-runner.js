// Test-ROM runner: run a ROM headlessly for a bounded number of cycles and report how it ended.
import { Machine } from './machine.js';
import { TICK_MS } from './timers.js';

/**
 * Run `rom` and return `{ machine, cycles, frames, reason }`.
 * reason: 'halt' (jump-to-self loop), 'until' (predicate true), 'limit' (maxCycles) or 'error' (with `error`).
 * @param {ArrayLike<number>} rom program bytes
 * @param {{quirks?: string|object, maxCycles?: number, cyclesPerFrame?: number, until?: (m: Machine) => boolean,
 *          keys?: Record<number, number[]>, machine?: Machine}} [opts]
 *   keys maps a frame number to the keys held from that frame on (e.g. {0: [5], 10: []}).
 */
export function runRom(rom, { quirks = 'default', maxCycles = 100000, cyclesPerFrame = 12, until = null, keys = {}, machine = null } = {}) {
  const m = machine ?? new Machine({ quirks });
  m.loadRom(rom);
  let frames = 0;
  let reason = 'limit';
  let error;
  try {
    for (let i = 0; i < maxCycles; i++) {
      if (i % cyclesPerFrame === 0) {
        if (keys[frames]) { m.keypad.clear(); for (const k of keys[frames]) m.keypad.press(k); }
        if (i > 0) { m.advanceTime(TICK_MS); frames++; }
      }
      if (until && until(m)) { reason = 'until'; break; }
      const pc = m.cpu.pc;
      const d = m.step();
      if (d.name === 'JP' && m.cpu.pc === pc) { reason = 'halt'; break; }
    }
  } catch (e) {
    reason = 'error';
    error = e;
  }
  return { machine: m, cycles: m.cycles, frames, reason, error };
}
