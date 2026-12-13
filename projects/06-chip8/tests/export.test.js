import test from 'node:test';
import assert from 'node:assert/strict';
import zlib from 'node:zlib';
import { Machine } from '../src/machine.js';
import { crc32, adler32, toPNG, toGIF, recordGIF } from '../src/export.js';

const blank = () => new Uint8Array(64 * 32);
const readU32 = (b, o) => ((b[o] << 24) | (b[o + 1] << 16) | (b[o + 2] << 8) | b[o + 3]) >>> 0;

test('checksums match known values', () => {
  const s = Uint8Array.from('123456789', (c) => c.charCodeAt(0));
  assert.equal(crc32(s), 0xcbf43926);
  assert.equal(adler32(s), 0x091e01de);
});

test('PNG has signature, size and inflates to the pixels', () => {
  const px = blank(); px[0] = 1; px[65] = 1;
  const png = toPNG(px, { scale: 2 });
  assert.deepEqual([...png.slice(0, 8)], [137, 80, 78, 71, 13, 10, 26, 10]);
  assert.equal(readU32(png, 16), 128);
  assert.equal(readU32(png, 20), 64);
  const idatLen = readU32(png, 33);
  const raw = zlib.inflateSync(Buffer.from(png.slice(41, 41 + idatLen)));
  assert.equal(raw.length, (128 + 1) * 64);
  assert.equal(raw[1], 255);
  assert.equal(raw[2], 255);
  assert.equal(raw[3], 0);
  assert.equal(raw[0], 0);
});

test('PNG chunk CRCs verify', () => {
  const png = toPNG(blank());
  let pos = 8;
  while (pos < png.length) {
    const len = readU32(png, pos);
    assert.equal(crc32(png.slice(pos + 4, pos + 8 + len)), readU32(png, pos + 8 + len));
    pos += 12 + len;
  }
});

test('GIF header, dimensions, loop block and trailer', () => {
  const a = blank(), b = blank(); b.fill(1);
  const gif = toGIF([a, b], { scale: 3, delay: 7 });
  assert.equal(String.fromCharCode(...gif.slice(0, 6)), 'GIF89a');
  assert.equal(gif[6] | (gif[7] << 8), 192);
  assert.equal(gif[8] | (gif[9] << 8), 96);
  assert.equal(gif.at(-1), 0x3b);
  assert.equal(gif.filter((_, i) => gif[i] === 0x21 && gif[i + 1] === 0xf9).length >= 2, true);
  assert.ok(String.fromCharCode(...gif).includes('NETSCAPE2.0'));
});

test('rejects bad input', () => {
  assert.throws(() => toPNG(new Uint8Array(5)), RangeError);
  assert.throws(() => toPNG(blank(), { scale: 0 }), RangeError);
  assert.throws(() => toGIF([]), RangeError);
});

test('recordGIF captures frames from a running machine', () => {
  const m = new Machine();
  m.loadRom([0x60, 0x00, 0xa0, 0x50, 0x70, 0x01, 0x61, 0x05, 0xd0, 0x15, 0x12, 0x04]);
  const gif = recordGIF(m, { frames: 3, every: 20 });
  assert.equal(String.fromCharCode(...gif.slice(0, 3)), 'GIF');
  assert.equal(gif.at(-1), 0x3b);
});
