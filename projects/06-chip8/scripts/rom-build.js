// Shared helpers for the ROM build script and the golden-frame tests.
import { createHash } from 'node:crypto';
import { BUILTIN_ROMS, builtinRom } from '../src/rom-loader.js';
import { runRom } from '../src/rom-runner.js';
import { renderAscii } from '../src/ascii.js';

/** Cycle budget used for every golden frame (deterministic: the machine RNG is seeded). */
export const GOLDEN_CYCLES = 3000;

export const sha = (bytes) => createHash('sha256').update(bytes).digest('hex').slice(0, 16);

/** File-safe name: "lights out" -> "lights-out". */
export const slug = (name) => name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

/** Assemble every built-in ROM and capture its golden frame. */
export function buildAll() {
  return Object.keys(BUILTIN_ROMS).map((name) => {
    const { bytes } = builtinRom(name);
    const { machine } = runRom(bytes, { maxCycles: GOLDEN_CYCLES });
    const frame = renderAscii(machine.display, { style: 'hash' });
    return { name, file: `${slug(name)}.ch8`, bytes, size: bytes.length, romHash: sha(bytes), frame, frameHash: sha(frame) };
  });
}

/** The manifest committed as roms/manifest.json. */
export function manifestOf(entries) {
  return Object.fromEntries(entries.map((e) => [e.name, { file: e.file, size: e.size, rom: e.romHash, frame: e.frameHash }]));
}
