// Editor transform handles 12.2: move (x / y / free), rotate and scale handles for the primary selected body.
import { xf, angle as xfAngle } from './transform.js';
import { resetMassData, DYNAMIC } from './body.js';
import { bodyBounds } from './selection.js';

const MIN_SCALE = 0.05;

/** Return a copy of a local-space shape scaled uniformly by k about the body origin. */
export function scaleShape(sh, k) {
  const c = { x: sh.center ? sh.center.x * k : 0, y: sh.center ? sh.center.y * k : 0 };
  if (sh.type === 'circle') return { ...sh, r: sh.r * k, center: c };
  if (sh.type === 'box') return { ...sh, hx: sh.hx * k, hy: sh.hy * k, center: c };
  if (sh.type === 'polygon') return { ...sh, verts: sh.verts.map((v) => ({ x: v.x * k, y: v.y * k })) };
  throw new TypeError(`unknown shape ${sh.type}`);
}

/** Screen-space handle layout for a body: origin, axis arrow tips, rotate knob and four corner scale handles. */
export function handleLayout(body, camera, { arrow = 60, knob = 80 } = {}) {
  const origin = camera.worldToScreen(body.xf.p);
  const bb = bodyBounds(body);
  const a = xfAngle(body.xf);
  const layout = {
    origin,
    moveX: { x: origin.x + arrow, y: origin.y },
    moveY: { x: origin.x, y: origin.y - arrow },
    rotate: { x: origin.x + Math.cos(a) * knob, y: origin.y - Math.sin(a) * knob },
    scale: {},
  };
  if (bb) {
    const lo = camera.worldToScreen({ x: bb.min.x, y: bb.max.y }), hi = camera.worldToScreen({ x: bb.max.x, y: bb.min.y });
    layout.scale = { nw: { x: lo.x, y: lo.y }, ne: { x: hi.x, y: lo.y }, se: { x: hi.x, y: hi.y }, sw: { x: lo.x, y: hi.y } };
  }
  return layout;
}

/** Which handle (if any) is under the screen point? Returns a kind string or null. Small handles win over the body. */
export function hitHandle(layout, sx, sy, radius = 8) {
  const near = (p) => p && Math.hypot(p.x - sx, p.y - sy) <= radius;
  if (near(layout.rotate)) return 'rotate';
  for (const k of Object.keys(layout.scale)) if (near(layout.scale[k])) return `scale-${k}`;
  if (near(layout.moveX)) return 'move-x';
  if (near(layout.moveY)) return 'move-y';
  if (Math.hypot(layout.origin.x - sx, layout.origin.y - sy) <= radius) return 'move-xy';
  return null;
}

/** Start a handle drag at a world point; remembers the body's starting pose and shapes. */
export function beginHandleDrag(body, kind, worldPt) {
  const p = body.xf.p;
  return {
    kind, body, start: { ...worldPt },
    pos0: { x: p.x, y: p.y }, angle0: xfAngle(body.xf),
    shapes0: body.shapes.map((s) => ({ shape: s.shape, density: s.density })),
    dist0: Math.max(1e-9, Math.hypot(worldPt.x - p.x, worldPt.y - p.y)),
    ang0: Math.atan2(worldPt.y - p.y, worldPt.x - p.x),
  };
}

/** Apply a drag update for the current world point. Optional snap: {angleStep, grid}. Returns the body. */
export function updateHandleDrag(d, worldPt, snap = {}) {
  const b = d.body;
  if (d.kind.startsWith('move')) {
    let dx = worldPt.x - d.start.x, dy = worldPt.y - d.start.y;
    if (d.kind === 'move-x') dy = 0;
    if (d.kind === 'move-y') dx = 0;
    let x = d.pos0.x + dx, y = d.pos0.y + dy;
    if (snap.grid > 0) { x = Math.round(x / snap.grid) * snap.grid; y = Math.round(y / snap.grid) * snap.grid; }
    b.xf = xf({ x, y }, d.angle0);
  } else if (d.kind === 'rotate') {
    let a = d.angle0 + (Math.atan2(worldPt.y - d.pos0.y, worldPt.x - d.pos0.x) - d.ang0);
    if (snap.angleStep > 0) a = Math.round(a / snap.angleStep) * snap.angleStep;
    b.xf = xf(d.pos0, a);
  } else if (d.kind.startsWith('scale')) {
    const k = Math.max(MIN_SCALE, Math.hypot(worldPt.x - d.pos0.x, worldPt.y - d.pos0.y) / d.dist0);
    b.shapes = d.shapes0.map((s) => ({ shape: scaleShape(s.shape, k), density: s.density }));
    d.scale = k;
    if (b.type === DYNAMIC) resetMassData(b);
  } else throw new TypeError(`unknown handle ${d.kind}`);
  return b;
}

/** Restore the pose and shapes the drag started with (Escape to cancel). */
export function cancelHandleDrag(d) {
  d.body.xf = xf(d.pos0, d.angle0);
  d.body.shapes = d.shapes0.map((s) => ({ shape: s.shape, density: s.density }));
  if (d.body.type === DYNAMIC) resetMassData(d.body);
}

/** Draw handles on a canvas-like context. */
export function drawHandles(ctx, layout) {
  const o = layout.origin;
  ctx.save();
  ctx.lineWidth = 2;
  ctx.strokeStyle = '#e63946'; ctx.beginPath(); ctx.moveTo(o.x, o.y); ctx.lineTo(layout.moveX.x, layout.moveX.y); ctx.stroke();
  ctx.strokeStyle = '#2a9d8f'; ctx.beginPath(); ctx.moveTo(o.x, o.y); ctx.lineTo(layout.moveY.x, layout.moveY.y); ctx.stroke();
  ctx.strokeStyle = '#ffb703'; ctx.beginPath(); ctx.moveTo(o.x, o.y); ctx.lineTo(layout.rotate.x, layout.rotate.y); ctx.stroke();
  ctx.beginPath(); ctx.arc(layout.rotate.x, layout.rotate.y, 6, 0, Math.PI * 2); ctx.stroke();
  ctx.fillStyle = '#8ecae6';
  for (const p of Object.values(layout.scale)) ctx.fillRect(p.x - 4, p.y - 4, 8, 8);
  ctx.restore();
}
