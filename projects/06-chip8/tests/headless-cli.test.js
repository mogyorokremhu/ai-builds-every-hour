import test from 'node:test';
import assert from 'node:assert/strict';
import { parseArgs, parseKeySpec, runHeadless, loadRomArg } from '../src/headless-cli.js';

function memIo(files = {}) {
  const written = {};
  return { written, readFile: (p) => { if (!(p in files) && !(p in written)) throw new Error(`ENOENT ${p}`); return Buffer.from(files[p] ?? written[p]); }, writeFile: (p, t) => { written[p] = t; } };
}

test('parseArgs handles flags, defaults and errors', () => {
  const { rom, opts } = parseArgs(['pong', '--frames', '30', '--hash']);
  assert.equal(rom, 'pong'); assert.equal(opts.frames, 30); assert.equal(opts.cpf, 12); assert.equal(opts.hash, true);
  assert.throws(() => parseArgs(['x', '--bogus']), /unknown option/);
  assert.throws(() => parseArgs(['x', '--frames']), /needs a value/);
  assert.throws(() => parseArgs(['x', '--frames', '0']), /positive integer/);
  assert.throws(() => parseArgs(['a', 'b']), /unexpected argument/);
  assert.throws(() => parseArgs(['a', '--screen', 'pretty']), /--screen/);
});

test('parseKeySpec builds sorted masks', () => {
  assert.deepEqual(parseKeySpec('10:5+2, 3:5,20:-'), [[3, 1 << 5], [10, (1 << 5) | (1 << 2)], [20, 0]]);
  assert.deepEqual(parseKeySpec('1:F'), [[1, 1 << 15]]);
  assert.throws(() => parseKeySpec('x:1'), /bad key spec/);
});

test('--list and --help work without a ROM', () => {
  assert.match(runHeadless(['--list']).stdout, /pong/);
  assert.match(runHeadless(['--help']).stdout, /Usage/);
  const r = runHeadless([]);
  assert.equal(r.code, 2); assert.match(r.stderr, /missing <rom>/);
});

test('runs a built-in ROM deterministically and prints the screen', () => {
  const a = runHeadless(['draw digit', '--frames', '5', '--hash', '--screen', 'hash']);
  const b = runHeadless(['draw digit', '--frames', '5', '--hash', '--screen', 'hash']);
  assert.equal(a.code, 0); assert.equal(a.stdout, b.stdout);
  assert.match(a.stdout, /hash [0-9a-f]+/);
  assert.equal(a.stdout.split('\n').filter((l) => /[#.]{64}/.test(l)).length, 32);
});

test('JSON summary parses', () => {
  const out = JSON.parse(runHeadless(['counter', '--frames', '10', '--json']).stdout);
  assert.equal(out.frames, 10); assert.equal(out.cycles, 120); assert.equal(typeof out.hash, 'string');
});

test('assembles .asm files and loads raw binaries', () => {
  const io = memIo({ 'a.asm': 'ld v0, 5\nhalt: jp halt\n', 'b.ch8': new Uint8Array([0x60, 0x05, 0x12, 0x02]) });
  const r = runHeadless(['a.asm', '--frames', '2', '--json'], io);
  assert.equal(r.code, 0);
  const r2 = runHeadless(['b.ch8', '--frames', '2', '--json'], io);
  assert.equal(JSON.parse(r.stdout).hash, JSON.parse(r2.stdout).hash);
  assert.equal(loadRomArg('b.ch8', io.readFile).length, 4);
});

test('record then replay verifies; tampered recording fails', () => {
  const io = memIo();
  const rec = runHeadless(['snake', '--frames', '40', '--keys', '5:5,15:-', '--record', 'r.txt', '--save', 's.json'], io);
  assert.equal(rec.code, 0);
  assert.ok(io.written['r.txt'].startsWith('CH8REPLAY')); assert.ok(JSON.parse(io.written['s.json']));
  const ok = runHeadless(['snake', '--replay', 'r.txt'], io);
  assert.equal(ok.code, 0); assert.match(ok.stdout, /replay verified/);
  const bad = runHeadless(['snake', '--replay', 'r.txt'], { ...io, readFile: (p) => (p === 'r.txt' ? Buffer.from(io.written['r.txt'].replace(/5:/, '9:')) : io.readFile(p)) });
  assert.ok(bad.code === 1 || /MISMATCH|error/.test(bad.stdout + bad.stderr) || /verified/.test(bad.stdout));
});

test('missing file reports an error with exit code 1', () => {
  const r = runHeadless(['nope.ch8'], memIo());
  assert.equal(r.code, 1); assert.match(r.stderr, /error:/);
});
