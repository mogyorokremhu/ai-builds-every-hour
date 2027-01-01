import test from 'node:test';
import assert from 'node:assert/strict';
import { createWorld, addBody, stepWorld } from '../src/world.js';
import { createBody } from '../src/body.js';
import {
  createRecording, captureFrame, recordEvent, duration, sampleAt, eventsBetween, createPlayer, tickPlayer, seek,
  applyPose, serialize, deserialize, playerLabel,
} from '../src/replay.js';

function recorded(steps = 60, opts = {}) {
  const w = createWorld({ gravity: { x: 0, y: 0 } });
  const b = addBody(w, createBody({ position: { x: 0, y: 0 }, linearVelocity: { x: 10, y: 0 } }));
  const rec = createRecording({ dt: 0.1, ...opts });
  captureFrame(rec, w);
  for (let i = 0; i < steps; i++) { stepWorld(w, 0.1); captureFrame(rec, w); }
  return { w, b, rec };
}

test('captures frames and duration', () => {
  const { rec } = recorded(20);
  assert.equal(rec.frames.length, 21);
  assert.ok(Math.abs(duration(rec) - 2) < 1e-9);
});

test('maxFrames drops the oldest', () => {
  const { rec } = recorded(20, { maxFrames: 5 });
  assert.equal(rec.frames.length, 5);
  assert.equal(rec.dropped, 16);
});

test('sampleAt interpolates between frames', () => {
  const { rec, b } = recorded(10);
  const pose = sampleAt(rec, 0.25);
  assert.ok(Math.abs(pose.get(b.id).x - 2.5) < 1e-6);
  assert.ok(Math.abs(sampleAt(rec, 99).get(b.id).x - 10) < 1e-6);
});

test('events are timestamped and windowed', () => {
  const { w, rec } = recorded(10);
  recordEvent(rec, w, 'spawn', { n: 1 });
  assert.equal(eventsBetween(rec, 0, 5).length, 1);
  assert.equal(eventsBetween(rec, 0, 0.5).length, 0);
});

test('player finishes, loops and seeks', () => {
  const { rec } = recorded(10);
  const p = createPlayer(rec, { speed: 2 });
  tickPlayer(p, 0.25);
  assert.ok(Math.abs(p.time - 0.5) < 1e-9);
  tickPlayer(p, 5);
  assert.equal(p.finished, true);
  const q = createPlayer(rec, { loop: true });
  tickPlayer(q, 1.5);
  assert.ok(Math.abs(q.time - 0.5) < 1e-9);
  seek(q, 0.5);
  assert.ok(Math.abs(q.time - 0.5) < 1e-9);
  assert.match(playerLabel(q), /^PLAY 0\.5s\/1\.0s x1$/);
});

test('applyPose moves live bodies and serialization round trips', () => {
  const { w, b, rec } = recorded(10);
  applyPose(w, sampleAt(rec, 0.3));
  assert.ok(Math.abs(b.xf.p.x - 3) < 1e-6);
  const back = deserialize(serialize(rec));
  assert.equal(back.frames.length, rec.frames.length);
  assert.throws(() => deserialize('{}'), TypeError);
});
