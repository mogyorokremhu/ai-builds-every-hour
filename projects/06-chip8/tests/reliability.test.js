import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine, UnknownOpcodeError } from '../src/machine.js';
import { saveState, loadState, stringifyState, parseState } from '../src/savestate.js';
import { stateHash } from '../src/input-replay.js';
import { builtinRom, builtinNames } from '../src/rom-loader.js';
import { mulberry32, randomProgram, checkInvariants } from '../src/fuzzer.js';
import { PRESETS } from '../src/quirks.js';
import { TICK_MS } from '../src/timers.js';

/** Run `frames` frames of 12 cycles each; tolerate unknown opcodes (stop quietly). */
function runFrames(m, frames, cpf = 12) {
  try {
    for (let f = 0; f < frames; f++) {
      for (let i = 0; i < cpf; i++) m.step();
      m.advanceTime(TICK_MS);
    }
  } catch (e) {
    if (!(e instanceof UnknownOpcodeError)) throw e;
  }
}

test('long soak: every built-in ROM survives 600 frames with invariants intact', () => {
  for (const name of builtinNames()) {
    const m = new Machine();
    m.loadRom(builtinRom(name));
    runFrames(m, 600);
    assert.deepEqual(checkInvariants(m), [], name);
  }
});

test('save/load mid-run is transparent: split run equals straight run', () => {
  for (const name of builtinNames()) {
    const straight = new Machine();
    straight.loadRom(builtinRom(name));
    runFrames(straight, 120);

    const a = new Machine();
    a.loadRom(builtinRom(name));
    runFrames(a, 47);
    const snap = parseState(stringifyState(a));
    const b = new Machine();
    loadState(b, snap);
    runFrames(b, 73);
    assert.equal(stateHash(b), stateHash(straight), name);
  }
});

test('reset returns the machine to a clean, reusable state', () => {
  const m = new Machine();
  m.loadRom(builtinRom(builtinNames()[0]));
  runFrames(m, 50);
  m.reset();
  const fresh = new Machine();
  assert.deepEqual(Array.from(m.cpu.V), Array.from(fresh.cpu.V));
  assert.equal(m.cpu.pc, fresh.cpu.pc);
  assert.equal(m.cpu.sp, 0);
  assert.equal(m.cycles, 0);
  assert.equal(m.display.pixels.some((p) => p), false);
  m.loadRom(builtinRom(builtinNames()[0]));
  runFrames(m, 10);
  assert.deepEqual(checkInvariants(m), []);
});

test('stack misuse never corrupts the machine', () => {
  // 0x2200 calls itself forever: stack overflow must be a clean error, not corruption.
  const m = new Machine();
  m.loadRom(Uint8Array.from([0x22, 0x00]));
  let err = null;
  try { m.run(100); } catch (e) { err = e; }
  assert.ok(err, 'unbounded recursion must raise');
  assert.ok(!(err instanceof TypeError) && !(err instanceof RangeError), String(err));
  assert.deepEqual(checkInvariants(m), []);
  // RET with an empty stack likewise.
  const n = new Machine();
  n.loadRom(Uint8Array.from([0x00, 0xee]));
  assert.throws(() => n.step(), (e) => !(e instanceof TypeError));
});

test('memory edge accesses stay inside 4 KiB', () => {
  const m = new Machine();
  // LD I,0xFFF ; LD V5,0x7A ; LD [I],V5 (FX55 with x=5 runs past the end) ; LD V0,[I]
  m.loadRom(Uint8Array.from([0xaf, 0xff, 0x65, 0x7a, 0xf5, 0x55, 0xf5, 0x65]));
  try { m.run(4); } catch (e) { assert.ok(!(e instanceof TypeError), String(e)); }
  assert.equal(m.memory.bytes.length, 4096);
  assert.deepEqual(checkInvariants(m), []);
});

test('random programs: same seed gives identical state under every preset', () => {
  for (const preset of Object.keys(PRESETS)) {
    for (let seed = 1; seed <= 15; seed++) {
      const rom = randomProgram(mulberry32(seed), 48);
      const hashes = [0, 1].map(() => {
        const m = new Machine({ quirks: preset });
        m.loadRom(rom);
        runFrames(m, 40);
        return stateHash(m);
      });
      assert.equal(hashes[0], hashes[1], `${preset} seed ${seed}`);
    }
  }
});

test('bad inputs are rejected up front, not mid-run', () => {
  const m = new Machine();
  assert.throws(() => m.loadRom(new Uint8Array(5000)));
  assert.throws(() => loadState(m, { version: 999 }));
  assert.throws(() => loadState(m, { version: 1, memory: 'zz' }));
  assert.throws(() => new Machine({ quirks: 'no-such-preset' }));
  assert.deepEqual(checkInvariants(m), []);
});

test('halted machine ignores further steps and survives resume of saved state', () => {
  const m = new Machine();
  m.loadRom(Uint8Array.from([0x00, 0xfd])); // EXIT
  m.step();
  assert.equal(m.halted, true);
  const before = stateHash(m);
  m.run(50);
  assert.equal(stateHash(m), before);
  const n = new Machine();
  loadState(n, saveState(m));
  assert.equal(n.halted, true);
});
