// Colour theme library: named looks that give BOTH a two-colour pair (classic CHIP-8) and a
// four-colour XO-CHIP palette, plus contrast maths and a validated custom-theme builder.
import { THEMES } from './canvas-renderer.js';
import { PALETTES, makePalette } from './palette.js';

export const THEME_LIBRARY = {
  green: { label: 'Phosphor green', on: '#33ff66', off: '#04120a' },
  amber: { label: 'Amber monitor', on: '#ffb000', off: '#140c00' },
  mono: { label: 'Black and white', on: '#ffffff', off: '#000000' },
  paper: { label: 'Ink on paper', on: '#1b1b1b', off: '#e8e2d0' },
  gameboy: { label: 'Pocket handheld', on: '#8bac0f', off: '#0f380f', palette: PALETTES.gameboy },
  sunset: { label: 'Sunset', on: '#ff6b6b', off: '#1a0b2e', palette: PALETTES.sunset },
  ice: { label: 'Ice', on: '#7fd8ff', off: '#02111f', palette: PALETTES.ice },
  cga: { label: 'CGA magenta', on: '#55ffff', off: '#000000', palette: ['#000000', '#55ffff', '#ff55ff', '#ffffff'] },
  solar: { label: 'Solarized', on: '#93a1a1', off: '#002b36', palette: ['#002b36', '#93a1a1', '#cb4b16', '#b58900'] },
  candy: { label: 'Candy', on: '#ff8fd0', off: '#2b1055', palette: ['#2b1055', '#ff8fd0', '#7df9ff', '#fff6a5'] },
};

export function hexToRgb(hex) {
  if (!/^#[0-9a-fA-F]{6}$/.test(hex)) throw new RangeError(`bad colour ${hex}`);
  return [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16));
}

export function rgbToHex([r, g, b]) {
  return '#' + [r, g, b].map((v) => Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, '0')).join('');
}

/** WCAG relative luminance, 0 (black) to 1 (white). */
export function luminance(hex) {
  const [r, g, b] = hexToRgb(hex).map((v) => {
    const s = v / 255;
    return s <= 0.03928 ? s / 12.92 : ((s + 0.055) / 1.055) ** 2.4;
  });
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}

/** WCAG contrast ratio, 1 (identical) to 21 (black on white). */
export function contrastRatio(a, b) {
  const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x);
  return (hi + 0.05) / (lo + 0.05);
}

/** Linear blend of two colours; t=0 gives a, t=1 gives b. */
export function mix(a, b, t) {
  const ca = hexToRgb(a);
  const cb = hexToRgb(b);
  return rgbToHex(ca.map((v, i) => v + (cb[i] - v) * t));
}

/** Four-colour palette for a theme: its own, or one derived from on/off (mid tones + a highlight). */
export function paletteFor(theme) {
  if (theme.palette) return makePalette(theme.palette);
  return makePalette([theme.off, theme.on, mix(theme.off, theme.on, 0.45), mix(theme.on, '#ffffff', 0.6)]);
}

/** Names of all library themes. */
export const themeNames = () => Object.keys(THEME_LIBRARY);

/** Make every library theme known to the renderer's two-colour table. Safe to call repeatedly. */
export function registerLibrary() {
  for (const [name, t] of Object.entries(THEME_LIBRARY)) THEMES[name] = { on: t.on, off: t.off };
}

/** Add a custom theme. Rejects unreadable pairs (contrast below `minContrast`, default 3). */
export function addCustomTheme(name, on, off, { minContrast = 3 } = {}) {
  if (!/^[a-z][a-z0-9-]{0,15}$/.test(name)) throw new RangeError('theme name must be 1-16 chars: a-z, 0-9, -');
  if (THEME_LIBRARY[name]) throw new RangeError(`theme ${name} already exists`);
  hexToRgb(on); hexToRgb(off);
  const ratio = contrastRatio(on, off);
  if (ratio < minContrast) throw new RangeError(`contrast ${ratio.toFixed(2)} is below ${minContrast}`);
  THEME_LIBRARY[name] = { label: name, on: on.toLowerCase(), off: off.toLowerCase(), custom: true };
  THEMES[name] = { on: on.toLowerCase(), off: off.toLowerCase() };
  return THEME_LIBRARY[name];
}

/** Switch a renderer to a library theme. `mode` 'palette' uses the four-colour palette, 'mono' the pair. */
export function applyTheme(renderer, name, mode = 'mono') {
  const t = THEME_LIBRARY[name];
  if (!t) throw new RangeError(`unknown theme ${name}`);
  registerLibrary();
  renderer.setTheme(name);
  renderer.setPalette(mode === 'palette' ? paletteFor(t) : null);
  return t;
}

/** Theme names sorted by contrast, best first — handy for a picker that warns on low contrast. */
export function rankByContrast() {
  return themeNames()
    .map((n) => ({ name: n, ratio: contrastRatio(THEME_LIBRARY[n].on, THEME_LIBRARY[n].off) }))
    .sort((a, b) => b.ratio - a.ratio);
}
