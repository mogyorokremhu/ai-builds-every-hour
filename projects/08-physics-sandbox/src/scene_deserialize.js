// Deserialize scene JSON into a world (task 11.3). Inverse of scene_serialize.js.
// Bodies are recreated with the saved ids (world.nextId moves past the largest one), so
// joints and later edits keep referring to the same bodies. Joints are rebuilt from their
// `def` descriptor, which is stored back on the new joint so a second save is identical.
import { assertScene } from './scene_schema.js';
import { createWorld, addBody } from './world.js';
import { createBody, resetMassData } from './body.js';
import { circle, box } from './shapes.js';
import { createJointList } from './joint.js';
import { createRevoluteJoint } from './revolute_joint.js';
import { createWeldJoint } from './weld_joint.js';
import { createPrismaticJoint } from './prismatic_joint.js';
import { createDistanceJoint } from './distance_joint.js';
import { createSpringJoint } from './spring_joint.js';
import { createRopeJoint } from './rope_joint.js';

const OWN_KEYS = new Set(['type', 'bodyA', 'bodyB', 'collideConnected']);

/** Build a runtime shape from its scene description. Polygons keep their vertex order. */
export function deserializeShape(s) {
  if (s.type === 'circle') return circle(s.r, s.center ? { ...s.center } : undefined);
  if (s.type === 'box') return box(s.hx, s.hy, s.center ? { ...s.center } : undefined, s.angle ?? 0);
  if (s.type === 'polygon') return { type: 'polygon', verts: s.verts.map((v) => ({ x: v.x, y: v.y })) };
  throw new TypeError(`cannot deserialize shape ${s.type}`);
}

/** Build one body (not yet added to a world). Shape densities are applied per shape. */
export function deserializeBody(sb) {
  const body = createBody({
    type: sb.type, position: sb.position, angle: sb.angle ?? 0,
    linearVelocity: sb.linearVelocity, angularVelocity: sb.angularVelocity,
    linearDamping: sb.linearDamping, angularDamping: sb.angularDamping,
    gravityScale: sb.gravityScale, fixedRotation: sb.fixedRotation,
  });
  for (const s of sb.shapes) body.shapes.push({ shape: deserializeShape(s), density: s.density ?? 1 });
  resetMassData(body); // no-op for non-dynamic bodies
  return body;
}

/** Create a joint from its scene description, given a body lookup. Returns the joint. */
export function deserializeJoint(sj, byId) {
  const a = byId.get(sj.bodyA), b = byId.get(sj.bodyB);
  if (!a || !b) throw new Error(`joint references missing body ${a ? sj.bodyB : sj.bodyA}`);
  const def = {};
  for (const [k, v] of Object.entries(sj)) if (!OWN_KEYS.has(k)) def[k] = v;
  const opts = { ...def, collideConnected: !!sj.collideConnected };
  let j;
  switch (sj.type) {
    case 'revolute': j = createRevoluteJoint(a, b, def.anchor, opts); break;
    case 'weld': j = createWeldJoint(a, b, def.anchor, opts); break;
    case 'prismatic': j = createPrismaticJoint(a, b, def.anchor, def.axis ?? { x: 1, y: 0 }, opts); break;
    case 'distance': j = createDistanceJoint(a, b, def.anchorA ?? def.anchor, def.anchorB ?? def.anchor, opts); break;
    case 'spring': j = createSpringJoint(a, b, def.anchorA ?? def.anchor, def.anchorB ?? def.anchor, opts); break;
    case 'rope': j = createRopeJoint(a, b, def.anchorA ?? def.anchor, def.anchorB ?? def.anchor, opts); break;
    default: throw new Error(`cannot rebuild joint type ${sj.type}`);
  }
  j.def = def;
  return j;
}

/**
 * Build a new world from a scene object (validated first; throws listing every problem).
 * Returns { world, bodiesById } where bodiesById maps the saved ids to live bodies.
 */
export function deserializeScene(scene) {
  assertScene(scene);
  const world = createWorld({ gravity: scene.gravity });
  world.joints = createJointList();
  const byId = new Map();
  let maxId = 0;
  for (const sb of scene.bodies) {
    const body = addBody(world, deserializeBody(sb));
    // addBody hands out sequential ids; re-key to the saved id
    world.byId.delete(body.id);
    body.id = sb.id;
    world.byId.set(sb.id, body);
    byId.set(sb.id, body);
    if (sb.id > maxId) maxId = sb.id;
  }
  world.nextId = maxId + 1;
  for (const sj of scene.joints ?? []) world.joints.add(deserializeJoint(sj, byId));
  return { world, bodiesById: byId };
}

/** Parse JSON text and deserialize it. Bad JSON gives a clear error. */
export function worldFromJson(text) {
  let data;
  try { data = JSON.parse(text); } catch (e) { throw new Error(`scene is not valid JSON: ${e.message}`); }
  return deserializeScene(data);
}
