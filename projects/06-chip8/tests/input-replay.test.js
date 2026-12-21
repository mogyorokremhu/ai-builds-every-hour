import test from 'node:test';
import assert from 'node:assert/strict';
import { recordRun, replay, serializeReplay, parseReplay, stateHash, InputRecorder, InputPlayer } from '../src/input-replay.js';
import { builtinRom, builtinNames } from '../src/rom-loader.js';
import { Keypad } from '../src/keypad.js';

const script = (f) => (f === 3 ? 1 << 5 : f === 9 ? (1 << 5) | (1 << 2) : f === 15 ? 0 : f === 30 ? 1 << 8 : f === 31 ? 0 : undefined);

test('recorder only stores mask changes', () => {
  const kp = new Keypad();
  const r = new InputRecorder();
  r.frame(0, kp);
  kp.press(4); r.frame(1, kp); r.frame(2, kp);
  kp.release(4); r.frame(3, kp);
  assert.deepEqual(r.finish().events, [[1, 16], [3, 0]]);
  assert.equal(r.finish().frames, 4);
});

test('replay reproduces the recorded final state on every built-in ROM', () => {
  for (const name of builtinNames()) {
    const { bytes } = builtinRom(name);
    const { recording } = recordRun(bytes, script, { frames: 45 });
    const out = replay(bytes, recording);
    assert.equal(out.verified, true, name);
  }
});

test('text round trip preserves the recording', () => {
  const { bytes } = builtinRom(builtinNames()[0]);
  const { recording } = recordRun(bytes, script, { frames: 40, quirks: 'superchip' });
  const back = parseReplay(serializeReplay(recording));
  assert.deepEqual(back, recording);
  assert.equal(replay(bytes, back).verified, true);
});

test('different input gives a different hash when the ROM reads keys', () => {
  // SKP V0 loop that draws only while key 5 is down: V0=5; SKP V0; JP loop; ADD V1,1
  const rom = [0x60, 0x05, 0xe0, 0x9e, 0x12, 0x02, 0x71, 0x01, 0x12, 0x02];
  const a = recordRun(rom, () => 0, { frames: 20 });
  const b = recordRun(rom, (f) => (f === 2 ? 1 << 5 : undefined), { frames: 20 });
  assert.notEqual(stateHash(a.machine), stateHash(b.machine));
  assert.ok(b.machine.cpu.V[1] > 0);
  assert.equal(replay(rom, b.recording).hash, stateHash(b.machine));
});

test('tampered replay fails verification', () => {
  const rom = [0x60, 0x05, 0xe0, 0x9e, 0x12, 0x02, 0x71, 0x01, 0x12, 0x02];
  const { recording } = recordRun(rom, (f) => (f === 2 ? 1 << 5 : undefined), { frames: 20 });
  const bad = { ...recording, events: [[10, 1 << 5]] };
  assert.equal(replay(rom, bad).verified, false);
});

test('parser rejects malformed input', () => {
  assert.throws(() => parseReplay('hello'), /CH8REPLAY/);
  assert.throws(() => parseReplay('CH8REPLAY 9 quirks=default cpf=12 frames=1 hash=-\n'), /version/);
  assert.throws(() => parseReplay('CH8REPLAY 1 quirks=default cpf=12 frames=9 hash=-\n5:1 3:0'), /order/);
  assert.throws(() => parseReplay('CH8REPLAY 1 quirks=default cpf=12 frames=9 hash=-\nxx'), /bad event/);
});

test('player applies all events due at or before a frame', () => {
  const kp = new Keypad();
  const p = new InputPlayer({ events: [[2, 3], [4, 0]] });
  p.frame(1, kp); assert.equal(kp.mask(), 0);
  p.frame(2, kp); assert.equal(kp.mask(), 3);
  p.frame(5, kp); assert.equal(kp.mask(), 0);
});
