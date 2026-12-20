import test from 'node:test';
import assert from 'node:assert/strict';
import { assembleToBytes } from '../src/asm/index.js';
import { drawHeights, decodeSprite, renderRows, findSprites, formatSpriteSheet } from '../src/analysis/spriteview.js';
import { buildCfg } from '../src/analysis/cfg.js';

const src = `
start: LD I, box
  DRW V0, V1, 4
  LD I, big
  DRW V0, V1, 0
  JP start
box: db 0xF0, 0x90, 0x90, 0xF0
big: db 0xFF,0xFF, 0x80,0x01, 0x80,0x01, 0xFF,0xFF, 0x80,0x01, 0x80,0x01, 0xFF,0xFF, 0x80,0x01, 0x80,0x01, 0xFF,0xFF, 0x80,0x01, 0x80,0x01, 0xFF,0xFF, 0x80,0x01, 0x80,0x01, 0xFF,0xFF
`;
const bytes = assembleToBytes(src);

test('draw heights follow LD I', () => {
  const h = drawHeights(buildCfg(bytes));
  assert.deepEqual([...h.get(0x20a)], [4]);
  assert.deepEqual([...h.get(0x20e)], [0]);
});

test('decode and render a sprite', () => {
  const rows = decodeSprite(bytes, 0x20a, { height: 4 });
  assert.equal(renderRows(rows, { on: '#', off: '.' }), '####....\n#..#....\n#..#....\n####....');
});

test('findSprites sizes sprites from DRW', () => {
  const sp = findSprites(bytes);
  assert.equal(sp.length, 2);
  assert.equal(sp[0].height, 4);
  assert.equal(sp[0].wide, false);
  assert.equal(sp[1].wide, true);
  assert.equal(sp[1].height, 16);
  assert.equal(sp[1].rows[1].length, 16);
  assert.equal(sp[1].rows[1][0], 1);
  assert.equal(sp[1].rows[1][15], 1);
  assert.equal(sp[1].rows[1][14], 0);
});

test('sprite sheet text', () => {
  const t = formatSpriteSheet(findSprites(bytes), { on: '#', off: '.' });
  assert.match(t, /0x20A {2}8x4 {2}DRW height 4 {2}loaded at 0x200/);
  assert.match(t, /16x16/);
});

test('no sprites', () => {
  assert.equal(formatSpriteSheet(findSprites(assembleToBytes('JP 0x200'))), '(no sprites found)');
});
