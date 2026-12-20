// XO-CHIP four-colour palettes. A pixel's colour index is plane0 | plane1 << 1:
// 0 = background, 1 = plane 0 only, 2 = plane 1 only, 3 = both planes.
export const PALETTES = {
  classic: ['#000000', '#ffffff', '#ff5555', '#ffcc00'],
  gameboy: ['#0f380f', '#8bac0f', '#306230', '#9bbc0f'],
  sunset: ['#1a0b2e', '#ff6b6b', '#4ecdc4', '#ffe66d'],
  ice: ['#02111f', '#7fd8ff', '#2a6fdb', '#ffffff'],
};

/** Validate and normalise a palette: 4 '#rrggbb' strings. Returns a fresh array. */
export function makePalette(colours) {
  if (!Array.isArray(colours) || colours.length !== 4) throw new RangeError('palette needs exactly 4 colours');
  return colours.map((c) => {
    if (!/^#[0-9a-fA-F]{6}$/.test(c)) throw new RangeError(`bad colour ${c}`);
    return c.toLowerCase();
  });
}

/** Look up a named palette (copy). */
export function getPalette(name) {
  if (!PALETTES[name]) throw new RangeError(`unknown palette ${name}`);
  return [...PALETTES[name]];
}

/** Horizontal runs per colour index 1..3: { 1: [{x,y,w}], 2: [...], 3: [...] }. */
export function colourRuns(display) {
  const out = { 1: [], 2: [], 3: [] };
  const w = display.width;
  const p0 = display.planes[0];
  const p1 = display.planes[1];
  for (let y = 0; y < display.height; y++) {
    let x = 0;
    while (x < w) {
      const c = (p0[y * w + x] ? 1 : 0) | (p1[y * w + x] ? 2 : 0);
      if (!c) { x++; continue; }
      const start = x;
      while (x < w && ((p0[y * w + x] ? 1 : 0) | (p1[y * w + x] ? 2 : 0)) === c) x++;
      out[c].push({ x: start, y, w: x - start });
    }
  }
  return out;
}

/** Colour counts: how many pixels use each of the four indices. */
export function colourHistogram(display) {
  const h = [0, 0, 0, 0];
  for (let i = 0; i < display.width * display.height; i++) {
    h[(display.planes[0][i] ? 1 : 0) | (display.planes[1][i] ? 2 : 0)]++;
  }
  return h;
}
