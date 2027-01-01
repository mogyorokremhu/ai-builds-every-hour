// Game modes 19.7: replay recording and playback.
// Records per-step body snapshots (position, rotation, velocity) plus timestamped user events,
// then plays them back with seek, speed and loop, without re-simulating.
import { rot } from './rot2.js';

/** Snapshot one body's kinematic state. */
export function snapshotBody(b) {
  return { id: b.id, x: b.xf.p.x, y: b.xf.p.y, s: b.xf.q.s, c: b.xf.q.c, vx: b.v.x, vy: b.v.y, w: b.w };
}

/** Create an empty recording. opts: { dt, maxFrames (default 3600), every (record every Nth step) } */
export function createRecording(opts = {}) {
  return {
    dt: opts.dt ?? 1 / 60, maxFrames: opts.maxFrames ?? 3600, every: Math.max(1, opts.every ?? 1),
    frames: [], events: [], steps: 0, dropped: 0,
  };
}

/** Capture the world after a step. Oldest frames are dropped once maxFrames is exceeded. Returns true if captured. */
export function captureFrame(rec, world) {
  rec.steps++;
  if ((rec.steps - 1) % rec.every !== 0) return false;
  rec.frames.push({ t: world.time, bodies: world.bodies.map(snapshotBody) });
  if (rec.frames.length > rec.maxFrames) { rec.frames.shift(); rec.dropped++; }
  return true;
}

/** Log a user event (e.g. 'spawn', 'drag') at the world's current time. */
export function recordEvent(rec, world, type, data = {}) {
  rec.events.push({ t: world.time, type, data });
}

/** Total duration covered by the kept frames, in seconds. */
export function duration(rec) {
  return rec.frames.length < 2 ? 0 : rec.frames[rec.frames.length - 1].t - rec.frames[0].t;
}

/** Interpolated frame at time offset `t` from the first frame. Returns a Map id -> pose. */
export function sampleAt(rec, t) {
  const f = rec.frames;
  if (!f.length) return new Map();
  const abs = f[0].t + Math.min(Math.max(t, 0), duration(rec));
  let hi = f.findIndex((fr) => fr.t >= abs);
  if (hi < 0) hi = f.length - 1;
  const lo = Math.max(0, hi - 1);
  const a = f[lo], b = f[hi];
  const k = b.t > a.t ? (abs - a.t) / (b.t - a.t) : 0;
  const prev = new Map(a.bodies.map((s) => [s.id, s]));
  const out = new Map();
  for (const s of b.bodies) {
    const p = prev.get(s.id) ?? s;
    const ang = Math.atan2(p.s, p.c);
    let d = Math.atan2(s.s, s.c) - ang;
    d = Math.atan2(Math.sin(d), Math.cos(d)); // shortest way round
    out.set(s.id, { x: p.x + (s.x - p.x) * k, y: p.y + (s.y - p.y) * k, angle: ang + d * k, q: rot(ang + d * k) });
  }
  return out;
}

/** Events with time offset in [t0, t1). */
export function eventsBetween(rec, t0, t1) {
  const base = rec.frames.length ? rec.frames[0].t : 0;
  return rec.events.filter((e) => e.t - base >= t0 && e.t - base < t1);
}

/** Create a player. opts: { speed, loop } */
export function createPlayer(rec, opts = {}) {
  return { rec, time: 0, speed: opts.speed ?? 1, loop: !!opts.loop, playing: true, finished: false };
}

/** Advance the player by real seconds; returns the pose map at the new time. */
export function tickPlayer(p, frameTime) {
  const len = duration(p.rec);
  if (p.playing) {
    p.time += frameTime * p.speed;
    if (p.time >= len) {
      if (p.loop && len > 0) p.time %= len;
      else { p.time = len; p.playing = false; p.finished = true; }
    } else if (p.time < 0) p.time = 0;
  }
  return sampleAt(p.rec, p.time);
}

/** Jump to a fraction 0..1 of the recording. */
export function seek(p, fraction) {
  p.time = Math.min(Math.max(fraction, 0), 1) * duration(p.rec);
  p.finished = false;
  return sampleAt(p.rec, p.time);
}

/** Write a pose map back onto live bodies (for scrubbing in the editor). Returns bodies moved. */
export function applyPose(world, pose) {
  let n = 0;
  for (const [id, s] of pose) {
    const b = world.byId.get(id);
    if (!b) continue;
    b.xf.p.x = s.x; b.xf.p.y = s.y; b.xf.q = s.q;
    n++;
  }
  return n;
}

/** JSON round trip. */
export const serialize = (rec) => JSON.stringify(rec);
export const deserialize = (text) => {
  const r = JSON.parse(text);
  if (!Array.isArray(r.frames) || !Array.isArray(r.events)) throw new TypeError('not a recording');
  return r;
};

/** One-line HUD label like "REC 3.2s" / "PLAY 1.0s/3.2s x2". */
export const playerLabel = (p) =>
  `${p.finished ? 'END' : p.playing ? 'PLAY' : 'PAUSE'} ${p.time.toFixed(1)}s/${duration(p.rec).toFixed(1)}s x${p.speed}`;
