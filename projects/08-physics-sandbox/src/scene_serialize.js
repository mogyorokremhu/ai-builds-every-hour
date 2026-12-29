// Serialize a world to scene JSON (task 11.2). Output validates against scene_schema.js.
// Bodies are written with their stable world ids. Shapes are copied with sensible defaults omitted.
// Joints are serialized from an optional `j.def` descriptor ({ anchor, ...options }); joints
// without one cannot be rebuilt from the live object (anchors are closed over), so they are
// counted in the result's `skippedJoints` instead of being written wrongly.
import { SCENE_VERSION } from './scene_schema.js';
import { angleOf } from './rot2.js';

const r6 = (n) => Math.round(n * 1e6) / 1e6; // trim float noise, keeps JSON compact and stable
const vec = (v) => ({ x: r6(v.x), y: r6(v.y) });
const isZero = (v) => v.x === 0 && v.y === 0;

/** Serialize one shape (local space). */
export function serializeShape(sh, density) {
  const out = { type: sh.type };
  if (sh.type === 'circle') {
    out.r = r6(sh.r);
    if (sh.center && !isZero(sh.center)) out.center = vec(sh.center);
  } else if (sh.type === 'box') {
    out.hx = r6(sh.hx); out.hy = r6(sh.hy);
    if (sh.center && !isZero(sh.center)) out.center = vec(sh.center);
    if (sh.angle) out.angle = r6(sh.angle);
  } else if (sh.type === 'polygon') {
    out.verts = sh.verts.map(vec);
  } else throw new TypeError(`cannot serialize shape ${sh.type}`);
  if (density !== undefined && density !== 1) out.density = r6(density);
  return out;
}

/** Serialize one body. Defaults (zero velocity, no damping, gravityScale 1) are omitted. */
export function serializeBody(b) {
  const out = { id: b.id, type: b.type, position: vec(b.xf.p), angle: r6(angleOf(b.xf.q)) };
  if (!isZero(b.v)) out.linearVelocity = vec(b.v);
  if (b.w) out.angularVelocity = r6(b.w);
  if (b.linearDamping) out.linearDamping = r6(b.linearDamping);
  if (b.angularDamping) out.angularDamping = r6(b.angularDamping);
  if (b.gravityScale !== 1) out.gravityScale = r6(b.gravityScale);
  if (b.fixedRotation) out.fixedRotation = true;
  out.shapes = b.shapes.map(({ shape, density }) => serializeShape(shape, density));
  return out;
}

/** Serialize a joint that has a `def` descriptor; returns null when it has none. */
export function serializeJoint(j) {
  if (!j.def) return null;
  const out = { type: j.type, bodyA: j.bodyA.id, bodyB: j.bodyB.id };
  for (const [k, v] of Object.entries(j.def)) {
    if (v === undefined || v === Infinity) continue;
    out[k] = v && typeof v === 'object' && 'x' in v ? vec(v) : v;
  }
  if (j.collideConnected) out.collideConnected = true;
  return out;
}

/**
 * Serialize a world. Returns { scene, skippedJoints }. `scene` is plain JSON-safe data;
 * `JSON.stringify(scene)` is deterministic for identical worlds (bodies in world order).
 */
export function serializeWorld(world) {
  const joints = [];
  let skippedJoints = 0;
  for (const j of world.joints?.joints ?? []) {
    const s = j.broken ? null : serializeJoint(j);
    if (s) joints.push(s); else skippedJoints++;
  }
  const scene = {
    version: SCENE_VERSION,
    gravity: vec(world.gravity),
    bodies: world.bodies.map(serializeBody),
    joints,
  };
  return { scene, skippedJoints };
}

/** Convenience: scene as a JSON string (pretty when `indent` > 0). */
export const sceneToJson = (world, indent = 0) => JSON.stringify(serializeWorld(world).scene, null, indent || undefined);
