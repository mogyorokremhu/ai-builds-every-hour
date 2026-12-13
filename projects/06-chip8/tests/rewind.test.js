import test from 'node:test';
import assert from 'node:assert/strict';
import { Machine } from '../src/machine.js';
import { saveState } from '../src/savestate.js';
import { RewindBuffer } from '../src/rewind.js';

const rom = [0x60, 0x00, 0xa0, 0x50, 0x70, 0x01, 0x61, 0x05, 0xd0, 0x15, 0x12, 0x04];
const fresh = () => { const m = new Machine(); m.loadRom(rom); return m; };

test('rejects bad options', () => {
  assert.throws(() => new RewindBuffer({ capacity: 0 }), RangeError);
  assert.throws(() => new RewindBuffer({ interval: 1.5 }), RangeError);
});

test('run snapshots at the interval', () => {
  const m = fresh();
  const r = new RewindBuffer({ interval: 10, capacity: 50 });
  assert.equal(r.run(m, 100), 100);
  assert.equal(m.cycles, 100);
  assert.deepEqual(r.history().slice(0, 4), [0, 10, 20, 30]);
});

test('rewind restores an earlier exact state', () => {
  const m = fresh();
  const r = new RewindBuffer({ interval: 10 });
  r.run(m, 30);
  const at20 = (() => { const c = fresh(); c.run(20); return saveState(c); })();
  assert.ok(r.rewind(m));
  assert.equal(m.cycles, 20);
  assert.deepEqual(saveState(m), at20);
});

test('ring drops oldest when full', () => {
  const m = fresh();
  const r = new RewindBuffer({ interval: 5, capacity: 4 });
  r.run(m, 50);
  assert.equal(r.size, 4);
  const h = r.history();
  assert.equal(h.length, 4);
  assert.equal(h[3], 50);
  assert.ok(h[0] > 0);
});

test('rewindSteps stops when history is empty', () => {
  const m = fresh();
  const r = new RewindBuffer({ interval: 10 });
  r.run(m, 40);
  const taken = r.rewindSteps(m, 99);
  assert.ok(taken >= 1 && taken <= 5);
  assert.equal(r.rewind(m), false);
  assert.equal(m.cycles, 0);
});

test('resuming after a rewind replays deterministically', () => {
  const m = fresh();
  const r = new RewindBuffer({ interval: 10 });
  r.run(m, 60);
  const end = saveState(m);
  r.rewindSteps(m, 3);
  m.run(60 - m.cycles);
  assert.deepEqual(saveState(m), end);
});
