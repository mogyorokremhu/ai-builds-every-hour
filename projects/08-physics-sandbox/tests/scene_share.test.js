import test from 'node:test';
import assert from 'node:assert/strict';
import { createSceneWorld } from '../src/scenes.js';
import { sceneToJson } from '../src/scene_serialize.js';
import { lzCompress, lzDecompress, encodeShareText, decodeShareText, shareWorld, worldFromShare, shareRatio, fromBase64Url, SHARE_PREFIX } from '../src/scene_share.js';
import '../src/scene_stack.js';
import '../src/scene_dominoes.js';

test('lz round trip on assorted inputs', () => {
  for (const s of ['', 'a', 'abcabcabcabcabcabc', 'x'.repeat(1000), JSON.stringify({ a: [1, 2, 3], b: 'hello hello hello' })]) {
    const b = new TextEncoder().encode(s);
    assert.deepEqual(lzDecompress(lzCompress(b)), b);
  }
});

test('lz round trip on pseudo-random bytes', () => {
  let x = 12345; const b = new Uint8Array(3000);
  for (let i = 0; i < b.length; i++) { x = (x * 1103515245 + 12345) & 0x7fffffff; b[i] = (x >> 16) & 7; }
  assert.deepEqual(lzDecompress(lzCompress(b)), b);
});

test('repetitive text shrinks', () => {
  const t = '{"x":1.5,"y":2.5},'.repeat(200);
  assert.ok(lzCompress(new TextEncoder().encode(t)).length < t.length / 4);
});

test('hash is URL safe and prefixed; unicode survives', () => {
  const h = encodeShareText('héllo → 世界 ' + 'ab'.repeat(50));
  assert.ok(h.startsWith(SHARE_PREFIX));
  assert.match(h.slice(SHARE_PREFIX.length), /^[A-Za-z0-9_-]+$/);
  assert.equal(decodeShareText(h), 'héllo → 世界 ' + 'ab'.repeat(50));
});

test('bad input is rejected', () => {
  assert.throws(() => decodeShareText('#other=1.abc'), /share hash/);
  assert.throws(() => fromBase64Url('a+b'), /base64url/);
  assert.throws(() => decodeShareText(SHARE_PREFIX + 'AQAB'), /bad match|truncated/);
});

test('world shares and restores identically; hash is compact', () => {
  for (const name of ['stack', 'dominoes']) {
    const w = createSceneWorld(name);
    const w2 = worldFromShare(shareWorld(w)).world;
    assert.equal(sceneToJson(w2), sceneToJson(w));
    assert.ok(shareRatio(w) < 0.5, `${name} ratio ${shareRatio(w)}`);
  }
});
