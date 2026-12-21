import test from 'node:test';
import assert from 'node:assert/strict';
import { Keypad } from '../src/keypad.js';
import { HEX_LAYOUT, hexCells, gamepadCells, hitTest, TouchPad } from '../src/touch.js';

test('hex layout covers all 16 keys once', () => {
  assert.deepEqual(HEX_LAYOUT.flat().slice().sort((a, b) => a - b), [...Array(16).keys()]);
  assert.equal(hexCells(400, 400).length, 16);
  assert.throws(() => hexCells(0, 10), RangeError);
});

test('hit testing', () => {
  const c = hexCells(400, 400);
  assert.equal(hitTest(c, 10, 10), 1);
  assert.equal(hitTest(c, 399, 399), 0xf);
  assert.equal(hitTest(c, 150, 350), 0);
  assert.equal(hitTest(c, 500, 5), -1);
});

test('gamepad cells: d-pad and buttons map to 2/4/6/8/5/A', () => {
  const c = gamepadCells(600, 300);
  assert.deepEqual(c.map((q) => q.key).sort((a, b) => a - b), [2, 4, 5, 6, 8, 10]);
  const up = c.find((q) => q.key === 2);
  assert.equal(hitTest(c, up.x + 1, up.y + 1), 2);
});

test('press, slide to a neighbour, release', () => {
  const kp = new Keypad(), tp = new TouchPad(kp, hexCells(400, 400));
  tp.down(1, 10, 10);
  assert.ok(kp.isDown(1));
  tp.move(1, 110, 10);
  assert.ok(!kp.isDown(1) && kp.isDown(2));
  tp.up(1);
  assert.equal(kp.mask(), 0);
});

test('multi-touch: two fingers, shared key stays down until both leave', () => {
  const kp = new Keypad(), tp = new TouchPad(kp, hexCells(400, 400));
  tp.down(1, 10, 10); tp.down(2, 20, 20); tp.down(3, 310, 310);
  assert.deepEqual(tp.activeKeys, [1, 0xf]);
  tp.up(1);
  assert.ok(kp.isDown(1));
  tp.up(2);
  assert.ok(!kp.isDown(1) && kp.isDown(0xf));
  tp.releaseAll();
  assert.equal(kp.mask(), 0);
});

test('moving a finger off the pad releases; haptics fire on new presses', () => {
  const kp = new Keypad(), tp = new TouchPad(kp, hexCells(400, 400));
  const buzz = []; tp.vibrate = (ms) => buzz.push(ms);
  tp.down(7, 10, 10); tp.move(7, 10, 10); tp.move(7, 999, 999);
  assert.equal(kp.mask(), 0);
  assert.equal(buzz.length, 1);
  tp.move(99, 10, 10); // unknown pointer ignored
  assert.equal(kp.mask(), 0);
});

test('setCells releases held keys', () => {
  const kp = new Keypad(), tp = new TouchPad(kp, hexCells(400, 400));
  tp.down(1, 10, 10);
  tp.setCells(gamepadCells(400, 200));
  assert.equal(kp.mask(), 0);
});
