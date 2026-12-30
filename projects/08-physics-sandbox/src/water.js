// Water regions: rectangular pools (y grows downward, so the surface is the TOP edge) that give bodies
// buoyancy (Archimedes: F = rho * g * submergedArea, applied at the submerged centroid) and linear + quadratic drag.
import { DYNAMIC, applyForce, applyTorque, worldCenter } from './body.js';
import { apply } from './transform.js';
import { boxVertices } from './shapes.js';
import { signedArea } from './polygon.js';

/** Create a set of water regions. */
export const createWater = () => ({ pools: [], nextId: 1 });

/** Add a pool. o: { x, y (centre), w, h, density (default 1000 kg/m^3), linearDrag, quadDrag, flow {x,y} }. Returns its id. */
export function addPool(set, o) {
  if (!(o.w > 0 && o.h > 0)) throw new RangeError('pool needs w,h > 0');
  const p = {
    id: set.nextId++, x: o.x, y: o.y, w: o.w, h: o.h, density: o.density ?? 1000,
    linearDrag: o.linearDrag ?? 2, quadDrag: o.quadDrag ?? 1, flow: { x: o.flow?.x ?? 0, y: o.flow?.y ?? 0 },
  };
  set.pools.push(p);
  return p.id;
}

/** Pool bounds { x0, y0, x1, y1 }; y0 is the surface. */
export const poolBounds = (p) => ({ x0: p.x - p.w / 2, y0: p.y - p.h / 2, x1: p.x + p.w / 2, y1: p.y + p.h / 2 });

/** True when point q is inside the pool. */
export function inPool(p, q) {
  const b = poolBounds(p);
  return q.x >= b.x0 && q.x <= b.x1 && q.y >= b.y0 && q.y <= b.y1;
}

// Sutherland-Hodgman clip of a polygon against one axis-aligned half-plane. keep(pt) tells which side stays.
function clipEdge(pts, inside, cross) {
  const out = [];
  for (let i = 0; i < pts.length; i++) {
    const a = pts[i], b = pts[(i + 1) % pts.length];
    const ia = inside(a), ib = inside(b);
    if (ia) out.push(a);
    if (ia !== ib) out.push(cross(a, b));
  }
  return out;
}

/** Clip a polygon to the pool rectangle. */
export function clipToPool(pts, p) {
  const b = poolBounds(p);
  const atX = (x) => (a, c) => ({ x, y: a.y + ((c.y - a.y) * (x - a.x)) / (c.x - a.x) });
  const atY = (y) => (a, c) => ({ x: a.x + ((c.x - a.x) * (y - a.y)) / (c.y - a.y), y });
  let r = pts;
  r = clipEdge(r, (q) => q.x >= b.x0, atX(b.x0)); if (!r.length) return r;
  r = clipEdge(r, (q) => q.x <= b.x1, atX(b.x1)); if (!r.length) return r;
  r = clipEdge(r, (q) => q.y >= b.y0, atY(b.y0)); if (!r.length) return r;
  return clipEdge(r, (q) => q.y <= b.y1, atY(b.y1));
}

const CIRCLE_SIDES = 48;
/** World-space polygon of a shape (circles become 48-gons with the same area). */
export function shapeWorldPolygon(sh, xform) {
  if (sh.type === 'circle') {
    const r = sh.r * Math.sqrt((2 * Math.PI) / (CIRCLE_SIDES * Math.sin((2 * Math.PI) / CIRCLE_SIDES)));
    return Array.from({ length: CIRCLE_SIDES }, (_, i) => {
      const a = (2 * Math.PI * i) / CIRCLE_SIDES;
      return apply(xform, { x: sh.center.x + r * Math.cos(a), y: sh.center.y + r * Math.sin(a) });
    });
  }
  const verts = sh.type === 'box' ? boxVertices(sh) : sh.verts;
  return verts.map((v) => apply(xform, v));
}

/** Area and centroid of a polygon ({area:0} when degenerate). */
export function polyAreaCentroid(pts) {
  if (pts.length < 3) return { area: 0, x: 0, y: 0 };
  const A = signedArea(pts);
  if (Math.abs(A) < 1e-12) return { area: 0, x: 0, y: 0 };
  let cx = 0, cy = 0;
  for (let i = 0; i < pts.length; i++) {
    const a = pts[i], b = pts[(i + 1) % pts.length], c = a.x * b.y - b.x * a.y;
    cx += (a.x + b.x) * c; cy += (a.y + b.y) * c;
  }
  return { area: Math.abs(A), x: cx / (6 * A), y: cy / (6 * A) };
}

/** Submerged area and centroid of a body in one pool. */
export function submerged(body, pool) {
  let area = 0, mx = 0, my = 0;
  for (const { shape } of body.shapes) {
    const r = polyAreaCentroid(clipToPool(shapeWorldPolygon(shape, body.xf), pool));
    area += r.area; mx += r.area * r.x; my += r.area * r.y;
  }
  return area > 0 ? { area, x: mx / area, y: my / area } : { area: 0, x: 0, y: 0 };
}

/** Total area of a body's shapes. */
export function bodyArea(body) {
  let a = 0;
  for (const { shape } of body.shapes) a += polyAreaCentroid(shapeWorldPolygon(shape, body.xf)).area;
  return a;
}

/** Buoyant force on a body in a pool (upward = -y with gravity g = {x,y}); includes the point of application. */
export function buoyancy(body, pool, g = { x: 0, y: 9.81 }) {
  const s = submerged(body, pool);
  if (s.area === 0) return { force: { x: 0, y: 0 }, point: null, area: 0, fraction: 0 };
  const k = pool.density * s.area;
  return { force: { x: -g.x * k, y: -g.y * k }, point: { x: s.x, y: s.y }, area: s.area, fraction: s.area / bodyArea(body) };
}

/** Drag from the water on a body at relative velocity: -(c1 + c2*|u|) * fraction * u, scaled by b.waterDrag (default 1). */
export function waterDrag(pool, v, fraction, scale = 1) {
  const ux = v.x - pool.flow.x, uy = v.y - pool.flow.y;
  const k = -(pool.linearDrag + pool.quadDrag * Math.hypot(ux, uy)) * fraction * scale;
  return { x: k * ux, y: k * uy };
}

/** Apply buoyancy, drag and angular damping from every pool to the dynamic bodies. Returns the number of body-pool contacts. */
export function applyWater(bodies, set, g = { x: 0, y: 9.81 }) {
  let n = 0;
  for (const b of bodies) {
    if (b.type !== DYNAMIC || b.ignoreWater) continue;
    for (const pool of set.pools) {
      const r = buoyancy(b, pool, g);
      if (r.area === 0) continue;
      applyForce(b, r.force, r.point);
      const d = waterDrag(pool, b.v, r.fraction, b.waterDrag ?? 1);
      applyForce(b, { x: d.x * b.mass, y: d.y * b.mass });
      applyTorque(b, -b.w * (pool.linearDrag + pool.quadDrag * Math.abs(b.w)) * r.fraction * b.inertia);
      n++;
    }
  }
  return n;
}

/** Equilibrium submerged fraction of a body of density rho in a fluid of density rhoFluid (floats when < 1). */
export const floatFraction = (rho, rhoFluid = 1000) => Math.min(1, rho / rhoFluid);

/** Which pool (if any) contains the body's centre of mass; returns the pool or null. */
export function poolOf(set, body) {
  const c = worldCenter(body);
  return set.pools.find((p) => inPool(p, c)) ?? null;
}

/** JSON round-trip for scene files. */
export const waterToJSON = (set) => JSON.parse(JSON.stringify({ pools: set.pools }));
export function waterFromJSON(j) {
  const s = createWater();
  for (const p of j.pools ?? []) addPool(s, p);
  return s;
}
