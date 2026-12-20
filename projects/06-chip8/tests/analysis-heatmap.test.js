import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { assembleToBytes } from '../src/asm/index.js';
import { attachHeatmap, totals, blocks, hottest, shade, formatHeatmap } from '../src/analysis/heatmap.js';

const src = `
  LD V0, 3
  LD I, 0x300
loop:
  LD [I], V0
  LD V1, [I]
  ADD V0, 0xFF
  SE V0, 0
  JP loop
end: JP end
`;

function run(steps) {
  const m = new Machine();
  m.loadRom(assembleToBytes(src));
  const heat = attachHeatmap(m);
  for (let i = 0; i < steps; i++) m.step();
  return { m, heat };
}

test('counts fetches, reads and writes separately', () => {
  const { heat } = run(20);
  assert.ok(heat.fetch[0x200] >= 1);
  assert.ok(heat.fetch[0x204] >= 2, 'loop body fetched repeatedly');
  assert.ok(heat.write[0x300] >= 2);
  assert.ok(heat.read[0x300] >= 2);
  assert.equal(heat.read[0x204], 0, 'code is only fetched');
});

test('hottest and blocks summarise counts', () => {
  const { heat } = run(20);
  const top = hottest(heat, 3);
  assert.equal(top.length, 3);
  assert.ok(top[0].total >= top[1].total);
  const bl = blocks(heat, { blockSize: 16, start: 0x200, end: 0x210 });
  assert.equal(bl.length, 1);
  assert.equal(bl[0].total, totals(heat).slice(0x200, 0x210).reduce((a, b) => a + b, 0));
});

test('detach restores plain memory and stops counting', () => {
  const { m, heat } = run(5);
  heat.detach();
  const before = heat.fetch[0x200];
  m.memory.readWord(0x200);
  assert.equal(heat.fetch[0x200], before);
  assert.equal(Object.hasOwn(m.memory, 'read'), false);
});

test('shade scale and formatted map', () => {
  assert.equal(shade(0, 10), ' ');
  assert.equal(shade(10, 10), '█');
  const { heat } = run(20);
  const text = formatHeatmap(heat, { start: 0x200, end: 0x240, cell: 2, perRow: 16 });
  assert.match(text, /^heat map 0x200-0x240/);
  assert.equal(text.split('\n').length, 3);
});
