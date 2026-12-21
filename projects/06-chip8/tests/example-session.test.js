import test from 'node:test';
import assert from 'node:assert/strict';
import { runExampleSession } from '../src/example-session.js';

test('example session runs every step and verifies', () => {
  const r = runExampleSession();
  assert.ok(r.verified && r.restored);
  assert.equal(r.lines.filter((l) => l.startsWith('== ')).length, 6);
});

test('example session is deterministic and the keys move the dot', () => {
  const a = runExampleSession(); const b = runExampleSession();
  assert.equal(a.hash, b.hash);
  assert.notEqual(a.v0, 30);
});

test('example session ROM assembles to an even number of bytes', () => {
  assert.equal(runExampleSession().rom.length % 2, 0);
});
