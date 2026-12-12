import test from 'node:test';
import assert from 'node:assert/strict';
import { assembleToBytes, assembleToHex, assemble, diagnose } from '../src/asm/index.js';
import { runRom } from '../src/rom-runner.js';

test('assembled counter loop runs on the machine', () => {
  const src = `
    ld v0, 0
    ld v1, 5
  loop:
    add v0, 3
    add v1, 0xFF
    se v1, 0
    jp loop
  done:
    jp done
  `;
  const r = runRom(assembleToBytes(src));
  assert.equal(r.reason, 'halt');
  assert.equal(r.machine.cpu.getV(0), 15);
  assert.equal(r.machine.cpu.getV(1), 0);
});

test('equ constants and db data load via Fx65', () => {
  const src = `
    count equ 3
    ld i, data
    ld v2, [i]
    ld v3, count
  halt:
    jp halt
  data:
    db 7, 8, 9
  `;
  const r = runRom(assembleToBytes(src));
  assert.equal(r.machine.cpu.getV(3), 3);
  assert.equal(r.machine.cpu.getV(0), 7);
  assert.equal(r.machine.cpu.getV(2), 9);
});

test('subroutine call and return', () => {
  const src = `
    ld v0, 1
    call double
    call double
  end:
    jp end
  double:
    add v0, v0
    ret
  `;
  assert.equal(runRom(assembleToBytes(src)).machine.cpu.getV(0), 4);
});

test('forward labels resolve with non-default origin in listing', () => {
  const res = assemble('start:\n jp end\n end:\n jp end', { origin: 0x300 });
  assert.equal(res.bytes[0] >> 4, 1);
  assert.equal(((res.bytes[0] & 0xf) << 8) | res.bytes[1], 0x302);
});

test('hex output is stable and lowercase', () => {
  assert.equal(assembleToHex('cls\nret'), '00e000ee');
});

test('bad programs report several errors at once', () => {
  const d = diagnose('ld v0, 300\nfoo v1\njp nowhere');
  assert.equal(d.ok, false);
  assert.ok(d.errors.length >= 3);
});
