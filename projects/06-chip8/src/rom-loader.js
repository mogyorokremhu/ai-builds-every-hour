// ROM picker support: validation, File/drop loading and a small built-in ROM catalog.
import { assembleToBytes } from './asm/index.js';
import { BOUNCE_SOURCE } from './homebrew/bounce.js';
import { PONG_SOURCE } from './homebrew/pong.js';
import { SNAKE_SOURCE } from './homebrew/snake.js';
import { LIGHTS_SOURCE } from './homebrew/lightsout.js';
import { CLOCK_SOURCE } from './homebrew/clock.js';
import { BREAKOUT_SOURCE } from './homebrew/breakout.js';
import { BLOCKS_SOURCE } from './homebrew/blocks.js';
import { MAZE_SOURCE } from './homebrew/maze.js';
import { LIFE_SOURCE } from './homebrew/life.js';
import { TUNE_SOURCE } from './homebrew/tune.js';

export const MAX_ROM_SIZE = 4096 - 0x200;

/** Throw a descriptive Error unless `bytes` looks like a loadable ROM. */
export function validateRom(bytes) {
  if (!(bytes instanceof Uint8Array)) throw new TypeError('ROM must be a Uint8Array');
  if (bytes.length === 0) throw new Error('ROM is empty');
  if (bytes.length > MAX_ROM_SIZE) throw new Error(`ROM is ${bytes.length} bytes; the maximum is ${MAX_ROM_SIZE}`);
  return bytes;
}

/** Strip a file extension and turn separators into spaces for display. */
export function romTitle(filename) {
  return String(filename).replace(/\.[^.]+$/, '').replace(/[_-]+/g, ' ').trim() || 'untitled';
}

/** Read any File/Blob-like object (needs arrayBuffer()) into a validated ROM. */
export async function readRomFile(file) {
  const bytes = validateRom(new Uint8Array(await file.arrayBuffer()));
  return { name: romTitle(file.name ?? 'rom'), bytes };
}

/** Pick the first file from a drop event's DataTransfer-like object. */
export function firstDroppedFile(dataTransfer) {
  const files = dataTransfer?.files;
  return files && files.length > 0 ? files[0] : null;
}

/** Built-in ROMs, assembled on demand from source. */
export const BUILTIN_ROMS = {
  'draw digit': 'start: ld v0, 28\n ld v1, 13\n ld v2, 7\n ld f, v2\n drw v0, v1, 5\nhalt: jp halt\n',
  'bounce': BOUNCE_SOURCE,
  'pong': PONG_SOURCE,
  'snake': SNAKE_SOURCE,
  'lights out': LIGHTS_SOURCE,
  'hex clock': CLOCK_SOURCE,
  'breakout': BREAKOUT_SOURCE,
  'blocks': BLOCKS_SOURCE,
  'maze': MAZE_SOURCE,
  'life': LIFE_SOURCE,
  'tune': TUNE_SOURCE,
  'counter': 'ld v3, 0\nloop: add v3, 1\n ld v0, 10\n ld v1, 10\n ld f, v3\n cls\n drw v0, v1, 5\n jp loop\n',
};

export function builtinNames() {
  return Object.keys(BUILTIN_ROMS);
}

export function builtinRom(name) {
  const src = BUILTIN_ROMS[name];
  if (src === undefined) throw new Error(`no built-in ROM named "${name}"`);
  return { name, bytes: validateRom(assembleToBytes(src, { file: name })) };
}

/** Attach drag-and-drop loading to `target`; calls onRom({name, bytes}) or onError(err). */
export function bindDrop(target, onRom, onError = () => {}) {
  target.addEventListener('dragover', (e) => e.preventDefault());
  target.addEventListener('drop', async (e) => {
    e.preventDefault();
    const file = firstDroppedFile(e.dataTransfer);
    if (!file) return;
    try { onRom(await readRomFile(file)); } catch (err) { onError(err); }
  });
}
