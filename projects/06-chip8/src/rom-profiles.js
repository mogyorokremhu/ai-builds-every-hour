// Per-ROM config profiles: remember the quirks, speed, palette and key overrides that suit one ROM.
// Profiles are keyed by the ROM's content fingerprint, so they survive renames. A ProfileStore resolves
// the settings for a ROM in layers: saved profile > built-in ROM database > automatic quirk detection.
import { fingerprint, identify } from './rom-db.js';
import { makeQuirks } from './quirks.js';
import { PALETTES } from './palette.js';
import { detectQuirks } from './quirk-detect.js';
import { Machine } from './machine.js';

export const PROFILE_VERSION = 1;
export const MIN_SPEED = 1;
export const MAX_SPEED = 2000;

/** Validate a profile object and return a clean copy; throws RangeError/TypeError with a clear message. */
export function normaliseProfile(p) {
  if (!p || typeof p !== 'object') throw new TypeError('profile must be an object');
  const out = {};
  if (p.quirks !== undefined) out.quirks = { ...makeQuirks(p.quirks) }; // validates preset names and flags
  if (p.cyclesPerFrame !== undefined) {
    const n = p.cyclesPerFrame;
    if (!Number.isInteger(n) || n < MIN_SPEED || n > MAX_SPEED) {
      throw new RangeError(`cyclesPerFrame must be an integer from ${MIN_SPEED} to ${MAX_SPEED}`);
    }
    out.cyclesPerFrame = n;
  }
  if (p.palette !== undefined) {
    if (!Object.hasOwn(PALETTES, p.palette)) throw new RangeError(`unknown palette "${p.palette}"`);
    out.palette = p.palette;
  }
  if (p.keys !== undefined) {
    const keys = {};
    for (const [ch, hex] of Object.entries(p.keys)) {
      if (ch.length !== 1) throw new RangeError(`key binding "${ch}" must be a single character`);
      if (!Number.isInteger(hex) || hex < 0 || hex > 15) throw new RangeError(`key "${ch}" must map to 0-15`);
      keys[ch.toLowerCase()] = hex;
    }
    out.keys = keys;
  }
  if (p.notes !== undefined) out.notes = String(p.notes).slice(0, 500);
  return out;
}

/** Build a profile from a quirk-detection result (only sensitive flags become overrides). */
export function profileFromDetection(detection) {
  return normaliseProfile({ quirks: detection.recommended, notes: `auto: ${detection.confidence} confidence` });
}

export class ProfileStore {
  constructor() { this.profiles = new Map(); }

  get size() { return this.profiles.size; }

  /** Save (replace) the profile for these ROM bytes. Returns the stored copy. */
  set(bytes, profile) {
    const clean = normaliseProfile(profile);
    this.profiles.set(fingerprint(bytes), clean);
    return clean;
  }

  /** Merge changes into the existing profile (creating it if needed). */
  update(bytes, changes) {
    const id = fingerprint(bytes);
    const merged = { ...(this.profiles.get(id) ?? {}), ...changes };
    if (changes.keys && this.profiles.get(id)?.keys) merged.keys = { ...this.profiles.get(id).keys, ...changes.keys };
    this.profiles.set(id, normaliseProfile(merged));
    return this.profiles.get(id);
  }

  get(bytes) { const p = this.profiles.get(fingerprint(bytes)); return p ? structuredClone(p) : null; }
  has(bytes) { return this.profiles.has(fingerprint(bytes)); }
  delete(bytes) { return this.profiles.delete(fingerprint(bytes)); }
  clear() { this.profiles.clear(); }

  /**
   * Settings to run a ROM with, plus where each layer came from.
   * @returns {{quirks: object, cyclesPerFrame: number, palette: string, keys: object, source: string, notes?: string}}
   */
  resolve(bytes, { detect = false } = {}) {
    const defaults = { cyclesPerFrame: 12, palette: 'classic', keys: {} };
    const saved = this.get(bytes);
    if (saved) {
      return { ...defaults, ...saved, quirks: saved.quirks ?? { ...makeQuirks('default') }, source: 'profile' };
    }
    const known = identify(bytes);
    if (known) return { ...defaults, quirks: { ...makeQuirks(known.quirks) }, source: 'rom-db', notes: known.description };
    if (detect) {
      const d = detectQuirks(bytes);
      return { ...defaults, quirks: { ...makeQuirks(d.recommended) }, source: 'detected', notes: `${d.confidence} confidence` };
    }
    return { ...defaults, quirks: { ...makeQuirks('default') }, source: 'default' };
  }

  /** Create a Machine configured for the ROM and load it. Returns { machine, settings }. */
  boot(bytes, opts = {}) {
    const settings = this.resolve(bytes, opts);
    const machine = new Machine({ quirks: settings.quirks });
    machine.loadRom(bytes);
    return { machine, settings };
  }

  /** Serialise to a JSON string (stable key order) for localStorage or download. */
  toJSON() {
    const profiles = {};
    for (const id of [...this.profiles.keys()].sort()) profiles[id] = this.profiles.get(id);
    return { version: PROFILE_VERSION, profiles };
  }

  /** Load from a parsed object or JSON string; invalid entries are skipped and reported. */
  static fromJSON(data) {
    const obj = typeof data === 'string' ? JSON.parse(data) : data;
    if (!obj || obj.version !== PROFILE_VERSION || typeof obj.profiles !== 'object') {
      throw new RangeError('unsupported profile file');
    }
    const store = new ProfileStore();
    const skipped = [];
    for (const [id, p] of Object.entries(obj.profiles)) {
      try {
        if (!/^[0-9a-f]{8}$/.test(id)) throw new RangeError('bad id');
        store.profiles.set(id, normaliseProfile(p));
      } catch (e) { skipped.push({ id, error: e.message }); }
    }
    store.skipped = skipped;
    return store;
  }
}

/** Translate a profile's key overrides on top of a base char->hex map. */
export function applyKeyOverrides(baseMap, keys = {}) {
  const map = { ...baseMap };
  const taken = new Set(Object.values(keys));
  for (const [ch, hex] of Object.entries(map)) if (taken.has(hex) && !(ch in keys)) delete map[ch];
  return { ...map, ...keys };
}
