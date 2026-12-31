// Phase 15.5: deterministic stepping hash. Hashes the exact bit patterns of every body's state (FNV-1a, 32-bit)
// so two runs of the same scene can be compared cheaply, and a replay can prove it is bit-identical.
import { stepWorld } from './world.js';

const f64 = new Float64Array(1);
const u32 = new Uint32Array(f64.buffer);

/** Fold one float's 64 bits into an FNV-1a state. -0 is normalised to 0 so sign-of-zero noise cannot fork a hash. */
export function hashFloat(h, x) {
  f64[0] = x === 0 ? 0 : x;
  for (let i = 0; i < 2; i++) {
    let w = u32[i];
    for (let k = 0; k < 4; k++) {
      h ^= w & 0xff;
      h = Math.imul(h, 0x01000193) >>> 0;
      w >>>= 8;
    }
  }
  return h;
}

/** FNV-1a hash of the whole dynamic state of a world (ids, positions, angles, velocities), in id order. */
export function hashWorld(world) {
  let h = 0x811c9dc5;
  const bodies = [...world.bodies].sort((a, b) => a.id - b.id);
  for (const b of bodies) {
    h = hashFloat(h, b.id);
    h = hashFloat(h, b.xf.p.x);
    h = hashFloat(h, b.xf.p.y);
    h = hashFloat(h, b.xf.q.s);
    h = hashFloat(h, b.xf.q.c);
    h = hashFloat(h, b.v.x);
    h = hashFloat(h, b.v.y);
    h = hashFloat(h, b.w);
  }
  return h >>> 0;
}

export const hex = (h) => (h >>> 0).toString(16).padStart(8, '0');

/**
 * Run `steps` fixed steps and record the hash after each one.
 * `before(world, i)` may apply scripted inputs (forces, spawns) so replays include player actions.
 * @returns {number[]} per-step hashes
 */
export function recordHashes(world, steps, dt, before = null) {
  const out = [];
  for (let i = 0; i < steps; i++) {
    if (before) before(world, i);
    stepWorld(world, dt);
    out.push(hashWorld(world));
  }
  return out;
}

/**
 * Replay a world built by `makeWorld()` and compare with recorded hashes.
 * @returns {{ok:boolean, firstMismatch:number}} firstMismatch is -1 when identical
 */
export function verifyReplay(makeWorld, recorded, dt, before = null) {
  const w = makeWorld();
  const again = recordHashes(w, recorded.length, dt, before);
  for (let i = 0; i < recorded.length; i++) if (again[i] !== recorded[i]) return { ok: false, firstMismatch: i };
  return { ok: true, firstMismatch: -1 };
}
