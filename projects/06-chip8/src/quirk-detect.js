// Automatic quirk detection: work out which quirk flags a ROM actually depends on, and which quirk
// preset it most likely wants. Two evidence sources:
//   1. static  - scan the ROM words for opcodes whose behaviour a flag changes (8xy6, Fx55, Bnnn, Dxyn ...)
//   2. dynamic - run the ROM under every flag combination and see which flags change the outcome.
import { runRom } from './rom-runner.js';
import { Machine } from './machine.js';
import { QUIRK_FLAGS, PRESETS, makeQuirks, presetName } from './quirks.js';

export const FLAG_NAMES = Object.keys(QUIRK_FLAGS);

/** Which flag each opcode pattern is sensitive to. */
const OPCODE_FLAGS = [
  { flag: 'shiftUsesVy', test: (op) => (op & 0xf00f) === 0x8006 || (op & 0xf00f) === 0x800e },
  { flag: 'loadStoreIncrementsI', test: (op) => (op & 0xf0ff) === 0xf055 || (op & 0xf0ff) === 0xf065 },
  { flag: 'jumpWithVx', test: (op) => (op & 0xf000) === 0xb000 },
  { flag: 'wrapSprites', test: (op) => (op & 0xf000) === 0xd000 },
  { flag: 'displayWait', test: (op) => (op & 0xf000) === 0xd000 },
];

/** Static pass: count opcode words (2-byte aligned from 0x200) that a quirk flag could change. */
export function staticUse(rom) {
  const use = Object.fromEntries(FLAG_NAMES.map((f) => [f, 0]));
  for (let i = 0; i + 1 < rom.length; i += 2) {
    const op = (rom[i] << 8) | rom[i + 1];
    for (const { flag, test } of OPCODE_FLAGS) if (test(op)) use[flag]++;
  }
  return use;
}

/** FNV-1a fingerprint of the observable end state (registers, I, PC, memory, screen). */
export function fingerprint(machine) {
  let h = 0x811c9dc5;
  const mix = (b) => { h = Math.imul(h ^ (b & 0xff), 0x01000193) >>> 0; };
  for (const v of machine.cpu.V) mix(v);
  mix(machine.cpu.I); mix(machine.cpu.I >> 8); mix(machine.cpu.pc); mix(machine.cpu.pc >> 8);
  for (const b of machine.memory.bytes) mix(b);
  for (const p of machine.display.pixels) mix(p);
  return h.toString(16).padStart(8, '0');
}

/** All 2^n flag combinations as quirk objects (n = FLAG_NAMES.length). */
function* combos() {
  for (let m = 0; m < 1 << FLAG_NAMES.length; m++) {
    yield Object.fromEntries(FLAG_NAMES.map((f, i) => [f, Boolean(m & (1 << i))]));
  }
}

/** Run once under `quirks`; `ok` means it did not crash on an unknown opcode or other error. */
function trial(rom, quirks, opts) {
  const m = new Machine({ quirks: makeQuirks(quirks) });
  const r = runRom(rom, { ...opts, machine: m });
  return { quirks, reason: r.reason, ok: r.reason !== 'error', fingerprint: fingerprint(r.machine), cycles: r.cycles };
}

/**
 * Detect quirk dependence.
 * @param {ArrayLike<number>} rom
 * @param {{maxCycles?: number, keys?: object}} [opts] run budget (default 20000 cycles) and scripted keypresses
 * @returns {{static: object, sensitive: string[], unused: string[], needs: object, preset: string|null,
 *           recommended: string, trials: number, distinct: number, confidence: 'high'|'medium'|'low'}}
 */
export function detectQuirks(rom, opts = {}) {
  const run = { maxCycles: 20000, ...opts };
  const stat = staticUse(rom);
  const trials = [...combos()].map((q) => trial(rom, q, run));
  const distinct = new Set(trials.map((t) => t.fingerprint)).size;
  // A flag is "sensitive" when flipping it alone (others held) ever changes the fingerprint.
  const key = (q) => FLAG_NAMES.map((f) => (q[f] ? 1 : 0)).join('');
  const byKey = new Map(trials.map((t) => [key(t.quirks), t]));
  const sensitive = FLAG_NAMES.filter((f) =>
    trials.some((t) => {
      const flipped = { ...t.quirks, [f]: !t.quirks[f] };
      return byKey.get(key(flipped)).fingerprint !== t.fingerprint;
    }));
  const unused = FLAG_NAMES.filter((f) => !sensitive.includes(f));
  // Presets that ran cleanly; prefer the one whose outcome is shared by the most flag combinations
  // (the ROM's "natural" behaviour), ties broken by preset order.
  const counts = new Map();
  for (const t of trials) if (t.ok) counts.set(t.fingerprint, (counts.get(t.fingerprint) ?? 0) + 1);
  const presetRuns = Object.keys(PRESETS).map((name) => ({ name, t: trial(rom, name, run) }));
  const clean = presetRuns.filter((p) => p.t.ok);
  const pool = clean.length ? clean : presetRuns;
  const best = [...pool].sort((a, b) => (counts.get(b.t.fingerprint) ?? 0) - (counts.get(a.t.fingerprint) ?? 0))[0];
  // Required values: for sensitive flags, the setting shared by all clean runs with the best outcome.
  const needs = {};
  const good = trials.filter((t) => t.ok && t.fingerprint === best.t.fingerprint);
  for (const f of sensitive) {
    const on = good.filter((t) => t.quirks[f]).length;
    if (on === 0) needs[f] = false;
    else if (on === good.length) needs[f] = true;
  }
  const confidence = sensitive.length === 0 ? 'high' : Object.keys(needs).length === sensitive.length ? 'medium' : 'low';
  const recommended = sensitive.length === 0 ? 'default' : best.name;
  return {
    static: stat, sensitive, unused, needs, preset: presetName(makeQuirks(recommended)),
    recommended, trials: trials.length, distinct, confidence,
  };
}

/** One-paragraph human summary. */
export function formatDetection(d, name = 'ROM') {
  if (!d.sensitive.length) return `${name}: quirk-independent (${d.trials} runs, ${d.distinct} outcome) -> default`;
  const list = d.sensitive.map((f) => (f in d.needs ? `${f}=${d.needs[f]}` : `${f}=?`)).join(', ');
  return `${name}: depends on ${list} -> ${d.recommended} (${d.confidence} confidence, ${d.distinct} distinct outcomes)`;
}
