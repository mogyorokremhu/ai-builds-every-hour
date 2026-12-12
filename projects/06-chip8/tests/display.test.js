import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { Display, WIDTH, HEIGHT } from '../src/display.js';

const run = (words) => {
  const m = new Machine();
  m.loadRom(words.flatMap((w) => [w >> 8, w & 0xff]));
  return m;
};

test('new display is blank and 64x32', () => {
  const d = new Display();
  assert.equal(d.pixels.length, WIDTH * HEIGHT);
  assert.equal(d.count(), 0);
});

test('drawSprite XORs and reports collision', () => {
  const d = new Display();
  assert.equal(d.drawSprite(0, 0, [0xff]), 0);
  assert.equal(d.count(), 8);
  assert.equal(d.drawSprite(4, 0, [0xff]), 1);
  assert.equal(d.get(3, 0), 1);
  assert.equal(d.get(4, 0), 0);
  assert.equal(d.get(11, 0), 1);
});

test('sprite clips at the right and bottom edges', () => {
  const d = new Display();
  d.drawSprite(60, 30, [0xff, 0xff, 0xff]);
  assert.equal(d.count(), 4 * 2);
});

test('start position wraps modulo screen size', () => {
  const d = new Display();
  d.drawSprite(66, 33, [0x80]);
  assert.equal(d.get(2, 1), 1);
});

test('00E0 clears the screen', () => {
  const m = run([0x6000, 0xa050, 0xd005, 0x00e0]);
  m.run(3);
  assert.ok(m.display.count() > 0);
  m.step();
  assert.equal(m.display.count(), 0);
});

test('Dxyn draws the font glyph and sets VF on redraw', () => {
  const m = run([0x6005, 0x6105, 0xa050, 0xd015, 0xd015]);
  m.run(4);
  assert.equal(m.cpu.getV(0xf), 0);
  assert.equal(m.display.get(5, 5), 1); // top-left of '0' glyph (0xF0)
  m.step();
  assert.equal(m.cpu.getV(0xf), 1);
  assert.equal(m.display.count(), 0);
});

test('reset clears the display', () => {
  const m = run([0xa050, 0xd005]);
  m.run(2);
  m.reset();
  assert.equal(m.display.count(), 0);
});
