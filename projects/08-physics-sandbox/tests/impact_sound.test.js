import test from 'node:test';
import assert from 'node:assert/strict';
import { createImpactSound, impulseLoudness, impactPitch, describeImpact, playImpacts, setMuted } from '../src/impact_sound.js';

const param = () => ({ value: 0, setValueAtTime() {}, exponentialRampToValueAtTime() {} });
function fakeCtx() {
  const c = { currentTime: 0, made: 0, started: 0, destination: {},
    createOscillator() { c.made++; return { frequency: param(), connect() {}, start() { c.started++; }, stop() {} }; },
    createGain() { return { gain: param(), connect() {} }; } };
  return c;
}
const ev = (a, b, impulse, x = 0) => ({ type: 'begin', a, b, impulse, point: { x, y: 0 } });

test('loudness is zero below threshold and grows monotonically to 1', () => {
  assert.equal(impulseLoudness(0.2), 0);
  assert.ok(impulseLoudness(5) < impulseLoudness(20));
  assert.equal(impulseLoudness(1000), 1);
});

test('lighter bodies and harder hits give higher pitch', () => {
  assert.ok(impactPitch(20, 0.1) > impactPitch(20, 50));
  assert.ok(impactPitch(30, 1) > impactPitch(2, 1));
});

test('only begin events with enough impulse make sound; pan follows x', () => {
  assert.equal(describeImpact({ type: 'persist', impulse: 30 }), null);
  assert.equal(describeImpact(ev(1, 2, 0.1)), null);
  assert.equal(describeImpact(ev(1, 2, 10, -100)).pan, -1);
});

test('cooldown per pair and voice limit drop sounds', () => {
  const ctx = fakeCtx();
  const snd = createImpactSound(ctx, { maxVoices: 2 });
  assert.equal(playImpacts(snd, [ev(1, 2, 10), ev(2, 1, 10)]).length, 1);
  assert.equal(snd.dropped, 1);
  assert.equal(playImpacts(snd, [ev(3, 4, 10), ev(5, 6, 10)]).length, 1); // 2-voice cap hit
  assert.equal(ctx.started, 2);
});

test('muted or missing context plays nothing', () => {
  const snd = createImpactSound(fakeCtx());
  setMuted(snd, true);
  assert.equal(playImpacts(snd, [ev(1, 2, 20)]).length, 0);
  assert.equal(playImpacts(createImpactSound(null), [ev(1, 2, 20)]).length, 0);
});
