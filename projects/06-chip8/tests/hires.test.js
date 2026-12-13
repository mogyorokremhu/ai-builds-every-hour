import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { Display, HIRES_WIDTH, HIRES_HEIGHT } from '../src/display.js';
import { decode } from '../src/decoder.js';
import { disasmOp } from '../src/disasm.js';
import { saveState, loadState } from '../src/savestate.js';
import { litRuns } from '../src/canvas-renderer.js';
import { renderAscii } from '../src/ascii.js';

const boot = (words) => {
  const m = new Machine();
  m.loadRom(words.flatMap((w) => [w >> 8, w & 0xff]));
  return m;
};

test('decoder names 00FF HIGH and 00FE LOW', () => {
  assert.equal(decode(0x00ff).name, 'HIGH');
  assert.equal(decode(0x00fe).name, 'LOW');
});

test('00FF switches to 128x64 and clears; 00FE switches back', () => {
  const m = boot([0x6000, 0xa200, 0xd001, 0x00ff, 0x00fe]);
  m.step(); m.step(); m.step();
  assert.ok(m.display.count() > 0);
  m.step();
  assert.equal(m.display.hires, true);
  assert.equal(m.display.pixels.length, HIRES_WIDTH * HIRES_HEIGHT);
  assert.equal(m.display.count(), 0);
  m.step();
  assert.equal(m.display.hires, false);
  assert.equal(m.display.width, 64);
});

test('hires sprites use the full 128x64 area and clip/wrap there', () => {
  const d = new Display();
  d.setHires(true);
  d.drawSprite(120, 60, [0xff, 0xff]);
  assert.equal(d.get(127, 60), 1);
  assert.equal(d.get(127, 61), 1);
  assert.equal(d.drawSprite(100, 10, [0x80]), 0);
  assert.equal(d.get(100, 10), 1);
  assert.equal(d.drawSprite(228, 74, [0x80]), 1); // start wraps modulo 128x64
  const w = new Display({ wrap: true });
  w.setHires(true);
  w.drawSprite(124, 63, [0xff, 0xff]);
  assert.equal(w.get(0, 63), 1);
  assert.equal(w.get(0, 0), 1);
});

test('reset returns to low resolution', () => {
  const m = boot([0x00ff]);
  m.step();
  m.reset();
  assert.equal(m.display.hires, false);
  assert.equal(m.display.pixels.length, 64 * 32);
});

test('disassembler prints HIGH / LOW', () => {
  assert.match(disasmOp(0x00ff), /HIGH/);
  assert.match(disasmOp(0x00fe), /LOW/);
});

test('save state keeps hires mode', () => {
  const m = boot([0x00ff, 0xa200, 0x6070, 0x613c, 0xd011]);
  for (let i = 0; i < 5; i++) m.step();
  const s = JSON.parse(JSON.stringify(saveState(m)));
  const m2 = new Machine();
  loadState(m2, s);
  assert.equal(m2.display.hires, true);
  assert.deepEqual(m2.display.pixels, m.display.pixels);
});

test('renderers follow the display size', () => {
  const d = new Display();
  d.setHires(true);
  d.drawSprite(127, 63, [0x80]);
  assert.deepEqual(litRuns(d), [{ x: 127, y: 63, w: 1 }]);
  assert.equal(renderAscii(d).split('\n').length, 64);
});
