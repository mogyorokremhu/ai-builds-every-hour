import test from 'node:test';
import assert from 'node:assert/strict';
import { detectQuirks, staticUse, formatDetection, fingerprint } from '../src/quirk-detect.js';
import { SELF_CHECK } from '../src/suite.js';
import { Machine } from '../src/machine.js';

const prog = (words) => Uint8Array.from([...words, 0x1000 | (0x200 + 2 * words.length)].flatMap((w) => [w >> 8, w & 0xff]));

test('a plain ALU ROM is quirk independent', () => {
  const d = detectQuirks(prog([0x60ff, 0x6101, 0x8014]));
  assert.deepEqual(d.sensitive, []);
  assert.equal(d.recommended, 'default');
  assert.equal(d.confidence, 'high');
  assert.equal(d.distinct, 1);
});

test('shift ROM is sensitive to shiftUsesVy only', () => {
  const d = detectQuirks(prog([0x6081, 0x6106, 0x8016]));
  assert.deepEqual(d.sensitive, ['shiftUsesVy']);
  assert.equal(d.distinct, 2);
  assert.equal(d.static.shiftUsesVy, 1);
});

test('Fx55 ROM is sensitive to loadStoreIncrementsI', () => {
  const d = detectQuirks(prog([0x6001, 0x6102, 0xa300, 0xf155]));
  assert.deepEqual(d.sensitive, ['loadStoreIncrementsI']);
});

test('Bnnn ROM is sensitive to jumpWithVx', () => {
  const d = detectQuirks(prog([0x6002, 0x6206, 0xb208, 0x6401, 0x1214, 0x6402]));
  assert.ok(d.sensitive.includes('jumpWithVx'));
});

test('sprite ROM near the edge is sensitive to wrapSprites', () => {
  const d = detectQuirks(prog([0x60ff, 0xa3f0, 0xf055, 0x613e, 0x6200, 0xd121]));
  assert.ok(d.sensitive.includes('wrapSprites'));
});

test('the self-check ROM depends on several flags', () => {
  const d = detectQuirks(SELF_CHECK.rom);
  for (const f of ['shiftUsesVy', 'loadStoreIncrementsI', 'jumpWithVx', 'wrapSprites']) assert.ok(d.sensitive.includes(f), f);
  assert.equal(d.trials, 32);
});

test('static scan counts opcode words', () => {
  const s = staticUse(Uint8Array.from([0xd1, 0x25, 0xb2, 0x00, 0xf3, 0x55, 0xf3, 0x65, 0x80, 0x1e]));
  assert.equal(s.wrapSprites, 1);
  assert.equal(s.displayWait, 1);
  assert.equal(s.jumpWithVx, 1);
  assert.equal(s.loadStoreIncrementsI, 2);
  assert.equal(s.shiftUsesVy, 1);
});

test('fingerprint is stable and state sensitive; formatting names the verdict', () => {
  const a = new Machine(); const b = new Machine();
  assert.equal(fingerprint(a), fingerprint(b));
  b.cpu.V[3] = 9;
  assert.notEqual(fingerprint(a), fingerprint(b));
  assert.match(formatDetection(detectQuirks(prog([0x6081, 0x6106, 0x8016])), 'shift'), /shift: depends on shiftUsesVy/);
  assert.match(formatDetection(detectQuirks(prog([0x6001]))), /quirk-independent/);
});
