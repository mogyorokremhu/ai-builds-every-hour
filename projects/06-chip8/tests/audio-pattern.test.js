import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { decode } from '../src/decoder.js';
import { disasmOp } from '../src/disasm.js';
import { assemble } from '../src/asm/index.js';
import { pitchToRate, AudioPattern } from '../src/audio-pattern.js';
import { saveState, loadState } from '../src/savestate.js';

test('decoder and disassembler know F002 and Fx3A', () => {
  assert.equal(decode(0xf002).name, 'AUDIO_PATTERN');
  assert.equal(decode(0xf53a).name, 'PITCH');
  assert.equal(disasmOp(0xf002), 'AUDIO');
  assert.equal(disasmOp(0xf53a), 'PITCH V5');
});

test('assembler encodes AUDIO and PITCH', () => {
  const { bytes } = assemble('AUDIO\nPITCH V3');
  assert.deepEqual([...bytes], [0xf0, 0x02, 0xf3, 0x3a]);
});

test('pitch maps to rate: 64 is 4000 Hz, +48 doubles', () => {
  assert.equal(pitchToRate(64), 4000);
  assert.ok(Math.abs(pitchToRate(112) - 8000) < 1e-6);
  assert.ok(Math.abs(pitchToRate(16) - 2000) < 1e-6);
});

test('F002 copies 16 bytes from I and Fx3A sets pitch', () => {
  const { bytes } = assemble('LD I, 0x300\nAUDIO\nLD V1, 112\nPITCH V1');
  const m = new Machine();
  m.loadRom(bytes);
  for (let i = 0; i < 16; i++) m.memory.write(0x300 + i, 0xa0 + i);
  for (let i = 0; i < 4; i++) m.step();
  assert.equal(m.audio.loaded, true);
  assert.equal(m.audio.bytes[0], 0xa0);
  assert.equal(m.audio.bytes[15], 0xaf);
  assert.equal(m.audio.pitch, 112);
});

test('bit order and rendering', () => {
  const a = new AudioPattern();
  assert.ok(a.render(8).every((v) => v === 0));
  a.bytes[0] = 0b10110000;
  a.loaded = true;
  assert.deepEqual([a.bit(0), a.bit(1), a.bit(2), a.bit(3), a.bit(128)], [1, 0, 1, 1, 1]);
  const s = a.render(4, 4000); // 1 bit per sample at default pitch
  assert.deepEqual([...s], [1, -1, 1, 1]);
});

test('save state round-trips the pattern and reset clears it', () => {
  const m = new Machine();
  m.audio.bytes.fill(0x55);
  m.audio.loaded = true;
  m.audio.pitch = 90;
  const s = saveState(m);
  const m2 = new Machine();
  loadState(m2, JSON.parse(JSON.stringify(s)));
  assert.equal(m2.audio.bytes[7], 0x55);
  assert.equal(m2.audio.pitch, 90);
  m2.reset();
  assert.equal(m2.audio.loaded, false);
  assert.equal(m2.audio.pitch, 64);
});
