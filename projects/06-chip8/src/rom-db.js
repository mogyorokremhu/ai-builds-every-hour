// ROM metadata database: title, author, recommended quirks and key hints for the built-in ROMs,
// plus content-based identification so a dropped file can be recognised even if it was renamed.
import { BUILTIN_ROMS, builtinRom } from './rom-loader.js';
import { PRESETS, makeQuirks } from './quirks.js';

/** @typedef {{title:string, author:string, year:number, description:string, quirks:string, keys:string, tags:string[]}} RomInfo */

/** @type {Record<string, RomInfo>} */
export const ROM_DB = {
  'draw digit': { title: 'Draw Digit', author: 'Chip8 project', year: 2026, description: 'Draws the built-in font glyph for 7 once, then halts.', quirks: 'default', keys: 'none', tags: ['demo', 'tiny'] },
  'bounce': { title: 'Bounce', author: 'Chip8 project', year: 2026, description: 'A single sprite bouncing around the screen.', quirks: 'default', keys: 'none', tags: ['demo', 'animation'] },
  'pong': { title: 'Pong', author: 'Chip8 project', year: 2026, description: 'Two paddles and a ball; first to miss loses.', quirks: 'cosmac', keys: '1/Q move left paddle, 4/R move right paddle', tags: ['game', 'two-player'] },
  'snake': { title: 'Snake', author: 'Chip8 project', year: 2026, description: 'Eat pellets, grow longer, avoid yourself.', quirks: 'default', keys: '2/4/6/8 steer', tags: ['game', 'one-player'] },
  'breakout': { title: 'Breakout', author: 'Chip8 project', year: 2026, description: 'Bounce the ball off the paddle and clear 24 bricks.', quirks: 'default', keys: '4/6 move paddle', tags: ['game', 'one-player'] },
  'blocks': { title: 'Blocks', author: 'Chip8 project', year: 2026, description: 'Tetris-style falling blocks: stack pieces until the top is reached.', quirks: 'default', keys: '4/6 move, 5 change shape', tags: ['game', 'one-player'] },
  'maze': { title: 'Maze', author: 'Chip8 project', year: 2026, description: 'Random diagonal-tile maze generator; every key press grows a new maze.', quirks: 'default', keys: 'any key = new maze', tags: ['demo', 'generator'] },
  'life': { title: 'Life', author: 'Chip8 project', year: 2026, description: "Conway's cellular automaton on an 8x8 board with dead edges; starts with a glider, key A seeds a random soup.", quirks: 'default', keys: 'A = random soup', tags: ['demo', 'simulation'] },
  'tune': { title: 'Tune', author: 'Chip8 project', year: 2026, description: 'Chip tune player: Ode to Joy on XO-CHIP audio pitch, one dot per note; any key replays it a semitone higher.', quirks: 'default', keys: 'any key = replay higher', tags: ['demo', 'music'] },
  'lights out': { title: 'Lights Out', author: 'Chip8 project', year: 2026, description: 'Toggle a cell and its neighbours until every light is off.', quirks: 'default', keys: 'hex keypad selects a cell', tags: ['game', 'puzzle'] },
  'hex clock': { title: 'Hex Clock', author: 'Chip8 project', year: 2026, description: 'A counter-driven clock rendered with the hex font.', quirks: 'default', keys: 'none', tags: ['demo', 'timers'] },
  'counter': { title: 'Counter', author: 'Chip8 project', year: 2026, description: 'Counts up through the hex digits forever.', quirks: 'default', keys: 'none', tags: ['demo', 'tiny'] },
};

/** FNV-1a 32-bit hash of a byte array, as 8 hex digits. */
export function fingerprint(bytes) {
  let h = 0x811c9dc5;
  for (const b of bytes) { h ^= b; h = Math.imul(h, 0x01000193) >>> 0; }
  return h.toString(16).padStart(8, '0');
}

let index = null;
function fingerprintIndex() {
  if (!index) {
    index = new Map();
    for (const name of Object.keys(BUILTIN_ROMS)) index.set(fingerprint(builtinRom(name).bytes), name);
  }
  return index;
}

/** Metadata for a built-in ROM name, or null. */
export function lookup(name) {
  const key = String(name).toLowerCase().replace(/\.ch8$/, '').replace(/[-_]+/g, ' ').trim();
  return Object.hasOwn(ROM_DB, key) ? { name: key, ...ROM_DB[key] } : null;
}

/** Identify a ROM by its bytes. Returns the metadata plus `name`, or null when unknown. */
export function identify(bytes) {
  const name = fingerprintIndex().get(fingerprint(bytes));
  return name ? lookup(name) : null;
}

/** Ready-to-use frozen quirk set recommended for a ROM; falls back to `default` when unknown. */
export function recommendedQuirks(nameOrBytes) {
  const info = typeof nameOrBytes === 'string' ? lookup(nameOrBytes) : identify(nameOrBytes);
  return makeQuirks(info ? info.quirks : 'default');
}

/** Case-insensitive search over title, author, description and tags. */
export function search(text) {
  const q = String(text).toLowerCase().trim();
  return Object.keys(ROM_DB)
    .map((n) => lookup(n))
    .filter((r) => !q || [r.title, r.author, r.description, ...r.tags].some((s) => s.toLowerCase().includes(q)));
}

/** Problems found in the database itself (empty when healthy). */
export function validateDb() {
  const problems = [];
  const builtin = new Set(Object.keys(BUILTIN_ROMS));
  for (const [name, r] of Object.entries(ROM_DB)) {
    if (!builtin.has(name)) problems.push(`${name}: no such built-in ROM`);
    if (!(r.quirks in PRESETS)) problems.push(`${name}: unknown quirk preset ${r.quirks}`);
    if (!r.title || !r.author) problems.push(`${name}: missing title or author`);
  }
  for (const n of builtin) if (!(n in ROM_DB)) problems.push(`${n}: built-in ROM has no metadata`);
  return problems;
}
