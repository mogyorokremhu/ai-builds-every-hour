// Grid and axes backdrop: adaptive grid spacing, minor/major lines, and x/y axes.

/** Pick a "nice" world spacing (1, 2 or 5 x 10^k) so grid lines stay >= minPixels apart. */
export function niceSpacing(zoom, minPixels = 20) {
  const raw = minPixels / zoom;
  const pow = Math.pow(10, Math.floor(Math.log10(raw)));
  for (const m of [1, 2, 5, 10]) if (m * pow >= raw) return m * pow;
  return 10 * pow;
}

/** Grid line positions between lo and hi (world units); each has `major` when a multiple of 5*step. */
export function gridLines(lo, hi, step) {
  const out = [];
  const first = Math.ceil(lo / step - 1e-9);
  const last = Math.floor(hi / step + 1e-9);
  for (let i = first; i <= last; i++) {
    out.push({ value: i * step, major: i % 5 === 0 });
  }
  return out;
}

/** Draw grid + axes for `camera` on a 2D context. Returns the spacing used. */
export function drawGrid(ctx, camera, opts = {}) {
  const { minor = '#2a2f3a', major = '#3d4452', axis = '#8a93a6', showAxes = true } = opts;
  const step = niceSpacing(camera.zoom, opts.minPixels ?? 20);
  const b = camera.visibleBounds();
  const x0 = b.min?.x ?? b.minX ?? b.x0;
  const x1 = b.max?.x ?? b.maxX ?? b.x1;
  const y0 = b.min?.y ?? b.minY ?? b.y0;
  const y1 = b.max?.y ?? b.maxY ?? b.y1;
  const line = (a, c, color) => {
    ctx.strokeStyle = color;
    ctx.beginPath();
    ctx.moveTo(a.x, a.y);
    ctx.lineTo(c.x, c.y);
    ctx.stroke();
  };
  ctx.lineWidth = 1;
  for (const { value, major: m } of gridLines(x0, x1, step)) {
    if (value === 0 && showAxes) continue;
    line(camera.worldToScreen({ x: value, y: y0 }), camera.worldToScreen({ x: value, y: y1 }), m ? major : minor);
  }
  for (const { value, major: m } of gridLines(y0, y1, step)) {
    if (value === 0 && showAxes) continue;
    line(camera.worldToScreen({ x: x0, y: value }), camera.worldToScreen({ x: x1, y: value }), m ? major : minor);
  }
  if (showAxes) {
    ctx.lineWidth = 2;
    if (x0 <= 0 && x1 >= 0) line(camera.worldToScreen({ x: 0, y: y0 }), camera.worldToScreen({ x: 0, y: y1 }), axis);
    if (y0 <= 0 && y1 >= 0) line(camera.worldToScreen({ x: x0, y: 0 }), camera.worldToScreen({ x: x1, y: 0 }), axis);
    ctx.lineWidth = 1;
  }
  return step;
}
