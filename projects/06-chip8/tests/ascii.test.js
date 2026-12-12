import test from 'node:test';
import assert from 'node:assert/strict';
import { Display, WIDTH, HEIGHT } from '../src/display.js';
import { renderAscii, renderHalfBlock, frame, paintTerminal } from '../src/ascii.js';

test('renderAscii has 32 lines of 64 chars', () => {
  const lines = renderAscii(new Display()).split('\n');
  assert.equal(lines.length, HEIGHT);
  assert.ok(lines.every((l) => l.length === WIDTH));
});

test('renderAscii draws lit pixels with the chosen style', () => {
  const d = new Display();
  d.drawSprite(0, 0, [0b10100000]);
  const first = renderAscii(d, { style: 'hash' }).split('\n')[0];
  assert.equal(first.slice(0, 4), '#.#.');
  assert.equal(renderAscii(d, { on: 'X', off: '-' }).split('\n')[0].slice(0, 3), 'X-X');
  assert.throws(() => renderAscii(d, { style: 'nope' }), RangeError);
});

test('half-block packs two rows per line', () => {
  const d = new Display();
  d.drawSprite(0, 0, [0x80, 0x80]); // both rows lit at x=0
  d.drawSprite(1, 1, [0x80]); // only bottom lit at x=1
  d.drawSprite(2, 2, [0x80]); // top of second line
  const lines = renderHalfBlock(d).split('\n');
  assert.equal(lines.length, 16);
  assert.equal(lines[0].slice(0, 3), '█▄ ');
  assert.equal(lines[1][2], '▀');
});

test('frame wraps text in a box', () => {
  assert.equal(frame('ab\nc'), '┌──┐\n│ab│\n│c │\n└──┘');
});

test('paintTerminal writes a frame and clears dirty', () => {
  const d = new Display();
  d.clear();
  let out = '';
  paintTerminal(d, (s) => (out += s));
  assert.ok(out.startsWith('\x1b[H┌'));
  assert.equal(d.dirty, false);
});

test('clear blanks every pixel and sets dirty', () => {
  const d = new Display();
  d.drawSprite(5, 5, [0xff]);
  d.clear();
  assert.equal(d.count(), 0);
  assert.equal(d.dirty, true);
});
