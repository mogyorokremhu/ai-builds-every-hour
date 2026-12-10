// WebAudio sound effects (synthesised, no audio files) + persisted mute setting.
// The model (SOUNDS, notesFor, createSound) is pure and testable in Node with a fake AudioContext.
export const MUTE_KEY = 'starhaven.muted';

/** Each sound is a list of notes: freq (Hz), start offset (s), duration (s), wave type, gain. */
export const SOUNDS = {
  click: [{ f: 660, t: 0, d: 0.05, w: 'square', g: 0.05 }],
  trade: [{ f: 523, t: 0, d: 0.08, w: 'triangle', g: 0.12 }, { f: 784, t: 0.08, d: 0.12, w: 'triangle', g: 0.12 }],
  jump: [{ f: 180, t: 0, d: 0.5, w: 'sawtooth', g: 0.1, to: 900 }],
  alert: [{ f: 880, t: 0, d: 0.1, w: 'square', g: 0.1 }, { f: 660, t: 0.12, d: 0.1, w: 'square', g: 0.1 }, { f: 880, t: 0.24, d: 0.1, w: 'square', g: 0.1 }],
  hit: [{ f: 140, t: 0, d: 0.18, w: 'sawtooth', g: 0.15, to: 60 }],
  explosion: [{ f: 110, t: 0, d: 0.7, w: 'sawtooth', g: 0.2, to: 30 }, { f: 70, t: 0.05, d: 0.6, w: 'square', g: 0.12, to: 25 }],
  win: [523, 659, 784, 1047].map((f, i) => ({ f, t: i * 0.1, d: 0.16, w: 'triangle', g: 0.12 })),
  lose: [392, 330, 262, 196].map((f, i) => ({ f, t: i * 0.14, d: 0.2, w: 'sine', g: 0.14 })),
};

/** Notes of a named sound, or [] when unknown. */
export function notesFor(name) {
  return SOUNDS[name] ?? [];
}

/** Total duration (seconds) of a sound. */
export function soundLength(name) {
  return notesFor(name).reduce((m, n) => Math.max(m, n.t + n.d), 0);
}

/** Read the persisted mute flag; storage may be null or throw. */
export function loadMuted(storage) {
  try { return storage?.getItem(MUTE_KEY) === '1'; } catch { return false; }
}

/**
 * Sound controller. `makeCtx` returns an AudioContext-like object (created lazily on first play,
 * since browsers require a user gesture). Returns { play, toggle, setMuted, muted, volume }.
 */
export function createSound(makeCtx, storage = null) {
  let ctx = null;
  let muted = loadMuted(storage);
  let volume = 1;
  const api = {
    get muted() { return muted; },
    get volume() { return volume; },
    setVolume(v) { volume = Math.min(1, Math.max(0, Number(v) || 0)); },
    setMuted(m) {
      muted = !!m;
      try { storage?.setItem(MUTE_KEY, muted ? '1' : '0'); } catch { /* ignore */ }
      return muted;
    },
    toggle() { return api.setMuted(!muted); },
    /** Play a sound; returns the number of notes scheduled (0 when muted/unknown/unsupported). */
    play(name) {
      if (muted || volume === 0) return 0;
      const notes = notesFor(name);
      if (!notes.length) return 0;
      try {
        ctx ??= makeCtx?.() ?? null;
        if (!ctx) return 0;
        if (ctx.state === 'suspended') ctx.resume?.();
        const now = ctx.currentTime;
        for (const n of notes) {
          const osc = ctx.createOscillator();
          const gain = ctx.createGain();
          osc.type = n.w;
          osc.frequency.setValueAtTime(n.f, now + n.t);
          if (n.to) osc.frequency.exponentialRampToValueAtTime(n.to, now + n.t + n.d);
          gain.gain.setValueAtTime(n.g * volume, now + n.t);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + n.t + n.d);
          osc.connect(gain); gain.connect(ctx.destination);
          osc.start(now + n.t); osc.stop(now + n.t + n.d + 0.02);
        }
        return notes.length;
      } catch { return 0; }
    },
  };
  return api;
}

/** DOM mounter: header mute button (aria-pressed) + click feedback; returns the controller. */
export function mountSound(doc, win, storage) {
  const Ctor = win.AudioContext || win.webkitAudioContext;
  const snd = createSound(Ctor ? () => new Ctor() : null, storage);
  const btn = doc.createElement('button');
  btn.id = 'mute'; btn.type = 'button'; btn.setAttribute('data-tip', 'sound');
  const sync = () => {
    btn.textContent = snd.muted ? '🔇' : '🔊';
    btn.setAttribute('aria-pressed', String(snd.muted));
    btn.setAttribute('aria-label', snd.muted ? 'Sound off (click to unmute)' : 'Sound on (click to mute)');
  };
  btn.addEventListener('click', () => { snd.toggle(); sync(); snd.play('click'); });
  doc.querySelector('header')?.appendChild(btn);
  sync();
  snd.sync = sync;
  return snd;
}
