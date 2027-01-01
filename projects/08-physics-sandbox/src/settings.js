// Phase 20.2: settings panel model and persistence. A typed schema (bool / number / choice) with defaults,
// validation and clamping, a change-listener API, text panel rows, and JSON save/load that survives
// unknown keys, wrong types and corrupt input. Storage is injectable (localStorage-like get/set).

export const SETTINGS_KEY = 'physics-sandbox.settings.v1';

/** The schema: key -> { type, default, label, group, min/max/step | options }. */
export const SCHEMA = {
  gravity: { type: 'number', default: 9.81, min: 0, max: 40, step: 0.1, label: 'Gravity (m/s²)', group: 'World' },
  substeps: { type: 'number', default: 4, min: 1, max: 16, step: 1, integer: true, label: 'Substeps', group: 'World' },
  allowSleep: { type: 'bool', default: true, label: 'Allow sleeping', group: 'World' },
  showGrid: { type: 'bool', default: true, label: 'Show grid', group: 'View' },
  showJoints: { type: 'bool', default: true, label: 'Show joints', group: 'View' },
  showContacts: { type: 'bool', default: false, label: 'Show contacts', group: 'View' },
  debugDraw: { type: 'choice', default: 'off', options: ['off', 'outline', 'aabb', 'islands'], label: 'Debug overlay', group: 'View' },
  colorScheme: { type: 'choice', default: 'dark', options: ['dark', 'light', 'contrast'], label: 'Color scheme', group: 'View' },
  soundVolume: { type: 'number', default: 0.6, min: 0, max: 1, step: 0.05, label: 'Sound volume', group: 'Audio' },
  impactSounds: { type: 'bool', default: true, label: 'Impact sounds', group: 'Audio' },
};

/** Coerce a raw value to the schema entry's type; returns { ok, value } (value is the default when !ok). */
export function coerce(key, raw) {
  const s = SCHEMA[key];
  if (!s) return { ok: false, value: undefined };
  if (s.type === 'bool') return typeof raw === 'boolean' ? { ok: true, value: raw } : { ok: false, value: s.default };
  if (s.type === 'choice') return s.options.includes(raw) ? { ok: true, value: raw } : { ok: false, value: s.default };
  if (typeof raw !== 'number' || !Number.isFinite(raw)) return { ok: false, value: s.default };
  let v = Math.min(s.max, Math.max(s.min, raw));
  if (s.integer) v = Math.round(v);
  return { ok: true, value: v };
}

export const defaults = () => Object.fromEntries(Object.entries(SCHEMA).map(([k, s]) => [k, s.default]));

/** Create a settings store. Listeners get (key, newValue, oldValue) on every real change. */
export function createSettings(initial = {}) {
  const values = defaults();
  for (const [k, raw] of Object.entries(initial)) {
    const c = coerce(k, raw);
    if (c.ok) values[k] = c.value;
  }
  const listeners = new Set();
  return {
    get: (key) => values[key],
    all: () => ({ ...values }),
    set(key, raw) {
      if (!(key in SCHEMA)) throw new Error(`unknown setting: ${key}`);
      const c = coerce(key, raw);
      if (!c.ok) throw new Error(`invalid value for ${key}: ${String(raw)}`);
      const old = values[key];
      if (old === c.value) return false;
      values[key] = c.value;
      for (const fn of [...listeners]) fn(key, c.value, old);
      return true;
    },
    reset(key) {
      const keys = key ? [key] : Object.keys(SCHEMA);
      for (const k of keys) this.set(k, SCHEMA[k].default);
    },
    onChange(fn) { listeners.add(fn); return () => listeners.delete(fn); },
    isDefault: () => Object.keys(SCHEMA).every((k) => values[k] === SCHEMA[k].default),
  };
}

/** Step a setting up/down: toggles bools, cycles choices, nudges numbers by step. Returns the new value. */
export function nudge(settings, key, dir = 1) {
  const s = SCHEMA[key];
  if (!s) throw new Error(`unknown setting: ${key}`);
  const cur = settings.get(key);
  let next;
  if (s.type === 'bool') next = !cur;
  else if (s.type === 'choice') next = s.options[(s.options.indexOf(cur) + (dir >= 0 ? 1 : -1) + s.options.length) % s.options.length];
  else next = Math.round((cur + (dir >= 0 ? 1 : -1) * s.step) / s.step * 1e6) / 1e6 * s.step;
  settings.set(key, s.type === 'number' ? Math.round(next * 1e6) / 1e6 : next);
  return settings.get(key);
}

/** Panel rows grouped in schema order: [{ group, rows: [{ key, label, text, changed }] }]. */
export function panelRows(settings) {
  const groups = [];
  for (const [key, s] of Object.entries(SCHEMA)) {
    let g = groups.find((x) => x.group === s.group);
    if (!g) groups.push((g = { group: s.group, rows: [] }));
    const v = settings.get(key);
    g.rows.push({ key, label: s.label, text: s.type === 'bool' ? (v ? 'on' : 'off') : String(v), changed: v !== s.default });
  }
  return groups;
}

export function renderPanel(settings) {
  const lines = [];
  for (const g of panelRows(settings)) {
    lines.push(`[${g.group}]`);
    for (const r of g.rows) lines.push(`  ${r.label.padEnd(20)} ${r.text}${r.changed ? ' *' : ''}`);
  }
  return lines.join('\n');
}

/** JSON string with a version envelope. */
export const serialize = (settings) => JSON.stringify({ version: 1, values: settings.all() });

/** Parse saved JSON into a settings store; corrupt input or bad fields fall back to defaults. */
export function deserialize(text) {
  let data;
  try { data = JSON.parse(text); } catch { return createSettings(); }
  if (!data || typeof data !== 'object' || data.version !== 1 || typeof data.values !== 'object' || !data.values) return createSettings();
  return createSettings(data.values);
}

/** Persist to a localStorage-like { getItem, setItem }; returns false when storage throws. */
export function saveSettings(settings, storage) {
  try { storage.setItem(SETTINGS_KEY, serialize(settings)); return true; } catch { return false; }
}

export function loadSettings(storage) {
  try {
    const raw = storage.getItem(SETTINGS_KEY);
    return raw == null ? createSettings() : deserialize(raw);
  } catch { return createSettings(); }
}

/** Auto-save on change; returns an unsubscribe function. */
export function autoSave(settings, storage) {
  return settings.onChange(() => { saveSettings(settings, storage); });
}
