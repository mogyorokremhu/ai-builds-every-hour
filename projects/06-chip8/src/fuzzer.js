// Random-opcode fuzzer: feed machines random (but reproducible) programs and check invariants.
// A well-behaved core may reject opcodes with UnknownOpcodeError, but must never throw anything else,
// leave registers out of 0-255, I out of 0-0xFFF, or the PC / stack in an impossible state.
import { Machine, UnknownOpcodeError } from './machine.js';
import { makeQuirks, PRESETS } from './quirks.js';
import { runRom } from './rom-runner.js';

/** Small deterministic PRNG (mulberry32). */
export function mulberry32(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/** Generate a random program of `words` 16-bit opcodes. `valid` biases towards real opcode shapes. */
export function randomProgram(rand, words = 64, { valid = true } = {}) {
  const out = new Uint8Array(words * 2);
  const hi = [0x0, 0x1, 0x2, 0x3, 0x4, 0x5, 0x6, 0x7, 0x8, 0x9, 0xa, 0xb, 0xc, 0xd, 0xe, 0xf];
  for (let i = 0; i < words; i++) {
    let op = Math.floor(rand() * 0x10000);
    if (valid) {
      const h = hi[Math.floor(rand() * hi.length)];
      op = (h << 12) | (op & 0x0fff);
      if (h === 0) op = rand() < 0.5 ? 0x00e0 : 0x6000 | (op & 0xff);
      if (h === 0x2 || h === 0x1) op = (h << 12) | (0x200 + 2 * Math.floor(rand() * words));
    }
    out[2 * i] = op >> 8;
    out[2 * i + 1] = op & 0xff;
  }
  return out;
}

/** Return a list of invariant violations of a machine state (empty = healthy). */
export function checkInvariants(m) {
  const bad = [];
  const { V, I, pc } = m.cpu;
  for (let i = 0; i < 16; i++) if (!Number.isInteger(V[i]) || V[i] < 0 || V[i] > 255) bad.push(`V${i.toString(16)}=${V[i]}`);
  if (!Number.isInteger(I) || I < 0 || I > 0xfff) bad.push(`I=${I}`);
  if (!Number.isInteger(pc) || pc < 0 || pc > 0xfff) bad.push(`pc=${pc}`);
  for (const p of m.display.pixels) if (p !== 0 && p !== 1) { bad.push(`pixel=${p}`); break; }
  return bad;
}

/**
 * Fuzz the core.
 * @param {{runs?: number, seed?: number, words?: number, maxCycles?: number, presets?: string[]}} [opts]
 * @returns {{runs: number, unknown: number, crashes: Array<{seed: number, preset: string, message: string}>, violations: Array<{seed: number, preset: string, problems: string[]}>}}
 */
export function fuzz({ runs = 200, seed = 1, words = 64, maxCycles = 2000, presets = Object.keys(PRESETS) } = {}) {
  const res = { runs: 0, unknown: 0, stackFaults: 0, crashes: [], violations: [] };
  for (let n = 0; n < runs; n++) {
    const s = seed + n;
    const preset = presets[n % presets.length];
    const rand = mulberry32(s);
    const rom = randomProgram(rand, words, { valid: n % 4 !== 3 });
    const m = new Machine({ quirks: makeQuirks(preset) });
    const r = runRom(rom, { maxCycles, machine: m });
    res.runs++;
    if (r.reason === 'error') {
      const msg = String(r.error && r.error.message);
      if (r.error instanceof UnknownOpcodeError) res.unknown++;
      else if (/^stack (over|under)flow$/.test(msg)) res.stackFaults++; // defined, deliberate stops
      else res.crashes.push({ seed: s, preset, message: String(r.error && r.error.message) });
    }
    const problems = checkInvariants(r.machine);
    if (problems.length) res.violations.push({ seed: s, preset, problems });
  }
  return res;
}

/** Shrink a failing program by dropping trailing words while `fails(rom)` stays true. */
export function shrink(rom, fails) {
  let cur = rom;
  while (cur.length > 2 && fails(cur.slice(0, cur.length - 2))) cur = cur.slice(0, cur.length - 2);
  return cur;
}

export function formatFuzzReport(r) {
  const lines = [`fuzz: ${r.runs} runs, ${r.unknown} unknown-opcode stops, ${r.stackFaults} stack faults, ${r.crashes.length} crashes, ${r.violations.length} invariant violations`];
  for (const c of r.crashes.slice(0, 5)) lines.push(`  crash seed=${c.seed} preset=${c.preset}: ${c.message}`);
  for (const v of r.violations.slice(0, 5)) lines.push(`  violation seed=${v.seed} preset=${v.preset}: ${v.problems.join(', ')}`);
  return lines.join('\n');
}
