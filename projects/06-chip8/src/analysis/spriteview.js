// Sprite viewer for data regions: finds sprites in a ROM (via LD I + DRW) and renders them as ASCII.
import { buildCfg } from './cfg.js';
import { separateCodeData } from './codedata.js';

/**
 * Heights used with each I address: scans reached instructions in address order, remembering the
 * latest `LD I, nnn` and recording the `DRW Vx,Vy,n` that follows it. n=0 means a 16x16 SCHIP sprite.
 * @returns {Map<number, Set<number>>} address -> set of draw heights
 */
export function drawHeights(cfg) {
  const out = new Map();
  let lastI = null;
  const infos = [...cfg.instructions.values()].sort((a, b) => a.addr - b.addr);
  for (const info of infos) {
    if (info.op >> 12 === 0xa) lastI = info.op & 0xfff;
    else if (info.op >> 12 === 0xd && lastI !== null) {
      if (!out.has(lastI)) out.set(lastI, new Set());
      out.get(lastI).add(info.op & 0xf);
    }
  }
  return out;
}

/** Decode `rows` bytes (width 8) or 2*rows bytes (width 16) into arrays of 0/1 pixels. */
export function decodeSprite(bytes, addr, { height, wide = false, origin = 0x200 } = {}) {
  const rows = [];
  const step = wide ? 2 : 1;
  for (let r = 0; r < height; r++) {
    const i = addr - origin + r * step;
    const word = wide ? ((bytes[i] ?? 0) << 8) | (bytes[i + 1] ?? 0) : (bytes[i] ?? 0);
    const w = wide ? 16 : 8;
    const row = [];
    for (let b = w - 1; b >= 0; b--) row.push((word >> b) & 1);
    rows.push(row);
  }
  return rows;
}

/** Render pixel rows as text. */
export function renderRows(rows, { on = '█', off = '·' } = {}) {
  return rows.map((r) => r.map((p) => (p ? on : off)).join('')).join('\n');
}

/**
 * Find all sprites in the data regions of a ROM.
 * @returns {Array<{addr:number,height:number,wide:boolean,rows:number[][],refs:number[],source:string}>}
 */
export function findSprites(bytes, { origin = 0x200, entries = [origin] } = {}) {
  const cfg = buildCfg(bytes, { origin, entries });
  const sep = separateCodeData(bytes, { origin, entries, cfg });
  const heights = drawHeights(cfg);
  const sprites = [];
  for (const reg of sep.regions) {
    if (reg.kind !== 'sprite') continue;
    const len = reg.end - reg.start;
    const hs = heights.get(reg.start);
    let height, wide = false, source;
    if (hs && hs.size) {
      const n = Math.max(...hs);
      wide = n === 0;
      height = wide ? 16 : n;
      source = `DRW height ${n}`;
    } else { height = Math.min(len, 15); source = 'region length'; }
    const need = wide ? height * 2 : height;
    if (need > len) { height = wide ? Math.floor(len / 2) : len; source += ' (clipped)'; }
    if (height <= 0) continue;
    sprites.push({ addr: reg.start, height, wide, rows: decodeSprite(bytes, reg.start, { height, wide, origin }), refs: reg.refs, source });
  }
  return sprites;
}

/** Text sheet of every sprite with address, size and where it is loaded from. */
export function formatSpriteSheet(sprites, opts) {
  if (!sprites.length) return '(no sprites found)';
  const h = (n) => '0x' + n.toString(16).toUpperCase().padStart(3, '0');
  return sprites.map((s) => {
    const head = `${h(s.addr)}  ${s.wide ? 16 : 8}x${s.height}  ${s.source}  loaded at ${s.refs.map(h).join(', ') || '-'}`;
    return `${head}\n${renderRows(s.rows, opts)}`;
  }).join('\n\n');
}
