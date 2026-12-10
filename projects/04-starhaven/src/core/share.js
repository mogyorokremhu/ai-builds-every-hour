// Seed sharing: a short, typo-resistant code that captures the new-game options
// (seed + difficulty + start type) plus helpers to turn it into / read it from a URL.
import { hashSeed } from './rng.js';
import { normalizeSettings, DIFFICULTIES, START_TYPES } from './difficulty.js';

export const SHARE_PREFIX = 'SH1';
const ALPHABET = '0123456789ABCDEFGHJKMNPQRSTVWXYZ'; // Crockford base32 (no I, L, O, U)

const DIFF_KEYS = Object.keys(DIFFICULTIES);
const START_KEYS = Object.keys(START_TYPES);

/** 2-char checksum (base32) of a payload string. */
export function checksum(payload) {
  const h = hashSeed(`share:${payload}`);
  return ALPHABET[h & 31] + ALPHABET[(h >>> 5) & 31];
}

/** Encode seed as upper-case hex so the code survives chat apps, spaces and punctuation. */
function seedToHex(seed) {
  return [...new TextEncoder().encode(String(seed))].map((b) => b.toString(16).padStart(2, '0')).join('').toUpperCase();
}
function hexToSeed(hex) {
  if (!/^([0-9A-F]{2})+$/.test(hex)) return null;
  const bytes = hex.match(/../g).map((h) => parseInt(h, 16));
  try { return new TextDecoder('utf-8', { fatal: true }).decode(Uint8Array.from(bytes)); } catch { return null; }
}

/** Build a share code like `SH1-2A-736F6D65-K7` (version, option digits, hex seed, checksum). */
export function encodeShare({ seed, difficulty, start } = {}) {
  const s = normalizeSettings({ difficulty, start });
  if (seed === undefined || seed === null || String(seed) === '') throw new Error('share code needs a seed');
  const opts = `${DIFF_KEYS.indexOf(s.difficulty)}${START_KEYS.indexOf(s.start)}`;
  const body = `${SHARE_PREFIX}-${opts}-${seedToHex(seed)}`;
  return `${body}-${checksum(body)}`;
}

/** Decode a share code. Returns {seed, difficulty, start} or null when it is malformed or corrupted. */
export function decodeShare(code) {
  if (typeof code !== 'string') return null;
  const parts = code.trim().toUpperCase().replace(/[IL]/g, '1').replace(/O/g, '0').split('-');
  if (parts.length !== 4 || parts[0] !== SHARE_PREFIX.replace(/[IL]/g, '1')) return null;
  const [, opts, hex, ck] = parts;
  const body = `${SHARE_PREFIX}-${opts}-${hex}`;
  if (checksum(body) !== ck) return null;
  if (!/^\d\d$/.test(opts)) return null;
  const difficulty = DIFF_KEYS[Number(opts[0])], start = START_KEYS[Number(opts[1])];
  const seed = hexToSeed(hex);
  if (!difficulty || !start || seed === null) return null;
  return { seed, difficulty, start };
}

/** Full link to a game: `<base>?share=CODE`. */
export function shareUrl(base, game) {
  return `${base.split('?')[0]}?share=${encodeURIComponent(encodeShare(game))}`;
}

/** Read new-game options from URLSearchParams: a valid `share` wins over plain seed/difficulty/start. */
export function optionsFromParams(params) {
  const shared = decodeShare(params.get('share') ?? '');
  if (shared) return { ...shared, fromShare: true };
  return { seed: params.get('seed') || 'starhaven', difficulty: params.get('difficulty'), start: params.get('start'), fromShare: false };
}
