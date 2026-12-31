// Body inspector (17.4): a read-only snapshot of one body's state, as text rows and a canvas panel.
import { worldCenter, kineticEnergy } from './body.js';

const f = (n, d = 2) => (Math.abs(n) < 5e-10 ? 0 : n).toFixed(d);

/** Rotation angle in radians from a transform's sin/cos pair. */
export const bodyAngle = (b) => Math.atan2(b.xf.q.s, b.xf.q.c);

/** Plain-object snapshot of everything worth showing about a body. */
export function inspectBody(b) {
  const c = worldCenter(b);
  return {
    uid: b.uid, id: b.id, type: b.type,
    position: { x: b.xf.p.x, y: b.xf.p.y },
    center: c,
    angleDeg: (bodyAngle(b) * 180) / Math.PI,
    velocity: { x: b.v.x, y: b.v.y },
    speed: Math.hypot(b.v.x, b.v.y),
    angularVelocity: b.w,
    mass: b.mass, inertia: b.inertia,
    kinetic: kineticEnergy(b),
    shapeCount: b.shapes.length,
    shapes: b.shapes.map(({ shape, density }) => ({ kind: shape.type ?? shape.kind ?? 'shape', density })),
    damping: { linear: b.linearDamping, angular: b.angularDamping },
    gravityScale: b.gravityScale, fixedRotation: b.fixedRotation,
    asleep: b.awake === false,
  };
}

/** Label/value rows for the panel. */
export function inspectorRows(b) {
  const s = inspectBody(b);
  return [
    ['body', `#${s.uid} (${s.type})`],
    ['position', `${f(s.position.x)}, ${f(s.position.y)}`],
    ['angle', `${f(s.angleDeg, 1)}°`],
    ['velocity', `${f(s.velocity.x)}, ${f(s.velocity.y)}  |v|=${f(s.speed)}`],
    ['spin', `${f(s.angularVelocity)} rad/s`],
    ['mass', s.type === 'dynamic' ? `${f(s.mass, 3)} (I=${f(s.inertia, 3)})` : 'infinite'],
    ['energy', `${f(s.kinetic)} J`],
    ['shapes', String(s.shapeCount)],
    ['damping', `lin ${f(s.damping.linear)} / ang ${f(s.damping.angular)}`],
    ['gravity', `×${f(s.gravityScale)}${s.fixedRotation ? ', fixed rotation' : ''}`],
    ['state', s.asleep ? 'asleep' : 'awake'],
  ];
}

/** Draw the rows as a translucent panel on a 2D canvas context. Returns the panel height. */
export function drawInspector(ctx, b, x = 8, y = 8, width = 220, lineH = 15) {
  const rows = inspectorRows(b);
  const h = rows.length * lineH + 10;
  ctx.save();
  ctx.fillStyle = 'rgba(15,18,28,0.82)'; ctx.fillRect(x, y, width, h);
  ctx.font = '11px monospace'; ctx.textBaseline = 'top';
  rows.forEach(([k, v], i) => {
    const ty = y + 5 + i * lineH;
    ctx.fillStyle = '#7f8aa8'; ctx.fillText(k, x + 6, ty);
    ctx.fillStyle = '#e8ecf5'; ctx.fillText(v, x + 66, ty);
  });
  ctx.restore();
  return h;
}
