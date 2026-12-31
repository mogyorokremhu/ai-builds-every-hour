// Task 14.6: impact sound via WebAudio from contact impulse.
// Maps 'begin' contact events to short synthesized thuds/clicks. The mapping is pure (testable);
// playback takes any AudioContext-like object, so tests pass a fake one.

const DEFAULTS = Object.freeze({
  minImpulse: 0.5, maxImpulse: 40, maxVoices: 8, cooldown: 0.05,
  baseFreq: 110, freqSpan: 380, maxGain: 0.5, duration: [0.06, 0.28],
});

/** Create the sound engine state. `ctx` may be null (muted until attach). */
export function createImpactSound(ctx = null, opts = {}) {
  return { ctx, opts: { ...DEFAULTS, ...opts }, muted: false, volume: 1, voices: [], lastPair: new Map(), played: 0, dropped: 0 };
}

const clamp01 = (v) => (v < 0 ? 0 : v > 1 ? 1 : v);

/** Loudness 0..1 from impulse (square-root curve so soft hits stay audible). */
export function impulseLoudness(impulse, o = DEFAULTS) {
  if (!(impulse > o.minImpulse)) return 0;
  return Math.sqrt(clamp01((impulse - o.minImpulse) / (o.maxImpulse - o.minImpulse)));
}

/** Pitch in Hz: light/small bodies ring higher. `mass` is the lighter body's mass (default 1). */
export function impactPitch(impulse, mass = 1, o = DEFAULTS) {
  const m = Math.max(0.01, mass);
  const lightness = 1 / (1 + Math.log10(1 + m)) ; // 1 for tiny, falls slowly with mass
  const hard = clamp01(impulse / o.maxImpulse);
  return o.baseFreq + o.freqSpan * lightness * (0.35 + 0.65 * hard);
}

/** Describe the sound for one contact event, or null when too quiet. */
export function describeImpact(event, mass = 1, o = DEFAULTS) {
  if (!event || event.type !== 'begin') return null;
  const loud = impulseLoudness(event.impulse, o);
  if (loud === 0) return null;
  const [d0, d1] = o.duration;
  return {
    gain: loud * o.maxGain,
    freq: impactPitch(event.impulse, mass, o),
    duration: d0 + (d1 - d0) * loud,
    pan: event.point ? Math.max(-1, Math.min(1, event.point.x / 20)) : 0,
  };
}

/**
 * Play the events of one step. `massOf(id)` supplies body masses (optional).
 * Returns the sound descriptions that were actually started.
 */
export function playImpacts(snd, events, massOf = () => 1) {
  const { ctx, opts } = snd;
  const started = [];
  if (!ctx || snd.muted) return started;
  const now = ctx.currentTime;
  snd.voices = snd.voices.filter((v) => v.end > now);
  for (const e of events) {
    const mass = Math.min(massOf(e.a), massOf(e.b));
    const d = describeImpact(e, mass, opts);
    if (!d) continue;
    const k = e.a < e.b ? `${e.a}:${e.b}` : `${e.b}:${e.a}`;
    if (now - (snd.lastPair.get(k) ?? -Infinity) < opts.cooldown) { snd.dropped++; continue; }
    if (snd.voices.length >= opts.maxVoices) { snd.dropped++; continue; }
    snd.lastPair.set(k, now);
    startVoice(ctx, d, snd.volume, now);
    snd.voices.push({ end: now + d.duration });
    snd.played++;
    started.push(d);
  }
  return started;
}

function startVoice(ctx, d, volume, now) {
  const osc = ctx.createOscillator();
  const gain = ctx.createGain();
  osc.type = 'triangle';
  osc.frequency.setValueAtTime(d.freq * 1.6, now);
  osc.frequency.exponentialRampToValueAtTime(d.freq, now + d.duration * 0.4);
  gain.gain.setValueAtTime(d.gain * volume, now);
  gain.gain.exponentialRampToValueAtTime(0.0001, now + d.duration);
  osc.connect(gain);
  let tail = gain;
  if (ctx.createStereoPanner) {
    const p = ctx.createStereoPanner(); p.pan.value = d.pan; gain.connect(p); tail = p;
  }
  tail.connect(ctx.destination);
  osc.start(now);
  osc.stop(now + d.duration + 0.02);
}

export const setMuted = (snd, m) => { snd.muted = !!m; };
export const setVolume = (snd, v) => { snd.volume = clamp01(v); };
