// Screenshot and animated-frame export: dependency-free PNG (stored deflate) and GIF89a (LZW) encoders.
import { WIDTH, HEIGHT } from './display.js';

const CRC_TABLE = (() => {
  const t = new Uint32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    t[n] = c >>> 0;
  }
  return t;
})();

/** CRC-32 of a byte array (PNG chunk checksum). */
export function crc32(bytes, crc = 0) {
  let c = ~crc >>> 0;
  for (let i = 0; i < bytes.length; i++) c = CRC_TABLE[(c ^ bytes[i]) & 0xff] ^ (c >>> 8);
  return ~c >>> 0;
}

/** Adler-32 checksum (zlib trailer). */
export function adler32(bytes) {
  let a = 1, b = 0;
  for (let i = 0; i < bytes.length; i++) {
    a = (a + bytes[i]) % 65521;
    b = (b + a) % 65521;
  }
  return ((b << 16) | a) >>> 0;
}

const u32be = (n) => [(n >>> 24) & 255, (n >>> 16) & 255, (n >>> 8) & 255, n & 255];

function chunk(type, data) {
  const body = new Uint8Array(4 + data.length);
  for (let i = 0; i < 4; i++) body[i] = type.charCodeAt(i);
  body.set(data, 4);
  return [...u32be(data.length), ...body, ...u32be(crc32(body))];
}

function zlibStored(raw) {
  const out = [0x78, 0x01];
  for (let pos = 0; pos < raw.length || pos === 0; pos += 65535) {
    const len = Math.min(65535, raw.length - pos);
    const last = pos + len >= raw.length ? 1 : 0;
    out.push(last, len & 255, len >> 8, ~len & 255, (~len >> 8) & 255);
    for (let i = 0; i < len; i++) out.push(raw[pos + i]);
    if (last) break;
  }
  out.push(...u32be(adler32(raw)));
  return Uint8Array.from(out);
}

function check(pixels, scale) {
  if (!Number.isInteger(scale) || scale < 1) throw new RangeError('export: scale must be a positive integer');
  if (pixels.length !== WIDTH * HEIGHT) throw new RangeError(`export: expected ${WIDTH * HEIGHT} pixels`);
}

/** Encode a frame as an 8-bit grayscale PNG. fg/bg are gray levels 0-255. */
export function toPNG(pixels, { scale = 1, fg = 255, bg = 0 } = {}) {
  check(pixels, scale);
  const w = WIDTH * scale, h = HEIGHT * scale;
  const raw = new Uint8Array((w + 1) * h);
  for (let y = 0; y < h; y++) {
    const row = y * (w + 1); // filter byte 0
    for (let x = 0; x < w; x++) raw[row + 1 + x] = pixels[Math.floor(y / scale) * WIDTH + Math.floor(x / scale)] ? fg : bg;
  }
  const ihdr = Uint8Array.from([...u32be(w), ...u32be(h), 8, 0, 0, 0, 0]);
  const sig = [137, 80, 78, 71, 13, 10, 26, 10];
  return Uint8Array.from([...sig, ...chunk('IHDR', ihdr), ...chunk('IDAT', zlibStored(raw)), ...chunk('IEND', new Uint8Array())]);
}

function lzw(indices, minCode) {
  const clear = 1 << minCode, eoi = clear + 1;
  let size = minCode + 1, next = eoi + 1, dict = new Map();
  const bytes = [];
  let acc = 0, bits = 0;
  const emit = (code) => {
    acc |= code << bits;
    bits += size;
    while (bits >= 8) { bytes.push(acc & 255); acc >>>= 8; bits -= 8; }
  };
  emit(clear);
  let prefix = indices[0];
  for (let i = 1; i < indices.length; i++) {
    const k = indices[i], key = prefix * 4096 + k;
    if (dict.has(key)) { prefix = dict.get(key); continue; }
    emit(prefix);
    if (next < 4096) {
      dict.set(key, next++);
      if (next > (1 << size) && size < 12) size++;
    } else {
      emit(clear);
      dict = new Map(); size = minCode + 1; next = eoi + 1;
    }
    prefix = k;
  }
  emit(prefix);
  emit(eoi);
  if (bits > 0) bytes.push(acc & 255);
  return bytes;
}

/**
 * Encode frames as an animated, looping GIF89a with a 2-colour palette.
 * @param {ArrayLike<number>[]} frames pixel buffers (64x32)
 * @param {{scale?:number, delay?:number, fg?:number[], bg?:number[]}} [o] delay in 1/100 s; colours as [r,g,b]
 */
export function toGIF(frames, { scale = 1, delay = 5, fg = [255, 255, 255], bg = [0, 0, 0] } = {}) {
  if (!frames.length) throw new RangeError('export: no frames');
  frames.forEach((f) => check(f, scale));
  const w = WIDTH * scale, h = HEIGHT * scale;
  const le16 = (n) => [n & 255, (n >> 8) & 255];
  const out = [...'GIF89a'].map((c) => c.charCodeAt(0));
  out.push(...le16(w), ...le16(h), 0x80, 0, 0, ...bg, ...fg);
  out.push(0x21, 0xff, 11, ...[...'NETSCAPE2.0'].map((c) => c.charCodeAt(0)), 3, 1, 0, 0, 0);
  for (const f of frames) {
    out.push(0x21, 0xf9, 4, 0, ...le16(delay), 0, 0);
    out.push(0x2c, 0, 0, 0, 0, ...le16(w), ...le16(h), 0);
    const idx = new Uint8Array(w * h);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) idx[y * w + x] = f[Math.floor(y / scale) * WIDTH + Math.floor(x / scale)] ? 1 : 0;
    out.push(2);
    const data = lzw(idx, 2);
    for (let i = 0; i < data.length; i += 255) {
      const part = data.slice(i, i + 255);
      out.push(part.length, ...part);
    }
    out.push(0);
  }
  out.push(0x3b);
  return Uint8Array.from(out);
}

/** Run a machine, grabbing a frame copy every `every` cycles, and return an animated GIF. */
export function recordGIF(machine, { frames = 20, every = 200, ...opts } = {}) {
  const grabbed = [];
  for (let i = 0; i < frames; i++) {
    for (let c = 0; c < every; c++) machine.step();
    grabbed.push(Uint8Array.from(machine.display.pixels));
  }
  return toGIF(grabbed, opts);
}
