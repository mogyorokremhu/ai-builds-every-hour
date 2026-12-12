import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { Display } from '../src/display.js';
import { FONT_START, FONT_HEIGHT } from '../src/memory.js';

test('clipping is the default', () => {
  const d = new Display();
  d.drawSprite(60, 0, [0xff]);
  assert.equal(d.count(), 4);
  assert.equal(d.get(0, 0), 0);
});

test('wrap quirk wraps columns and rows', () => {
  const d = new Display({ wrap: true });
  d.drawSprite(60, 31, [0xff, 0xff]);
  assert.equal(d.count(), 16);
  assert.equal(d.get(3, 31), 1);
  assert.equal(d.get(3, 0), 1);
  assert.equal(d.get(59, 0), 0);
});

test('wrap sets collision on wrapped pixels', () => {
  const d = new Display({ wrap: true });
  d.drawSprite(0, 0, [0x80]);
  assert.equal(d.drawSprite(63, 0, [0xff]), 1);
});

test('Fx29 points I at each hex glyph', () => {
  for (let digit = 0; digit < 16; digit++) {
    const m = new Machine();
    m.loadRom([0x60, digit, 0xf0, 0x29]);
    m.run(2);
    assert.equal(m.cpu.I, FONT_START + digit * FONT_HEIGHT);
  }
});

test('Fx29 uses only the low nibble and draws the glyph', () => {
  const m = new Machine();
  m.loadRom([0x60, 0x1a, 0xf0, 0x29, 0x61, 0x00, 0xd1, 0x15]);
  m.run(4);
  assert.equal(m.cpu.I, FONT_START + 10 * FONT_HEIGHT);
  assert.ok(m.display.count() > 0);
});
