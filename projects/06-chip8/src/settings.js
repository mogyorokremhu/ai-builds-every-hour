// Settings persistence: a validated schema, JSON (de)serialisation with migration, and a store that
// uses localStorage when it works and silently falls back to memory when it throws or is missing.

export const SETTINGS_VERSION = 2;
export const STORAGE_KEY = 'chip8.settings';

/** Schema: key -> { default, check(value) }. Unknown keys are dropped on load. */
export const SCHEMA = Object.freeze({
  theme: { default: 'classic', check: (v) => typeof v === 'string' && v.length > 0 && v.length <= 40 },
  crt: { default: true, check: (v) => typeof v === 'boolean' },
  touchMode: { default: 'gamepad', check: (v) => v === 'gamepad' || v === 'hex' },
  cyclesPerFrame: { default: 10, check: (v) => Number.isInteger(v) && v >= 1 && v <= 1000 },
  volume: { default: 0.5, check: (v) => typeof v === 'number' && v >= 0 && v <= 1 },
  muted: { default: false, check: (v) => typeof v === 'boolean' },
});

export function defaults() {
  return Object.fromEntries(Object.entries(SCHEMA).map(([k, s]) => [k, s.default]));
}

/** Keep only valid known keys from `obj`; invalid values fall back to defaults. */
export function sanitize(obj) {
  const out = defaults();
  if (obj && typeof obj === 'object') {
    for (const [k, s] of Object.entries(SCHEMA)) if (k in obj && s.check(obj[k])) out[k] = obj[k];
  }
  return out;
}

/** Upgrade older saved shapes. v1 stored `speed` instead of `cyclesPerFrame` and `sound: bool`. */
export function migrate(data) {
  if (!data || typeof data !== 'object') return {};
  const v = Number.isInteger(data.version) ? data.version : 1;
  const s = { ...(data.values ?? data) };
  if (v < 2) {
    if ('speed' in s) { s.cyclesPerFrame = s.speed; delete s.speed; }
    if ('sound' in s) { s.muted = !s.sound; delete s.sound; }
  }
  return s;
}

export function serialize(values) {
  return JSON.stringify({ version: SETTINGS_VERSION, values: sanitize(values) });
}

export function parse(text) {
  try { return sanitize(migrate(JSON.parse(text))); } catch { return defaults(); }
}

/** Minimal Storage-compatible in-memory backend. */
export class MemoryStorage {
  constructor() { this.map = new Map(); }
  getItem(k) { return this.map.has(k) ? this.map.get(k) : null; }
  setItem(k, v) { this.map.set(k, String(v)); }
  removeItem(k) { this.map.delete(k); }
}

export class SettingsStore {
  /** @param backend a Storage-like object (or undefined/throwing) */
  constructor(backend) {
    this.memory = new MemoryStorage();
    this.backend = backend ?? this.memory;
    this.usingMemory = !backend;
    this.listeners = new Set();
    this.values = this.#load();
  }
  #safe(fn) {
    try { return fn(this.backend); } catch {
      this.backend = this.memory; this.usingMemory = true; return fn(this.memory);
    }
  }
  #load() {
    const raw = this.#safe((b) => b.getItem(STORAGE_KEY));
    return raw == null ? defaults() : parse(raw);
  }
  get(key) { return this.values[key]; }
  all() { return { ...this.values }; }
  /** Set one key; returns false (and changes nothing) if the value is invalid or the key unknown. */
  set(key, value) {
    const s = SCHEMA[key];
    if (!s || !s.check(value)) return false;
    if (this.values[key] === value) return true;
    this.values[key] = value;
    this.#save();
    for (const fn of this.listeners) fn(key, value);
    return true;
  }
  reset() {
    this.values = defaults();
    this.#safe((b) => b.removeItem(STORAGE_KEY));
    for (const fn of this.listeners) fn(null, this.all());
  }
  onChange(fn) { this.listeners.add(fn); return () => this.listeners.delete(fn); }
  #save() { this.#safe((b) => b.setItem(STORAGE_KEY, serialize(this.values))); }
}

/** Pick the browser's localStorage if usable, else undefined (store falls back to memory). */
export function detectBackend(g = globalThis) {
  try {
    const ls = g.localStorage;
    if (!ls) return undefined;
    ls.setItem('__probe', '1'); ls.removeItem('__probe');
    return ls;
  } catch { return undefined; }
}
