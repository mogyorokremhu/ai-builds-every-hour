// Accessibility pass: WCAG contrast maths, accessible-name audit, keyboard-only map navigation,
// a polite live-region announcer and a skip link. Pure helpers are testable in Node.

/** Colour pairs used by the stylesheet: [label, foreground, background, isLargeText]. */
export const PALETTE_PAIRS = [
  ['body text', '#cfd8dc', '#05070f', false],
  ['panel text', '#cfd8dc', '#0b1020', false],
  ['muted panel title', '#90a4ae', '#0b1020', false],
  ['message / warning', '#ffb74d', '#0b1020', false],
  ['war relation', '#ef5350', '#0b1020', false],
  ['tooltip', '#eceff1', '#1b2a55', false],
  ['selected tab', '#cfd8dc', '#1b2a55', false],
  ['map labels', '#9fb3c8', '#05070f', false],
  ['focus outline', '#ffd54f', '#05070f', true],
];

/** Parse #rgb or #rrggbb into [r,g,b] (0-255), or null. */
export function hexToRgb(hex) {
  const m = /^#([0-9a-f]{3}|[0-9a-f]{6})$/i.exec(String(hex).trim());
  if (!m) return null;
  let h = m[1];
  if (h.length === 3) h = [...h].map((c) => c + c).join('');
  return [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16));
}

/** WCAG relative luminance. */
export function luminance(hex) {
  const rgb = hexToRgb(hex);
  if (!rgb) return NaN;
  const [r, g, b] = rgb.map((v) => { const c = v / 255; return c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4; });
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}

/** WCAG contrast ratio between two hex colours (1–21). */
export function contrastRatio(a, b) {
  const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x);
  return (hi + 0.05) / (lo + 0.05);
}

/** AA needs 4.5 for normal text and 3 for large text / UI components. */
export function meetsAA(ratio, large = false) { return ratio >= (large ? 3 : 4.5); }

/** Check every palette pair; returns rows with ratio and pass flag. */
export function auditPalette(pairs = PALETTE_PAIRS) {
  return pairs.map(([label, fg, bg, large]) => {
    const ratio = Math.round(contrastRatio(fg, bg) * 100) / 100;
    return { label, fg, bg, ratio, pass: meetsAA(ratio, large) };
  });
}

/** Accessible name of a plain descriptor {text, ariaLabel, ariaLabelledByText, title, alt, tip}. */
export function accessibleName(d) {
  return String(d.ariaLabel ?? d.ariaLabelledByText ?? d.text ?? d.alt ?? d.title ?? d.tip ?? '').trim();
}

/** Return the interactive descriptors that have no accessible name. */
export function findUnnamed(descriptors) {
  return descriptors.filter((d) => accessibleName(d) === '' || /^[×✕✖▲▼◀▶]$/.test(accessibleName(d)) && !d.ariaLabel);
}

/** Direction vectors for arrow keys. */
const DIRS = { ArrowRight: [1, 0], ArrowLeft: [-1, 0], ArrowDown: [0, 1], ArrowUp: [0, -1] };

/**
 * Nearest system from `fromIdx` in an arrow-key direction (within a 60° cone, else null).
 * `systems` need x, y. Returns an index or null.
 */
export function nextSystem(systems, fromIdx, key) {
  const dir = DIRS[key];
  const from = systems[fromIdx];
  if (!dir || !from) return null;
  let best = null, bestScore = Infinity;
  systems.forEach((s, i) => {
    if (i === fromIdx) return;
    const dx = s.x - from.x, dy = s.y - from.y;
    const dist = Math.hypot(dx, dy);
    if (dist === 0) return;
    const cos = (dx * dir[0] + dy * dir[1]) / dist;
    if (cos < 0.5) return;
    const score = dist / cos;
    if (score < bestScore) { bestScore = score; best = i; }
  });
  return best;
}

/** One-line spoken description of a system for the live region. */
export function speakSystem(galaxy, s) {
  const f = galaxy.factions?.find((x) => x.id === s.owner);
  return `${s.name}, ${f ? f.name : 'unclaimed'}, ${s.stations?.length ? 'has a station' : 'no station'}. Press Enter to plot a route.`;
}

/** Polite live-region announcer; de-duplicates identical consecutive messages. */
export function createAnnouncer(region) {
  let last = '';
  return (msg) => {
    if (!msg) return;
    region.textContent = msg === last ? `${msg} ` : msg;
    last = region.textContent;
  };
}

/**
 * Wire everything into the page: skip link, landmark roles, live region, labelled buttons and
 * keyboard navigation of the galaxy map (arrows move, Enter selects, Escape clears).
 */
export function mountA11y(doc, map, state) {
  const body = doc.body;
  const region = doc.createElement('div');
  region.id = 'announcer'; region.className = 'sr-only';
  region.setAttribute('role', 'status'); region.setAttribute('aria-live', 'polite');
  body.appendChild(region);
  const announce = createAnnouncer(region);

  const skip = doc.createElement('a');
  skip.href = '#map'; skip.className = 'skip-link'; skip.textContent = 'Skip to galaxy map';
  body.insertBefore(skip, body.firstChild);

  doc.querySelector('header')?.setAttribute('role', 'banner');
  doc.querySelector('main')?.setAttribute('role', 'main');
  doc.getElementById('info')?.setAttribute('aria-live', 'polite');
  doc.getElementById('encounter')?.setAttribute('role', 'dialog');
  doc.getElementById('combat')?.setAttribute('role', 'dialog');

  const label = () => doc.querySelectorAll('button').forEach((b) => {
    if (!b.getAttribute('aria-label') && !(b.textContent || '').trim()) b.setAttribute('aria-label', b.title || b.dataset.tip || 'button');
  });
  label();

  const canvas = doc.getElementById('map');
  canvas.setAttribute('tabindex', '0');
  canvas.setAttribute('role', 'application');
  canvas.setAttribute('aria-label', 'Galaxy map. Arrow keys move between systems, Enter plots a route.');
  let cursor = state.player.location;
  canvas.addEventListener('keydown', (e) => {
    const systems = state.galaxy.systems;
    if (DIRS[e.key]) {
      const n = nextSystem(systems, cursor, e.key);
      if (n !== null) { cursor = n; map.hover = systems[n]; map.draw(); announce(speakSystem(state.galaxy, systems[n])); }
      e.preventDefault();
    } else if (e.key === 'Enter' && systems[cursor]) {
      map.onSelect(systems[cursor]); announce(`Route target set to ${systems[cursor].name}.`); e.preventDefault();
    } else if (e.key === 'Escape') {
      cursor = state.player.location; map.hover = null; map.draw(); announce('Selection cleared.');
    }
  });
  return { announce, relabel: label, getCursor: () => cursor };
}
