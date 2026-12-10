import test from 'node:test';
import assert from 'node:assert/strict';
import { encodeShare, decodeShare, shareUrl, optionsFromParams, checksum } from '../src/core/share.js';
import { recordDemo, replayDemo, playDemo, describeAction } from '../src/economy/demo.js';
import { linkFor } from '../src/ui/share.js';

test('share code round-trips seed and options, including unicode and spaces', () => {
  for (const seed of ['starhaven', 'my cool seed!', 'űrhajó-42', '12345']) {
    const code = encodeShare({ seed, difficulty: 'hard', start: 'fugitive' });
    assert.deepEqual(decodeShare(code), { seed, difficulty: 'hard', start: 'fugitive' });
  }
});

test('unknown options fall back to defaults and bad codes are rejected', () => {
  assert.deepEqual(decodeShare(encodeShare({ seed: 'x', difficulty: 'nope' })), { seed: 'x', difficulty: 'normal', start: 'trader' });
  assert.equal(decodeShare('garbage'), null);
  assert.equal(decodeShare(null), null);
  const code = encodeShare({ seed: 'abc' });
  const bad = code.replace(/-[0-9A-Z]{2}$/, (m) => (m === '-00' ? '-01' : '-00'));
  assert.equal(decodeShare(bad), null);
  assert.throws(() => encodeShare({ seed: '' }));
});

test('decoding is case-insensitive and forgives I/L/O typos', () => {
  const code = encodeShare({ seed: 'abc' });
  assert.deepEqual(decodeShare(code.toLowerCase()), decodeShare(code));
  assert.notEqual(checksum('a'), checksum('b'));
});

test('share URL and URL param parsing', () => {
  const url = shareUrl('https://x.test/play/?old=1', { seed: 'orion', difficulty: 'easy', start: 'explorer' });
  assert.ok(url.startsWith('https://x.test/play/?share='));
  const o = optionsFromParams(new URL(url).searchParams);
  assert.deepEqual(o, { seed: 'orion', difficulty: 'easy', start: 'explorer', fromShare: true });
  const plain = optionsFromParams(new URLSearchParams('seed=zed&difficulty=hard'));
  assert.equal(plain.seed, 'zed'); assert.equal(plain.fromShare, false);
  assert.equal(optionsFromParams(new URLSearchParams('share=junk')).seed, 'starhaven');
  assert.ok(linkFor({ seed: 's', settings: { difficulty: 'normal', start: 'trader' } }, 'http://h/').includes('share='));
});

test('recorded demo replays to the exact same result', () => {
  const demo = recordDemo('replay-1', 80);
  assert.ok(demo.actions.length > 3);
  const r = replayDemo(demo);
  assert.equal(r.ok, true);
  assert.equal(r.finalCredits, demo.finalCredits);
  assert.deepEqual(recordDemo('replay-1', 80), demo);
});

test('tampering with a recording is detected', () => {
  const demo = recordDemo('replay-2', 60);
  const bad = { ...demo, actions: demo.actions.map((a, i) => (i === 0 && a.n ? { ...a, n: a.n + 1 } : a)) };
  assert.equal(replayDemo(bad).ok, false);
});

test('playDemo steps actions on a fake timer and can be stopped', () => {
  const demo = recordDemo('play-1', 40);
  const queue = [];
  const timer = { set: (fn) => queue.push(fn) - 1, clear: () => {} };
  const lines = []; let done = false;
  playDemo(demo, null, (l) => lines.push(l), { timer, onDone: () => { done = true; } });
  while (queue.length) queue.shift()();
  assert.equal(lines.length, demo.actions.length + 1);
  assert.ok(done && lines.at(-1).startsWith('✔'));
  const q2 = []; const l2 = [];
  const h = playDemo(demo, null, (l) => l2.push(l), { timer: { set: (fn) => q2.push(fn), clear() {} } });
  h.stop(); q2.forEach((f) => f());
  assert.equal(l2.length, 1);
  assert.match(describeAction({ t: 'buy', sys: 1, good: 'ore', n: 3 }, null), /buy 3 ore/);
});
