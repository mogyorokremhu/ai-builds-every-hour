import test from 'node:test';
import assert from 'node:assert/strict';
import { SOUNDS, notesFor, soundLength, loadMuted, createSound, mountSound, MUTE_KEY } from '../src/ui/sound.js';
import { SHORTCUTS, resolveShortcut } from '../src/ui/shortcuts.js';
import { tooltipFor } from '../src/ui/help.js';

function fakeCtx() {
  const log = { osc: 0, started: 0, resumed: 0 };
  const param = () => ({ setValueAtTime() {}, exponentialRampToValueAtTime() {} });
  const ctx = {
    state: 'suspended', currentTime: 0, destination: {}, log,
    resume() { log.resumed++; },
    createOscillator() { log.osc++; return { frequency: param(), connect() {}, start() { log.started++; }, stop() {} }; },
    createGain() { return { gain: param(), connect() {} }; },
  };
  return ctx;
}
const store = (init = {}) => { const m = { ...init }; return { getItem: (k) => m[k] ?? null, setItem: (k, v) => { m[k] = v; }, m }; };

test('every sound has valid notes', () => {
  for (const [name, notes] of Object.entries(SOUNDS)) {
    assert.ok(notes.length > 0, name);
    for (const n of notes) {
      assert.ok(n.f > 20 && n.f < 5000 && n.d > 0 && n.t >= 0 && n.g > 0 && n.g <= 0.3, name);
      assert.ok(['sine', 'square', 'triangle', 'sawtooth'].includes(n.w), name);
    }
    assert.ok(soundLength(name) < 1, name);
  }
  assert.deepEqual(notesFor('nope'), []);
});
test('play schedules one oscillator per note and resumes a suspended context', () => {
  const ctx = fakeCtx(); const s = createSound(() => ctx);
  assert.equal(s.play('win'), SOUNDS.win.length);
  assert.equal(ctx.log.osc, SOUNDS.win.length);
  assert.equal(ctx.log.started, SOUNDS.win.length);
  assert.equal(ctx.log.resumed, 1);
  assert.equal(s.play('missing'), 0);
});
test('mute persists and silences playback', () => {
  const st = store(); const ctx = fakeCtx(); const s = createSound(() => ctx, st);
  assert.equal(s.muted, false);
  assert.equal(s.toggle(), true);
  assert.equal(st.m[MUTE_KEY], '1');
  assert.equal(s.play('click'), 0);
  assert.equal(ctx.log.osc, 0);
  assert.equal(createSound(() => ctx, st).muted, true);
  assert.equal(s.toggle(), false);
  assert.equal(s.play('click'), 1);
});
test('volume is clamped and zero volume is silent', () => {
  const s = createSound(fakeCtx);
  s.setVolume(5); assert.equal(s.volume, 1);
  s.setVolume(-1); assert.equal(s.volume, 0);
  assert.equal(s.play('click'), 0);
});
test('missing or broken audio support never throws', () => {
  assert.equal(createSound(null).play('click'), 0);
  assert.equal(createSound(() => { throw new Error('no audio'); }).play('click'), 0);
  assert.equal(loadMuted(null), false);
  assert.equal(loadMuted({ getItem() { throw new Error('denied'); } }), false);
  const s = createSound(fakeCtx, { getItem: () => null, setItem() { throw new Error('full'); } });
  assert.equal(s.toggle(), true);
});
test('U shortcut and tooltip exist', () => {
  assert.ok(SHORTCUTS.some((x) => x.action === 'sound:toggle'));
  assert.equal(resolveShortcut({ key: 'u', target: { tagName: 'BODY' } }), 'sound:toggle');
  assert.ok(tooltipFor('sound'));
});
test('mountSound adds an accessible mute button', () => {
  const handlers = {}; const attrs = {};
  const btn = { addEventListener: (e, f) => { handlers[e] = f; }, setAttribute: (k, v) => { attrs[k] = v; } };
  const header = { appendChild: (b) => { header.child = b; } };
  const doc = { createElement: () => btn, querySelector: () => header };
  const snd = mountSound(doc, {}, store());
  assert.equal(header.child, btn);
  assert.equal(btn.textContent, '🔊');
  handlers.click();
  assert.equal(btn.textContent, '🔇');
  assert.equal(attrs['aria-pressed'], 'true');
  assert.equal(snd.muted, true);
});
