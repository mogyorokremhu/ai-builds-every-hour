// Editor snapping 12.7: grid snapping and alignment guides against other bodies' bounds.
// Bounds are { min: {x,y}, max: {x,y} } in world space.

/** Snap a scalar to the nearest multiple of `step` (step <= 0 disables snapping). */
export function snapValue(v, step) {
  if (!(step > 0)) return v;
  const r = Math.round(v / step) * step;
  return Object.is(r, -0) ? 0 : r;
}

/** Snap a point to the grid. */
export function snapPoint(p, step) {
  return { x: snapValue(p.x, step), y: snapValue(p.y, step) };
}

/** Snap a rotation angle (radians) to multiples of `stepDeg` degrees. */
export function snapAngle(a, stepDeg) {
  if (!(stepDeg > 0)) return a;
  const s = (stepDeg * Math.PI) / 180;
  return Math.round(a / s) * s;
}

/** The three alignment lines (min, centre, max) of bounds on one axis. */
function lines(b, axis) {
  const lo = b.min[axis], hi = b.max[axis];
  return [
    { kind: 'min', value: lo },
    { kind: 'center', value: (lo + hi) / 2 },
    { kind: 'max', value: hi },
  ];
}

/** Best alignment on one axis: smallest |delta| within threshold, or null. */
function bestOnAxis(moving, others, axis, threshold) {
  let best = null;
  const mine = lines(moving, axis);
  for (let i = 0; i < others.length; i++) {
    const theirs = lines(others[i], axis);
    for (const m of mine) {
      for (const t of theirs) {
        const delta = t.value - m.value;
        if (Math.abs(delta) <= threshold && (!best || Math.abs(delta) < Math.abs(best.delta) - 1e-12)) {
          best = { delta, value: t.value, mine: m.kind, theirs: t.kind, other: i };
        }
      }
    }
  }
  return best;
}

/**
 * Compute alignment snapping for a moving bounds against others.
 * Returns { dx, dy, guides } where (dx, dy) is the extra offset to apply and guides lists the
 * lines to draw: { axis: 'x'|'y', value, from, to } spanning both aligned bodies.
 */
export function alignmentGuides(moving, others, threshold = 0.1) {
  const bx = bestOnAxis(moving, others, 'x', threshold);
  const by = bestOnAxis(moving, others, 'y', threshold);
  const dx = bx ? bx.delta : 0, dy = by ? by.delta : 0;
  const m = {
    min: { x: moving.min.x + dx, y: moving.min.y + dy },
    max: { x: moving.max.x + dx, y: moving.max.y + dy },
  };
  const guides = [];
  if (bx) {
    const o = others[bx.other];
    guides.push({ axis: 'x', value: bx.value, from: Math.min(m.min.y, o.min.y), to: Math.max(m.max.y, o.max.y) });
  }
  if (by) {
    const o = others[by.other];
    guides.push({ axis: 'y', value: by.value, from: Math.min(m.min.x, o.min.x), to: Math.max(m.max.x, o.max.x) });
  }
  return { dx, dy, guides };
}

/**
 * Combined snapper: grid snap the proposed bounds origin first (via bounds min corner),
 * then let alignment guides override on an axis when one is close enough.
 */
export function snapMove(moving, others, { grid = 0, threshold = 0.1 } = {}) {
  let gx = 0, gy = 0;
  if (grid > 0) {
    gx = snapValue(moving.min.x, grid) - moving.min.x;
    gy = snapValue(moving.min.y, grid) - moving.min.y;
  }
  const shifted = {
    min: { x: moving.min.x + gx, y: moving.min.y + gy },
    max: { x: moving.max.x + gx, y: moving.max.y + gy },
  };
  const a = alignmentGuides(moving, others, threshold);
  const ax = a.guides.some((g) => g.axis === 'x'), ay = a.guides.some((g) => g.axis === 'y');
  const dx = ax ? a.dx : gx, dy = ay ? a.dy : gy;
  const final = alignmentGuides(shifted, others, 0); // for reporting only (exact matches)
  return { dx, dy, guides: a.guides, gridApplied: { x: !ax && grid > 0, y: !ay && grid > 0 }, exact: final.guides.length };
}
