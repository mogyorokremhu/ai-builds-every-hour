// Phase 20.3: accessibility pass. WCAG contrast maths and palette audit, reduced-motion policy that
// scales animation settings, a roving-focus keyboard navigator for panels, and screen-reader
// announcements built from sandbox events. Pure functions, no DOM required.

/** Parse '#rgb' or '#rrggbb' into [r,g,b] (0-255); returns null when invalid. */
export function parseHex(hex) {
  if (typeof hex !== 'string') return null;
  let h = hex.trim().replace(/^#/, '');
  if (h.length === 3) h = [...h].map((c) => c + c).join('');
  if (!/^[0-9a-fA-F]{6}$/.test(h)) return null;
  return [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16));
}

/** WCAG relative luminance of a hex colour. */
export function luminance(hex) {
  const rgb = parseHex(hex);
  if (!rgb) throw new Error(`bad colour: ${hex}`);
  const [r, g, b] = rgb.map((v) => {
    const c = v / 255;
    return c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
  });
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}

/** WCAG contrast ratio (1..21) between two hex colours. */
export function contrastRatio(a, b) {
  const la = luminance(a), lb = luminance(b);
  return (Math.max(la, lb) + 0.05) / (Math.min(la, lb) + 0.05);
}

/** Grade a ratio: 'AAA' (>=7), 'AA' (>=4.5), 'AA-large' (>=3), else 'fail'. */
export function grade(ratio) {
  if (ratio >= 7) return 'AAA';
  if (ratio >= 4.5) return 'AA';
  if (ratio >= 3) return 'AA-large';
  return 'fail';
}

export const SCHEMES = {
  dark: { background: '#12151c', text: '#e6e9ef', grid: '#7d879b', accent: '#4da3ff', danger: '#ff6b6b' },
  light: { background: '#f7f8fa', text: '#1b1f27', grid: '#6b7385', accent: '#0b5cd5', danger: '#b3261e' },
  contrast: { background: '#000000', text: '#ffffff', grid: '#ffffff', accent: '#ffff00', danger: '#ff8080' },
};

/** Audit one scheme: every non-background colour against the background. Returns rows + failing names. */
export function auditScheme(scheme) {
  const rows = Object.entries(scheme).filter(([k]) => k !== 'background').map(([name, color]) => {
    const ratio = contrastRatio(color, scheme.background);
    return { name, color, ratio: Math.round(ratio * 100) / 100, grade: grade(ratio) };
  });
  return { rows, failing: rows.filter((r) => r.grade === 'fail').map((r) => r.name) };
}

/** Reduced-motion policy: returns animation parameters scaled for the user's preference. */
export function motionPolicy(prefersReduced) {
  return prefersReduced
    ? { cameraShake: 0, particleScale: 0.2, tweenMs: 0, flash: false, autoPan: false }
    : { cameraShake: 1, particleScale: 1, tweenMs: 180, flash: true, autoPan: true };
}

/** Apply a motion policy to a duration in ms (instant when tweens are disabled). */
export function tweenDuration(policy, ms) { return policy.tweenMs === 0 ? 0 : ms; }

/** Roving-focus navigator over a list of focusable item ids (arrow keys, Home/End, wraparound). */
export class FocusRing {
  constructor(items = []) { this.items = [...items]; this.index = this.items.length ? 0 : -1; }
  get current() { return this.index < 0 ? null : this.items[this.index]; }
  setItems(items) {
    const cur = this.current;
    this.items = [...items];
    const keep = this.items.indexOf(cur);
    this.index = keep >= 0 ? keep : this.items.length ? 0 : -1;
  }
  /** Handle a key; returns the newly focused item or null if the key is not navigation. */
  key(name) {
    if (!this.items.length) return null;
    const n = this.items.length;
    if (name === 'ArrowDown' || name === 'ArrowRight') this.index = (this.index + 1) % n;
    else if (name === 'ArrowUp' || name === 'ArrowLeft') this.index = (this.index - 1 + n) % n;
    else if (name === 'Home') this.index = 0;
    else if (name === 'End') this.index = n - 1;
    else return null;
    return this.current;
  }
}

/** Build a screen-reader announcement for a sandbox event; returns null for events not worth speaking. */
export function announce(event) {
  switch (event && event.type) {
    case 'pause': return event.paused ? 'Simulation paused' : 'Simulation running';
    case 'spawn': return `Added ${event.shape || 'body'}. ${event.count} bodies in scene`;
    case 'remove': return `Removed body. ${event.count} bodies in scene`;
    case 'tool': return `${event.name} tool selected`;
    case 'win': return `Level complete, ${event.stars} of 3 stars`;
    case 'lose': return 'Level failed. Press R to reset';
    case 'setting': return `${event.label} set to ${event.value}`;
    default: return null;
  }
}

/** Polite live-region queue: drops duplicates of the last message and caps length. */
export class LiveRegion {
  constructor(max = 5) { this.max = max; this.queue = []; this.last = null; }
  push(event) {
    const msg = announce(event);
    if (!msg || msg === this.last) return false;
    this.last = msg;
    this.queue.push(msg);
    while (this.queue.length > this.max) this.queue.shift();
    return true;
  }
  /** Take all pending messages (the DOM layer writes them into an aria-live element). */
  drain() { const q = this.queue; this.queue = []; return q; }
}
