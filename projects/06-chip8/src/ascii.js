// ASCII renderers for the 64x32 display: full-block, half-block (2 rows per line) and framed.
import { WIDTH, HEIGHT } from './display.js';

const STYLES = {
  block: { on: '█', off: ' ' },
  hash: { on: '#', off: '.' },
};

/**
 * Render one text line per pixel row.
 * @param {import('./display.js').Display} display
 * @param {{style?: 'block'|'hash', on?: string, off?: string}} [opts]
 * @returns {string}
 */
export function renderAscii(display, { style = 'block', on, off } = {}) {
  const s = STYLES[style];
  if (!s) throw new RangeError(`unknown style: ${style}`);
  const onCh = on ?? s.on;
  const offCh = off ?? s.off;
  const lines = [];
  for (let y = 0; y < display.height; y++) {
    let line = '';
    for (let x = 0; x < display.width; x++) line += display.get(x, y) ? onCh : offCh;
    lines.push(line);
  }
  return lines.join('\n');
}

/** Render using half-block glyphs so two pixel rows share one text line (64x16 characters). */
export function renderHalfBlock(display) {
  const glyph = [' ', '▄', '▀', '█']; // index = top*2 + bottom
  const lines = [];
  for (let y = 0; y < display.height; y += 2) {
    let line = '';
    for (let x = 0; x < display.width; x++) line += glyph[display.get(x, y) * 2 + display.get(x, y + 1)];
    lines.push(line);
  }
  return lines.join('\n');
}

/** Wrap rendered text in a box-drawing frame. */
export function frame(text) {
  const rows = text.split('\n');
  const w = Math.max(...rows.map((r) => [...r].length));
  const bar = '─'.repeat(w);
  return [`┌${bar}┐`, ...rows.map((r) => `│${r}${' '.repeat(w - [...r].length)}│`), `└${bar}┘`].join('\n');
}

/** Move the cursor home and print a framed half-block frame; for terminal animation loops. */
export function paintTerminal(display, write = (s) => process.stdout.write(s)) {
  write('\x1b[H' + frame(renderHalfBlock(display)) + '\n');
  display.dirty = false;
}
