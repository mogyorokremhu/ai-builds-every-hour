// Canvas shape drawing (8.2): circles, boxes and polygons with fill styles.
// Works on any CanvasRenderingContext2D-like object, so it is testable with a mock context.
import { apply } from './transform.js';
import { boxVertices } from './shapes.js';

export const DEFAULT_STYLE = { fill: '#4a90d9', stroke: '#1d3557', lineWidth: 1.5, alpha: 1, pattern: 'solid' };

/** Merge a partial style over the defaults. */
export const style = (s = {}) => ({ ...DEFAULT_STYLE, ...s });

/** World-space outline points of a polygon/box shape on a body transform. */
export function outline(shape, xform) {
  const verts = shape.type === 'box' ? boxVertices(shape) : shape.verts;
  return verts.map((v) => apply(xform, v));
}

function paint(ctx, st) {
  ctx.globalAlpha = st.alpha;
  if (st.pattern === 'hatch') {
    ctx.save();
    ctx.clip();
    ctx.fillStyle = st.fill;
    ctx.globalAlpha = st.alpha * 0.35;
    ctx.fill();
    ctx.globalAlpha = st.alpha;
    ctx.strokeStyle = st.fill;
    ctx.lineWidth = 1;
    const { x, y, w, h } = ctx.__bounds ?? { x: -4096, y: -4096, w: 8192, h: 8192 };
    ctx.beginPath();
    for (let d = 0; d < w + h; d += 8) { ctx.moveTo(x + d, y); ctx.lineTo(x + d - h, y + h); }
    ctx.stroke();
    ctx.restore();
  } else if (st.pattern !== 'none') {
    ctx.fillStyle = st.fill;
    ctx.fill();
  }
  if (st.lineWidth > 0 && st.stroke) {
    ctx.strokeStyle = st.stroke;
    ctx.lineWidth = st.lineWidth;
    ctx.stroke();
  }
}

/** Draw a circle shape. A radius line shows the body rotation. */
export function drawCircle(ctx, camera, shape, xform, s) {
  const st = style(s);
  const c = camera.worldToScreen(apply(xform, shape.center));
  const r = camera.lengthToScreen(shape.r);
  ctx.save();
  ctx.beginPath();
  ctx.arc(c.x, c.y, r, 0, Math.PI * 2);
  ctx.__bounds = { x: c.x - r, y: c.y - r, w: 2 * r, h: 2 * r };
  paint(ctx, st);
  if (st.lineWidth > 0 && st.stroke) {
    ctx.beginPath();
    ctx.moveTo(c.x, c.y);
    ctx.lineTo(c.x + r * xform.q.c, c.y - r * xform.q.s); // screen y is flipped
    ctx.stroke();
  }
  ctx.restore();
}

/** Draw a closed polygon given world-space points. */
export function drawPolygonPoints(ctx, camera, pts, s) {
  const st = style(s);
  const sp = pts.map((p) => camera.worldToScreen(p));
  ctx.save();
  ctx.beginPath();
  sp.forEach((p, i) => (i ? ctx.lineTo(p.x, p.y) : ctx.moveTo(p.x, p.y)));
  ctx.closePath();
  const xs = sp.map((p) => p.x), ys = sp.map((p) => p.y);
  const x = Math.min(...xs), y = Math.min(...ys);
  ctx.__bounds = { x, y, w: Math.max(...xs) - x, h: Math.max(...ys) - y };
  paint(ctx, st);
  ctx.restore();
}

/** Draw any shape (circle, box or polygon) on a body transform. */
export function drawShape(ctx, camera, shape, xform, s) {
  if (shape.type === 'circle') return drawCircle(ctx, camera, shape, xform, s);
  if (shape.type === 'box' || shape.type === 'polygon') return drawPolygonPoints(ctx, camera, outline(shape, xform), s);
  throw new TypeError(`unknown shape ${shape.type}`);
}

/** Draw every shape of a body. */
export function drawBody(ctx, camera, body, s) {
  for (const { shape } of body.shapes) drawShape(ctx, camera, shape, body.xf, s);
}
