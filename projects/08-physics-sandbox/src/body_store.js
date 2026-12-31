// Phase 18.2: typed-array body storage experiment. Struct-of-arrays copy of the integrator-relevant body state,
// with a pack/unpack bridge to the regular object bodies and a tight integration kernel that matches integrator.js.
import { DYNAMIC, KINEMATIC, STATIC } from './body.js';

const TYPE_CODE = { [STATIC]: 0, [DYNAMIC]: 1, [KINEMATIC]: 2 };
const TYPE_NAME = [STATIC, DYNAMIC, KINEMATIC];

/** Float64 fields stored per body. */
export const FIELDS = ['px', 'py', 'qs', 'qc', 'vx', 'vy', 'w', 'fx', 'fy', 'torque', 'invMass', 'invInertia', 'gravityScale', 'linDamp', 'angDamp', 'lcx', 'lcy'];

/** Allocate a store with room for `capacity` bodies. */
export function createStore(capacity) {
  const s = { capacity, count: 0, type: new Uint8Array(capacity) };
  for (const f of FIELDS) s[f] = new Float64Array(capacity);
  return s;
}

/** Copy body objects into a new store (index i = bodies[i]). */
export function packBodies(bodies) {
  const s = createStore(bodies.length);
  s.count = bodies.length;
  bodies.forEach((b, i) => {
    s.type[i] = TYPE_CODE[b.type];
    s.px[i] = b.xf.p.x; s.py[i] = b.xf.p.y; s.qs[i] = b.xf.q.s; s.qc[i] = b.xf.q.c;
    s.vx[i] = b.v.x; s.vy[i] = b.v.y; s.w[i] = b.w;
    s.fx[i] = b.force.x; s.fy[i] = b.force.y; s.torque[i] = b.torque;
    s.invMass[i] = b.invMass; s.invInertia[i] = b.invInertia; s.gravityScale[i] = b.gravityScale;
    s.linDamp[i] = b.linearDamping; s.angDamp[i] = b.angularDamping;
    s.lcx[i] = b.localCenter.x; s.lcy[i] = b.localCenter.y;
  });
  return s;
}

/** Write the store's motion state back into the body objects (same order as packBodies). */
export function unpackInto(s, bodies) {
  for (let i = 0; i < s.count; i++) {
    const b = bodies[i];
    b.xf.p.x = s.px[i]; b.xf.p.y = s.py[i]; b.xf.q.s = s.qs[i]; b.xf.q.c = s.qc[i];
    b.v.x = s.vx[i]; b.v.y = s.vy[i]; b.w = s.w[i];
    b.force.x = s.fx[i]; b.force.y = s.fy[i]; b.torque = s.torque[i];
  }
  return bodies;
}

/** Read one body back as a plain snapshot (for tests and debugging). */
export function readBody(s, i) {
  return { type: TYPE_NAME[s.type[i]], p: { x: s.px[i], y: s.py[i] }, q: { s: s.qs[i], c: s.qc[i] }, v: { x: s.vx[i], y: s.vy[i] }, w: s.w[i] };
}

/** One semi-implicit Euler step over all bodies; mirrors integrateVelocity + integratePosition + force clearing. */
export function integrateStore(s, dt, gx = 0, gy = 0) {
  const { type, px, py, qs, qc, vx, vy, w, fx, fy, torque, invMass, invInertia, gravityScale, linDamp, angDamp, lcx, lcy } = s;
  for (let i = 0; i < s.count; i++) {
    const t = type[i];
    if (t === 0) continue;
    if (t === 1) {
      vx[i] += dt * (gx * gravityScale[i] + fx[i] * invMass[i]);
      vy[i] += dt * (gy * gravityScale[i] + fy[i] * invMass[i]);
      w[i] += dt * invInertia[i] * torque[i];
      const ld = 1 / (1 + dt * linDamp[i]), ad = 1 / (1 + dt * angDamp[i]);
      vx[i] *= ld; vy[i] *= ld; w[i] *= ad;
    }
    const c = qc[i], sn = qs[i];
    const cx = px[i] + (c * lcx[i] - sn * lcy[i]) + dt * vx[i];
    const cy = py[i] + (sn * lcx[i] + c * lcy[i]) + dt * vy[i];
    const a = w[i] * dt;
    let ns = sn + a * c, nc = c - a * sn;
    const m = Math.hypot(ns, nc);
    if (m > 0) { ns /= m; nc /= m; }
    qs[i] = ns; qc[i] = nc;
    px[i] = cx - (nc * lcx[i] - ns * lcy[i]);
    py[i] = cy - (ns * lcx[i] + nc * lcy[i]);
    fx[i] = 0; fy[i] = 0; torque[i] = 0;
  }
  return s;
}

/** Time `steps` of the typed-array kernel vs the object integrator on identical bodies. Returns { objectMs, storeMs, speedup }. */
export function compareIntegration(makeBodies, stepObject, { steps = 200, dt = 1 / 60, gravity = { x: 0, y: -9.81 }, now = () => performance.now() } = {}) {
  const objs = makeBodies();
  const store = packBodies(makeBodies());
  let t0 = now();
  for (let i = 0; i < steps; i++) for (const b of objs) stepObject(b, dt, gravity);
  const objectMs = now() - t0;
  t0 = now();
  for (let i = 0; i < steps; i++) integrateStore(store, dt, gravity.x, gravity.y);
  const storeMs = now() - t0;
  return { objectMs, storeMs, speedup: storeMs > 0 ? objectMs / storeMs : Infinity };
}
