// Joint drawing (8.4): rods as lines, springs as zigzags, pins as small circles.
// Works on any CanvasRenderingContext2D-like object (mock-able in tests).
import { worldAnchor } from './joint.js';

export const JOINT_STYLE = { stroke: '#e07a1f', broken: '#999999', lineWidth: 2, pinRadius: 4, coils: 8, amplitude: 6 };

/** World-space anchor pair of a joint (revolute/weld joints share one point, so both ends coincide). */
export function jointAnchors(j) {
  const a = worldAnchor(j.bodyA, j.localAnchorA ?? { x: 0, y: 0 });
  const b = worldAnchor(j.bodyB, j.localAnchorB ?? { x: 0, y: 0 });
  return [a, b];
}

/** Screen-space zigzag points from p to q with `coils` teeth of the given amplitude (pixels). */
export function zigzag(p, q, coils = 8, amplitude = 6) {
  const dx = q.x - p.x, dy = q.y - p.y;
  const len = Math.hypot(dx, dy);
  if (len < 1e-9) return [p, q];
  const ux = dx / len, uy = dy / len, nx = -uy, ny = ux;
  const lead = Math.min(len * 0.15, 12);
  const pts = [p, { x: p.x + ux * lead, y: p.y + uy * lead }];
  const span = len - 2 * lead;
  const n = coils * 2;
  for (let i = 1; i <= n; i++) {
    const t = lead + (span * (i - 0.5)) / n;
    const s = i % 2 ? 1 : -1;
    pts.push({ x: p.x + ux * t + nx * amplitude * s, y: p.y + uy * t + ny * amplitude * s });
  }
  pts.push({ x: q.x - ux * lead, y: q.y - uy * lead }, q);
  return pts;
}

function polyline(ctx, pts) {
  ctx.beginPath();
  pts.forEach((pt, i) => (i ? ctx.lineTo(pt.x, pt.y) : ctx.moveTo(pt.x, pt.y)));
  ctx.stroke();
}

function pin(ctx, p, r, color) {
  ctx.beginPath();
  ctx.arc(p.x, p.y, r, 0, Math.PI * 2);
  ctx.fillStyle = '#ffffff';
  ctx.fill();
  ctx.strokeStyle = color;
  ctx.stroke();
}

/** Draw one joint. Springs zigzag, revolute/weld show a pin, everything else is a straight line. */
export function drawJoint(ctx, camera, j, s = {}) {
  const st = { ...JOINT_STYLE, ...s };
  const color = j.broken ? st.broken : st.stroke;
  const [wa, wb] = jointAnchors(j);
  const a = camera.worldToScreen(wa), b = camera.worldToScreen(wb);
  ctx.save();
  ctx.strokeStyle = color;
  ctx.lineWidth = st.lineWidth;
  if (j.broken) ctx.setLineDash?.([4, 4]);
  if (j.type === 'spring') polyline(ctx, zigzag(a, b, st.coils, st.amplitude));
  else if (j.type === 'revolute' || j.type === 'weld') pin(ctx, a, st.pinRadius, color);
  else polyline(ctx, [a, b]);
  if (j.type !== 'revolute' && j.type !== 'weld') { pin(ctx, a, st.pinRadius * 0.6, color); pin(ctx, b, st.pinRadius * 0.6, color); }
  ctx.restore();
}

/** Draw every joint in a list (or array). */
export function drawJoints(ctx, camera, joints, s) {
  for (const j of joints.joints ?? joints) drawJoint(ctx, camera, j, s);
}
