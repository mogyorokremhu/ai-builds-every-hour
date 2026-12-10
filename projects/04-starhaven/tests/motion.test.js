import test from 'node:test';
import assert from 'node:assert/strict';
import { EFFECTS, systemPrefersReduced, loadMotionSetting, motionAllowed, createMotion, MOTION_KEY } from '../src/ui/motion.js';

const win = (reduce) => ({ matchMedia: () => ({ matches: reduce }) });
const el = () => { const s = new Set(); return { classList: { add: (c) => s.add(c), remove: (c) => s.delete(c) }, s }; };
const store = (init = {}) => { const m = { ...init }; return { getItem: (k) => m[k] ?? null, setItem: (k, v) => { m[k] = v; }, removeItem: (k) => { delete m[k]; }, m }; };

test('system preference detection is safe', () => {
  assert.equal(systemPrefersReduced(win(true)), true);
  assert.equal(systemPrefersReduced(win(false)), false);
  assert.equal(systemPrefersReduced({}), false);
  assert.equal(systemPrefersReduced({ matchMedia() { throw new Error('x'); } }), false);
});

test('motionAllowed honours override then system', () => {
  assert.equal(motionAllowed(null, true), false);
  assert.equal(motionAllowed(null, false), true);
  assert.equal(motionAllowed('on', true), true);
  assert.equal(motionAllowed('off', false), false);
});

test('loadMotionSetting ignores junk and throwing storage', () => {
  assert.equal(loadMotionSetting(store({ [MOTION_KEY]: 'off' })), 'off');
  assert.equal(loadMotionSetting(store({ [MOTION_KEY]: 'zzz' })), null);
  assert.equal(loadMotionSetting({ getItem() { throw new Error('no'); } }), null);
});

test('play adds then removes the class after its duration', () => {
  const jobs = [];
  const m = createMotion(win(false), null, (fn, ms) => jobs.push([fn, ms]));
  const e = el();
  assert.equal(m.play(e, 'jump'), true);
  assert.ok(e.s.has(EFFECTS.jump.cls));
  assert.equal(jobs[0][1], EFFECTS.jump.ms);
  jobs[0][0]();
  assert.equal(e.s.size, 0);
});

test('reduced motion and unknown effects do nothing', () => {
  const m = createMotion(win(true), null, () => {});
  const e = el();
  assert.equal(m.play(e, 'explosion'), false);
  assert.equal(e.s.size, 0);
  assert.equal(createMotion(win(false)).play(e, 'nope'), false);
  assert.equal(createMotion(win(false)).play(null, 'jump'), false);
});

test('cycle goes auto -> off -> on -> auto and persists', () => {
  const st = store();
  const m = createMotion(win(false), st, () => {});
  assert.equal(m.cycle(), 'off'); assert.equal(st.m[MOTION_KEY], 'off'); assert.equal(m.enabled, false);
  assert.equal(m.cycle(), 'on'); assert.equal(m.enabled, true);
  assert.equal(m.cycle(), null); assert.equal(st.m[MOTION_KEY], undefined);
});

test('every effect has a class and a sane duration', () => {
  for (const [k, v] of Object.entries(EFFECTS)) assert.ok(v.cls.startsWith('fx-') && v.ms > 0 && v.ms <= 1500, k);
});
