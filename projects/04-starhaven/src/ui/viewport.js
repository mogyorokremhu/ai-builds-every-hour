// Pure pan/zoom maths for the galaxy map (no DOM, so it can be unit-tested).
export const MIN_ZOOM = 0.4;
export const MAX_ZOOM = 6;

/** New view: scale + offset (screen px of world origin). */
export function makeView(scale = 1, ox = 0, oy = 0) {
  return { scale, ox, oy };
}

export const worldToScreen = (v, x, y) => ({ x: x * v.scale + v.ox, y: y * v.scale + v.oy });
export const screenToWorld = (v, x, y) => ({ x: (x - v.ox) / v.scale, y: (y - v.oy) / v.scale });

/** Zoom by `factor` keeping the world point under screen (sx, sy) fixed. */
export function zoomAt(v, factor, sx, sy) {
  const scale = Math.min(MAX_ZOOM, Math.max(MIN_ZOOM, v.scale * factor));
  const w = screenToWorld(v, sx, sy);
  return { scale, ox: sx - w.x * scale, oy: sy - w.y * scale };
}

export function pan(v, dx, dy) {
  return { ...v, ox: v.ox + dx, oy: v.oy + dy };
}

/** View that fits a world of width x height inside a canvas with a margin. */
export function fitView(worldW, worldH, canvasW, canvasH, margin = 20) {
  const scale = Math.min((canvasW - 2 * margin) / worldW, (canvasH - 2 * margin) / worldH);
  return { scale, ox: (canvasW - worldW * scale) / 2, oy: (canvasH - worldH * scale) / 2 };
}

/** Nearest system within `radius` screen pixels of (sx, sy), or null. */
export function hitTest(view, systems, sx, sy, radius = 12) {
  let best = null, bestD = radius;
  for (const s of systems) {
    const p = worldToScreen(view, s.x, s.y);
    const d = Math.hypot(p.x - sx, p.y - sy);
    if (d <= bestD) { best = s; bestD = d; }
  }
  return best;
}
