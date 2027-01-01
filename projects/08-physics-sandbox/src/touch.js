// Polish 20.1: touch gesture recognition and mobile layout.
// Feed pointer events (id, x, y, time in ms); get tap / long-press / drag / pinch / two-finger-pan gestures.
const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);

/** Create a recognizer. opts: { tapMs, longPressMs, slop } */
export function createTouch(opts = {}) {
  return {
    tapMs: opts.tapMs ?? 250, longPressMs: opts.longPressMs ?? 500, slop: opts.slop ?? 8,
    pointers: new Map(), mode: 'idle', startT: 0, start: null, last: null, pinchDist: 0, pinchMid: null, longFired: false,
  };
}

const mid = (a, b) => ({ x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 });

/** Pointer down. Returns a list of gesture events. */
export function pointerDown(t, id, x, y, time) {
  t.pointers.set(id, { x, y });
  const out = [];
  if (t.pointers.size === 1) {
    t.mode = 'press'; t.startT = time; t.start = { x, y }; t.last = { x, y }; t.longFired = false;
  } else if (t.pointers.size === 2) {
    const [a, b] = [...t.pointers.values()];
    t.mode = 'pinch'; t.pinchDist = dist(a, b); t.pinchMid = mid(a, b);
    out.push({ type: 'pinchstart' });
  }
  return out;
}

/** Pointer move. Returns events: drag {dx,dy,x,y}, pinch {scale,cx,cy}, pan {dx,dy}. */
export function pointerMove(t, id, x, y, time) {
  if (!t.pointers.has(id)) return [];
  t.pointers.set(id, { x, y });
  const out = [];
  if (t.mode === 'press') {
    if (dist(t.start, { x, y }) > t.slop) t.mode = 'drag';
    else return out;
  }
  if (t.mode === 'drag') {
    out.push({ type: 'drag', dx: x - t.last.x, dy: y - t.last.y, x, y });
    t.last = { x, y };
  } else if (t.mode === 'pinch' && t.pointers.size >= 2) {
    const [a, b] = [...t.pointers.values()];
    const d = dist(a, b), m = mid(a, b);
    if (t.pinchDist > 0) out.push({ type: 'pinch', scale: d / t.pinchDist, cx: m.x, cy: m.y });
    out.push({ type: 'pan', dx: m.x - t.pinchMid.x, dy: m.y - t.pinchMid.y });
    t.pinchDist = d; t.pinchMid = m;
  }
  return out;
}

/** Poll for a long press while a finger rests (call from a timer). */
export function pollLongPress(t, time) {
  if (t.mode === 'press' && !t.longFired && time - t.startT >= t.longPressMs) {
    t.longFired = true;
    return [{ type: 'longpress', x: t.start.x, y: t.start.y }];
  }
  return [];
}

/** Pointer up. Emits tap for a short still press, dragend after a drag. */
export function pointerUp(t, id, time) {
  const p = t.pointers.get(id);
  t.pointers.delete(id);
  const out = [];
  if (t.mode === 'press' && t.pointers.size === 0 && !t.longFired && time - t.startT <= t.tapMs) {
    out.push({ type: 'tap', x: p.x, y: p.y });
  } else if (t.mode === 'drag' && t.pointers.size === 0) {
    out.push({ type: 'dragend', x: p.x, y: p.y });
  }
  if (t.mode === 'pinch' && t.pointers.size < 2) out.push({ type: 'pinchend' });
  if (t.pointers.size === 0) t.mode = 'idle';
  else if (t.mode === 'pinch') { t.mode = 'idle'; } // remaining finger must lift before a new gesture
  return out;
}

/** Apply a pinch event to a Camera (zoom about the screen point, keeping it fixed). */
export function applyPinch(cam, ev) {
  const before = cam.screenToWorld({ x: ev.cx, y: ev.cy });
  cam.zoom = Math.min(cam.maxZoom, Math.max(cam.minZoom, cam.zoom * ev.scale));
  const after = cam.screenToWorld({ x: ev.cx, y: ev.cy });
  cam.center.x += before.x - after.x; cam.center.y += before.y - after.y;
}

/** Apply a pan event (screen pixels) to a Camera. */
export function applyPan(cam, ev) {
  cam.center.x -= ev.dx / cam.zoom; cam.center.y += ev.dy / cam.zoom;
}

/** Mobile layout: portrait puts the toolbar at the bottom, landscape at the side; targets >= 44px. */
export function mobileLayout(width, height, opts = {}) {
  const target = Math.max(44, opts.minTarget ?? 44);
  const portrait = height >= width;
  const bar = Math.max(target + 12, Math.round((portrait ? height : width) * 0.1));
  const toolbar = portrait ? { x: 0, y: height - bar, w: width, h: bar, side: 'bottom' } : { x: width - bar, y: 0, w: bar, h: height, side: 'right' };
  const canvas = portrait ? { x: 0, y: 0, w: width, h: height - bar } : { x: 0, y: 0, w: width - bar, h: height };
  const span = portrait ? width : height;
  const buttons = Math.max(1, Math.floor(span / (target + 8)));
  return { portrait, toolbar, canvas, target, buttons };
}
