// Share a scene via the URL hash (task 11.5): scene JSON -> LZSS bytes -> base64url.
import { sceneToJson } from './scene_serialize.js';
import { worldFromJson } from './scene_deserialize.js';

export const SHARE_PREFIX = '#scene=1.';
const WINDOW = 4095, MIN_MATCH = 3, MAX_MATCH = 18;

/** LZSS-compress a byte array. Groups of 8 items are preceded by a flag byte (bit set = match). */
export function lzCompress(bytes) {
  const out = [];
  const head = new Map();
  let i = 0;
  while (i < bytes.length) {
    const flagPos = out.length; out.push(0);
    let flags = 0;
    for (let bit = 0; bit < 8 && i < bytes.length; bit++) {
      let bestLen = 0, bestOff = 0;
      if (i + MIN_MATCH <= bytes.length) {
        const key = bytes[i] | (bytes[i + 1] << 8) | (bytes[i + 2] << 16);
        const cands = head.get(key);
        if (cands) {
          for (let c = cands.length - 1; c >= 0 && c >= cands.length - 32; c--) {
            const p = cands[c];
            if (i - p > WINDOW) break;
            let l = 0;
            while (l < MAX_MATCH && i + l < bytes.length && bytes[p + l] === bytes[i + l]) l++;
            if (l > bestLen) { bestLen = l; bestOff = i - p; }
          }
        }
      }
      const adv = bestLen >= MIN_MATCH ? bestLen : 1;
      if (bestLen >= MIN_MATCH) {
        flags |= 1 << bit;
        out.push(bestOff >> 4, ((bestOff & 15) << 4) | (bestLen - MIN_MATCH));
      } else out.push(bytes[i]);
      for (let k = 0; k < adv; k++) {
        if (i + k + MIN_MATCH <= bytes.length) {
          const key = bytes[i + k] | (bytes[i + k + 1] << 8) | (bytes[i + k + 2] << 16);
          let a = head.get(key); if (!a) head.set(key, (a = []));
          a.push(i + k);
        }
      }
      i += adv;
    }
    out[flagPos] = flags;
  }
  return Uint8Array.from(out);
}

/** Inverse of lzCompress. Throws on corrupt input. */
export function lzDecompress(data) {
  const out = [];
  let i = 0;
  while (i < data.length) {
    const flags = data[i++];
    for (let bit = 0; bit < 8 && i < data.length; bit++) {
      if (flags & (1 << bit)) {
        if (i + 1 >= data.length) throw new Error('truncated match');
        const off = (data[i] << 4) | (data[i + 1] >> 4);
        const len = (data[i + 1] & 15) + MIN_MATCH;
        i += 2;
        if (off === 0 || off > out.length) throw new Error('bad match offset');
        for (let k = 0; k < len; k++) out.push(out[out.length - off]);
      } else out.push(data[i++]);
    }
  }
  return Uint8Array.from(out);
}

export function toBase64Url(bytes) {
  return Buffer.from(bytes).toString('base64').replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}

export function fromBase64Url(s) {
  if (!/^[A-Za-z0-9_-]*$/.test(s)) throw new Error('invalid base64url');
  return new Uint8Array(Buffer.from(s.replace(/-/g, '+').replace(/_/g, '/'), 'base64'));
}

/** Encode text into a share hash such as "#scene=1.abc...". */
export function encodeShareText(text) {
  return SHARE_PREFIX + toBase64Url(lzCompress(new TextEncoder().encode(text)));
}

export function decodeShareText(hash) {
  if (typeof hash !== 'string' || !hash.startsWith(SHARE_PREFIX)) throw new Error('not a scene share hash');
  return new TextDecoder().decode(lzDecompress(fromBase64Url(hash.slice(SHARE_PREFIX.length))));
}

export const shareWorld = (world) => encodeShareText(sceneToJson(world));
export const worldFromShare = (hash) => worldFromJson(decodeShareText(hash));

/** Ratio of hash length to raw JSON length (lower is better). */
export function shareRatio(world) {
  return shareWorld(world).length / sceneToJson(world).length;
}
