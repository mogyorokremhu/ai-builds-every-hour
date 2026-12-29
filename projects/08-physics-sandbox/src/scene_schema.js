// Scene JSON schema + validator (task 11.1). A scene is plain JSON:
// { version, gravity:{x,y}, bodies:[{id,type,position,angle,...,shapes:[...]}], joints:[{type,bodyA,bodyB,...}] }
export const SCENE_VERSION = 1;
export const BODY_TYPES = ['static', 'dynamic', 'kinematic'];
export const SHAPE_TYPES = ['circle', 'box', 'polygon'];
export const JOINT_TYPES = ['revolute', 'distance', 'weld', 'prismatic', 'spring', 'rope', 'mouse'];

const isNum = (v) => typeof v === 'number' && Number.isFinite(v);
const isVec = (v) => v !== null && typeof v === 'object' && isNum(v.x) && isNum(v.y);

/** Declarative description of the format, handy for docs and the editor. */
export const SCHEMA = {
  version: 'integer >= 1',
  gravity: 'vec2 {x,y}',
  bodies: {
    id: 'unique non-negative integer',
    type: BODY_TYPES,
    position: 'vec2', angle: 'number', linearVelocity: 'vec2', angularVelocity: 'number',
    linearDamping: 'number >= 0', angularDamping: 'number >= 0', gravityScale: 'number',
    fixedRotation: 'boolean',
    shapes: { circle: ['r', 'center?'], box: ['hx', 'hy', 'center?', 'angle?'], polygon: ['verts (>=3)'], density: 'number > 0' },
  },
  joints: { type: JOINT_TYPES, bodyA: 'body id', bodyB: 'body id', anchor: 'vec2' },
};

function checkShape(s, path, errors) {
  if (s === null || typeof s !== 'object') return errors.push(`${path}: shape must be an object`);
  if (!SHAPE_TYPES.includes(s.type)) return errors.push(`${path}.type: unknown shape type ${JSON.stringify(s.type)}`);
  if (s.density !== undefined && !(isNum(s.density) && s.density > 0)) errors.push(`${path}.density: must be a number > 0`);
  if (s.center !== undefined && !isVec(s.center)) errors.push(`${path}.center: must be {x,y}`);
  if (s.type === 'circle' && !(isNum(s.r) && s.r > 0)) errors.push(`${path}.r: radius must be > 0`);
  if (s.type === 'box') {
    if (!(isNum(s.hx) && s.hx > 0)) errors.push(`${path}.hx: half extent must be > 0`);
    if (!(isNum(s.hy) && s.hy > 0)) errors.push(`${path}.hy: half extent must be > 0`);
    if (s.angle !== undefined && !isNum(s.angle)) errors.push(`${path}.angle: must be a number`);
  }
  if (s.type === 'polygon') {
    if (!Array.isArray(s.verts) || s.verts.length < 3) errors.push(`${path}.verts: need at least 3 vertices`);
    else s.verts.forEach((v, i) => { if (!isVec(v)) errors.push(`${path}.verts[${i}]: must be {x,y}`); });
  }
}

function checkBody(b, i, ids, errors) {
  const path = `bodies[${i}]`;
  if (b === null || typeof b !== 'object') return errors.push(`${path}: must be an object`);
  if (!(Number.isInteger(b.id) && b.id >= 0)) errors.push(`${path}.id: must be a non-negative integer`);
  else if (ids.has(b.id)) errors.push(`${path}.id: duplicate id ${b.id}`);
  else ids.add(b.id);
  if (!BODY_TYPES.includes(b.type)) errors.push(`${path}.type: must be one of ${BODY_TYPES.join(', ')}`);
  if (!isVec(b.position)) errors.push(`${path}.position: must be {x,y}`);
  for (const k of ['angle', 'angularVelocity', 'gravityScale']) {
    if (b[k] !== undefined && !isNum(b[k])) errors.push(`${path}.${k}: must be a number`);
  }
  for (const k of ['linearDamping', 'angularDamping']) {
    if (b[k] !== undefined && !(isNum(b[k]) && b[k] >= 0)) errors.push(`${path}.${k}: must be a number >= 0`);
  }
  if (b.linearVelocity !== undefined && !isVec(b.linearVelocity)) errors.push(`${path}.linearVelocity: must be {x,y}`);
  if (b.fixedRotation !== undefined && typeof b.fixedRotation !== 'boolean') errors.push(`${path}.fixedRotation: must be a boolean`);
  if (!Array.isArray(b.shapes)) errors.push(`${path}.shapes: must be an array`);
  else b.shapes.forEach((s, j) => checkShape(s, `${path}.shapes[${j}]`, errors));
}

/**
 * Validate a parsed scene object. Returns { ok, errors } where errors are readable
 * strings with a JSON-path prefix. Never throws.
 */
export function validateScene(scene) {
  const errors = [];
  if (scene === null || typeof scene !== 'object' || Array.isArray(scene)) return { ok: false, errors: ['scene: must be an object'] };
  if (!(Number.isInteger(scene.version) && scene.version >= 1)) errors.push('version: must be an integer >= 1');
  else if (scene.version > SCENE_VERSION) errors.push(`version: ${scene.version} is newer than supported ${SCENE_VERSION}`);
  if (scene.gravity !== undefined && !isVec(scene.gravity)) errors.push('gravity: must be {x,y}');
  const ids = new Set();
  if (!Array.isArray(scene.bodies)) errors.push('bodies: must be an array');
  else scene.bodies.forEach((b, i) => checkBody(b, i, ids, errors));
  const joints = scene.joints ?? [];
  if (!Array.isArray(joints)) errors.push('joints: must be an array');
  else joints.forEach((j, i) => {
    const path = `joints[${i}]`;
    if (j === null || typeof j !== 'object') return errors.push(`${path}: must be an object`);
    if (!JOINT_TYPES.includes(j.type)) errors.push(`${path}.type: unknown joint type ${JSON.stringify(j.type)}`);
    for (const k of ['bodyA', 'bodyB']) {
      if (!Number.isInteger(j[k])) errors.push(`${path}.${k}: must be a body id`);
      else if (Array.isArray(scene.bodies) && !ids.has(j[k])) errors.push(`${path}.${k}: no body with id ${j[k]}`);
    }
    if (j.bodyA !== undefined && j.bodyA === j.bodyB) errors.push(`${path}: bodyA and bodyB must differ`);
    if (j.anchor !== undefined && !isVec(j.anchor)) errors.push(`${path}.anchor: must be {x,y}`);
  });
  return { ok: errors.length === 0, errors };
}

/** Throwing variant: returns the scene or throws an Error listing every problem. */
export function assertScene(scene) {
  const { ok, errors } = validateScene(scene);
  if (!ok) throw new Error(`invalid scene:\n - ${errors.join('\n - ')}`);
  return scene;
}
