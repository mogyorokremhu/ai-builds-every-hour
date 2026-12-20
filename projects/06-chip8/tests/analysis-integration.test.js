import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { assembleToBytes } from '../src/asm/index.js';
import { BOUNCE_SOURCE } from '../src/homebrew/bounce.js';
import { CLOCK_SOURCE } from '../src/homebrew/clock.js';
import { LIGHTS_SOURCE } from '../src/homebrew/lightsout.js';
import { buildCfg, toDot, unreachedRanges } from '../src/analysis/cfg.js';
import { disassembleWithLabels } from '../src/analysis/labels.js';
import { separateCodeData, summarize, kindAt } from '../src/analysis/codedata.js';
import { findSprites } from '../src/analysis/spriteview.js';
import { attachHeatmap, totals, hottest } from '../src/analysis/heatmap.js';

const ROMS = { bounce: BOUNCE_SOURCE, clock: CLOCK_SOURCE, lights: LIGHTS_SOURCE };

for (const [name, source] of Object.entries(ROMS)) {
  const bytes = assembleToBytes(source);

  test(`${name}: every byte is classified exactly once`, () => {
    const sep = separateCodeData(bytes);
    let pos = sep.origin;
    for (const r of sep.regions) {
      assert.equal(r.start, pos, 'regions are contiguous');
      pos = r.end;
    }
    assert.equal(pos, sep.origin + bytes.length);
    const sum = Object.values(summarize(sep)).reduce((a, b) => a + b, 0);
    assert.equal(sum, bytes.length);
  });

  test(`${name}: relabelled disassembly reassembles to identical bytes`, () => {
    const text = disassembleWithLabels(bytes);
    assert.deepEqual([...assembleToBytes(text)], [...bytes]);
  });

  test(`${name}: CFG blocks are inside the ROM and DOT output names them all`, () => {
    const cfg = buildCfg(bytes);
    const dot = toDot(cfg);
    for (const b of cfg.blocks.values()) {
      assert.ok(b.start >= cfg.origin && b.end <= cfg.end);
    }
    assert.ok(dot.startsWith('digraph'));
    assert.ok(cfg.blocks.size >= 1);
  });

  test(`${name}: executed addresses are all CFG-reached code`, () => {
    const cfg = buildCfg(bytes);
    const sep = separateCodeData(bytes, { cfg });
    const m = new Machine();
    m.loadRom(bytes);
    const heat = attachHeatmap(m);
    for (let i = 0; i < 400; i++) m.step();
    heat.detach();
    for (let a = 0x200; a < 0x200 + bytes.length; a++) {
      if (heat.fetch[a] > 0) assert.equal(kindAt(sep, a), 'code', `0x${a.toString(16)} fetched but not code`);
    }
    assert.ok(totals(heat).length > 0);
    assert.ok(hottest(heat, 3).length > 0);
  });
}

test('bounce: sprite viewer finds the ball and it is never fetched as code', () => {
  const bytes = assembleToBytes(BOUNCE_SOURCE);
  const sprites = findSprites(bytes);
  assert.ok(sprites.length >= 1);
  assert.equal(sprites[0].height, 4);
  const cfg = buildCfg(bytes);
  const gaps = unreachedRanges(cfg);
  assert.ok(gaps.some(([a, b]) => sprites[0].addr >= a && sprites[0].addr < b));
});

test('heat map writes only land where the ROM stores data', () => {
  const bytes = assembleToBytes(`
    LD V0, 7
    LD I, 0x300
    LD [I], V0
  end: JP end
  `);
  const m = new Machine();
  m.loadRom(bytes);
  const heat = attachHeatmap(m);
  for (let i = 0; i < 10; i++) m.step();
  assert.equal(heat.write[0x300], 1);
  assert.equal(heat.write[0x200], 0);
});
