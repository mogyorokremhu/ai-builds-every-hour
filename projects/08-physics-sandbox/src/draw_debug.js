// Debug overlay (17.1): body AABBs, contact points and contact normals.
// Works on any CanvasRenderingContext2D-like object (mock-able in tests).
import { bodyAABB } from './broadphase_brute.js';

export const DEBUG_STYLE = {
  aabb: '#2a9d8f', awake: '#2a9d8f', asleep: '#8d99ae', point: '#e63946', normal: '#f4a261',
  lineWidth: 1, pointRadius: 3, normalLength: 0.6,
};

/** Screen-space rectangle {x, y, w, h} of a world AABB. */
export function aabbRect(camera, box) {
  const a = camera.worldToScreen({ x: box.min.x, y: box.max.y });
  const b = camera.worldToScreen({ x: box.max.x, y: box.min.y });
  return { x: Math.min(a.x, b.x), y: Math.min(a.y, b.y), w: Math.abs(b.x - a.x), h: Math.abs(b.y - a.y) };
}

/** Screen-space normal segment from a contact point: `length` world units along the unit normal. */
export function normalSegment(camera, point, normal, length = DEBUG_STYLE.normalLength) {
  const from = camera.worldToScreen(point);
  const to = camera.worldToScreen({ x: point.x + normal.x * length, y: point.y + normal.y * length });
  return { from, to };
}

/** Draw one rectangle per body AABB. Sleeping bodies (isAwake === false) are grey. Returns the count drawn. */
export function drawAABBs(ctx, camera, bodies, s = {}) {
  const st = { ...DEBUG_STYLE, ...s };
  ctx.lineWidth = st.lineWidth;
  let n = 0;
  for (const body of bodies) {
    const box = bodyAABB(body);
    if (!box) continue;
    const r = aabbRect(camera, box);
    ctx.strokeStyle = body.isAwake === false ? st.asleep : st.awake;
    ctx.strokeRect(r.x, r.y, r.w, r.h);
    n++;
  }
  return n;
}

/**
 * Draw contact points (dots) and normals (lines) for manifolds {normal, points:[{point}]}.
 * Returns the number of contact points drawn.
 */
export function drawContacts(ctx, camera, manifolds, s = {}) {
  const st = { ...DEBUG_STYLE, ...s };
  ctx.lineWidth = st.lineWidth;
  let n = 0;
  for (const m of manifolds) {
    for (const cp of m.points) {
      const p = camera.worldToScreen(cp.point);
      const seg = normalSegment(camera, cp.point, m.normal, st.normalLength);
      ctx.strokeStyle = st.normal;
      ctx.beginPath();
      ctx.moveTo(seg.from.x, seg.from.y);
      ctx.lineTo(seg.to.x, seg.to.y);
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(p.x, p.y, st.pointRadius, 0, Math.PI * 2);
      ctx.fillStyle = st.point;
      ctx.fill();
      n++;
    }
  }
  return n;
}

/** Draw the whole overlay according to flags {aabbs, contacts}. */
export function drawDebug(ctx, camera, bodies, manifolds, flags = { aabbs: true, contacts: true }, s = {}) {
  return {
    aabbs: flags.aabbs ? drawAABBs(ctx, camera, bodies, s) : 0,
    contacts: flags.contacts ? drawContacts(ctx, camera, manifolds, s) : 0,
  };
}
