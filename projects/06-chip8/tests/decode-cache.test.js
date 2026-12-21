import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine, UnknownOpcodeError } from '../src/machine.js';
import { BlockCache, runCached, MAX_BLOCK } from '../src/decode-cache.js';
import { builtinRom, builtinNames } from '../src/rom-loader.js';
import { mulberry32, randomProgram } from '../src/fuzzer.js';

function snapshot(m) {
  return JSON.stringify({
    V: [...m.cpu.V], I: m.cpu.I, pc: m.cpu.pc, sp: m.cpu.sp, cycles: m.cycles,
    dt: m.timers.delay, px: [...m.display.pixels].join(''), mem: [...m.memory.bytes.slice(0x200)].join(','),
  });
}

function pair(rom, quirks = 'default') {
  const a = new Machine({ quirks });
  const b = new Machine({ quirks });
  a.loadRom(rom);
  b.loadRom(rom);
  return [a, b];
}

test('cached run matches plain run on every built-in ROM', () => {
  for (const name of builtinNames()) {
    const { bytes } = builtinRom(name);
    const [a, b] = pair(bytes);
    a.run(3000);
    new BlockCache(b).run(3000);
    assert.equal(snapshot(b), snapshot(a), name);
  }
});

test('cached run matches plain run on random programs, stopping the same way on faults', () => {
  const rand = mulberry32(77);
  for (let i = 0; i < 60; i++) {
    const rom = randomProgram(rand, 48, { valid: i % 3 !== 0 });
    const [a, b] = pair(rom);
    let ea = null, eb = null;
    try { a.run(400); } catch (e) { ea = e; }
    try { new BlockCache(b).run(400); } catch (e) { eb = e; }
    assert.equal(eb?.constructor, ea?.constructor, `program ${i}`);
    if (ea instanceof UnknownOpcodeError) assert.equal(eb.pc, ea.pc);
    if (!ea || ea instanceof UnknownOpcodeError) assert.equal(snapshot(b), snapshot(a), `program ${i}`);
  }
});

test('blocks end at control flow and are capped in length', () => {
  const m = new Machine();
  m.loadRom([0x60, 0x01, 0x70, 0x01, 0x12, 0x00]); // LD, ADD, JP
  const c = new BlockCache(m);
  const blk = c.build(0x200);
  assert.deepEqual(blk.decoded.map((d) => d.name), ['LD_BYTE', 'ADD_BYTE', 'JP']);
  m.memory.bytes.fill(0x70, 0x300, 0x300 + 2 * (MAX_BLOCK + 8)); // 0x7070 = ADD_BYTE run
  assert.equal(c.build(0x300).decoded.length, MAX_BLOCK);
});

test('hot loop hits the cache', () => {
  const m = new Machine();
  m.loadRom([0x70, 0x01, 0x71, 0x02, 0x12, 0x00]);
  const { ran, cache } = runCached(m, 3000);
  assert.equal(ran, 3000);
  assert.equal(cache.stats.misses, 1);
  assert.ok(cache.hitRate > 0.99);
  assert.equal(m.cycles, 3000);
});

test('self-modifying code is picked up (write inside the running block)', () => {
  // 0x200: LD I,0x20A ; LD V0,0x61 ; LD [I],V0.. patches 0x20A first byte; then falls into patched word
  const prog = [
    0xa2, 0x0a,       // 200 LD I, 0x20A
    0x60, 0x65,       // 202 LD V0, 0x65
    0xf0, 0x55,       // 204 LD [I], V0  -> writes 0x65 at 0x20A (V0 stored)
    0x00, 0xe0,       // 206 CLS
    0x00, 0xe0,       // 208 CLS
    0x60, 0x01,       // 20A LD V0,1  -> becomes 0x6501 = LD V5,1
    0x12, 0x0c,       // 20C JP 20C
  ];
  const [a, b] = pair(prog);
  const c = new BlockCache(b);
  // pre-warm the cache with the unpatched code at 0x20A
  c.lookup(0x20a);
  a.run(9);
  c.run(9);
  assert.equal(snapshot(b), snapshot(a));
  assert.equal(b.cpu.V[5], 1);
  assert.equal(b.cpu.V[0], 0x65); // the unpatched LD V0,1 never ran
});

test('writes that bypass Memory.write (reload ROM) invalidate stale blocks', () => {
  const m = new Machine();
  m.loadRom([0x60, 0x07, 0x12, 0x02]);
  const c = new BlockCache(m);
  c.run(2);
  assert.equal(m.cpu.V[0], 7);
  m.reset();
  m.loadRom([0x60, 0x09, 0x12, 0x02]);
  c.run(2);
  assert.equal(m.cpu.V[0], 9);
  assert.equal(c.stats.invalidations, 1);
});

test('until predicate and count limits behave like Machine.run', () => {
  const [a, b] = pair([0x70, 0x01, 0x71, 0x01, 0x72, 0x01, 0x12, 0x00]);
  const stop = (m) => m.cpu.V[0] >= 5;
  assert.equal(new BlockCache(b).run(1000, stop), a.run(1000, stop));
  assert.equal(snapshot(b), snapshot(a));
  const [c, d] = pair([0x70, 0x01, 0x71, 0x01, 0x72, 0x01, 0x12, 0x00]);
  assert.equal(new BlockCache(d).run(2), 2);
  c.run(2);
  assert.equal(snapshot(d), snapshot(c));
});

test('halted machine and unknown opcode behave like the plain stepper', () => {
  const m = new Machine();
  m.loadRom([0x00, 0xfd]);
  assert.equal(new BlockCache(m).run(10), 1);
  assert.ok(m.halted);
  const u = new Machine();
  u.loadRom([0x60, 0x01, 0x50, 0x01]);
  assert.throws(() => new BlockCache(u).run(10), (e) => e instanceof UnknownOpcodeError && e.pc === 0x202);
});
