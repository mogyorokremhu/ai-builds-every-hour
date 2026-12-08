// Save/load with a version field. Storage is injectable so it works in Node tests (no localStorage).
import { STATE_VERSION } from './state.js';

export const SAVE_KEY = 'starhaven.save';

/** Migrations keyed by the version they upgrade FROM. */
export const MIGRATIONS = {};

export function serialize(state) {
  return JSON.stringify(state);
}

/** Parse, validate and migrate a JSON save. Throws on bad data. */
export function deserialize(text) {
  let data;
  try {
    data = JSON.parse(text);
  } catch {
    throw new Error('save is not valid JSON');
  }
  if (!data || typeof data !== 'object' || typeof data.version !== 'number') throw new Error('save has no version');
  if (data.version > STATE_VERSION) throw new Error(`save version ${data.version} is newer than game ${STATE_VERSION}`);
  while (data.version < STATE_VERSION) {
    const step = MIGRATIONS[data.version];
    if (!step) throw new Error(`no migration from version ${data.version}`);
    data = step(data);
  }
  if (!data.galaxy || !Array.isArray(data.galaxy.systems) || !data.player) throw new Error('save is missing world data');
  return data;
}

function defaultStorage() {
  return typeof localStorage !== 'undefined' ? localStorage : null;
}

export function saveGame(state, storage = defaultStorage(), key = SAVE_KEY) {
  if (!storage) return false;
  storage.setItem(key, serialize(state));
  return true;
}

/** Returns the loaded state, or null if there is no save. Corrupt saves throw. */
export function loadGame(storage = defaultStorage(), key = SAVE_KEY) {
  const text = storage?.getItem(key);
  return text ? deserialize(text) : null;
}

export function deleteSave(storage = defaultStorage(), key = SAVE_KEY) {
  storage?.removeItem(key);
}

/** Minimal in-memory Storage for tests and private-mode fallback. */
export class MemoryStorage {
  constructor() { this.m = new Map(); }
  getItem(k) { return this.m.has(k) ? this.m.get(k) : null; }
  setItem(k, v) { this.m.set(k, String(v)); }
  removeItem(k) { this.m.delete(k); }
}
