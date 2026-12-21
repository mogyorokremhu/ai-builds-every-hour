// Touch controls for phones: a multi-touch pad that tracks each pointer separately, lets a finger
// slide from key to key, and offers a compact "gamepad" layout (d-pad + two action buttons)
// next to the full 4x4 hex keypad. Pure logic: DOM events are passed in as plain objects.

export const HEX_LAYOUT = Object.freeze([
  [0x1, 0x2, 0x3, 0xc],
  [0x4, 0x5, 0x6, 0xd],
  [0x7, 0x8, 0x9, 0xe],
  [0xa, 0x0, 0xb, 0xf],
]);

/** Gamepad layout: CHIP-8 games conventionally use 2/4/6/8 as a d-pad and 5 (or A) as fire. */
export const GAMEPAD_LAYOUT = Object.freeze({
  up: 0x2, left: 0x4, right: 0x6, down: 0x8, a: 0x5, b: 0xa,
});

/** Cell rectangles for the hex layout inside a width x height box: [{key, x, y, w, h}]. */
export function hexCells(width, height, gap = 0) {
  if (!(width > 0 && height > 0)) throw new RangeError('size must be positive');
  const cw = width / 4, ch = height / 4, cells = [];
  HEX_LAYOUT.forEach((row, r) => row.forEach((key, c) => {
    cells.push({ key, x: c * cw + gap / 2, y: r * ch + gap / 2, w: cw - gap, h: ch - gap });
  }));
  return cells;
}

/** Cell rectangles for the gamepad layout: d-pad on the left 60%, A/B on the right 40%. */
export function gamepadCells(width, height) {
  if (!(width > 0 && height > 0)) throw new RangeError('size must be positive');
  const pad = width * 0.6, t = Math.min(pad / 3, height / 3);
  const ox = (pad - 3 * t) / 2, oy = (height - 3 * t) / 2;
  const cell = (key, col, row) => ({ key, x: ox + col * t, y: oy + row * t, w: t, h: t });
  const d = GAMEPAD_LAYOUT, bw = (width - pad) / 2;
  return [
    cell(d.up, 1, 0), cell(d.left, 0, 1), cell(d.right, 2, 1), cell(d.down, 1, 2),
    { key: d.b, x: pad, y: height * 0.45, w: bw, h: height * 0.4 },
    { key: d.a, x: pad + bw, y: height * 0.15, w: bw, h: height * 0.4 },
  ];
}

/** The key whose cell contains (x, y), or -1. */
export function hitTest(cells, x, y) {
  for (const c of cells) if (x >= c.x && x < c.x + c.w && y >= c.y && y < c.y + c.h) return c.key;
  return -1;
}

export class TouchPad {
  /** @param keypad object with press(k)/release(k); @param cells layout cells in pad coordinates */
  constructor(keypad, cells) {
    this.keypad = keypad;
    this.cells = cells;
    this.pointers = new Map(); // pointerId -> key
    this.vibrate = null;       // optional (ms) => void haptic callback
  }

  setCells(cells) { this.releaseAll(); this.cells = cells; }

  #holders(key) { let n = 0; for (const k of this.pointers.values()) if (k === key) n++; return n; }

  #set(id, key) {
    const prev = this.pointers.get(id);
    if (prev === key) return;
    if (prev !== undefined && prev >= 0) {
      this.pointers.delete(id);
      if (this.#holders(prev) === 0) this.keypad.release(prev);
    }
    if (key >= 0) {
      this.pointers.set(id, key);
      this.keypad.press(key);
      if (this.vibrate) this.vibrate(8);
    } else this.pointers.delete(id);
  }

  down(id, x, y) { this.#set(id, hitTest(this.cells, x, y)); }
  move(id, x, y) { if (this.pointers.has(id)) this.#set(id, hitTest(this.cells, x, y)); }
  up(id) { this.#set(id, -1); }

  releaseAll() {
    const keys = new Set(this.pointers.values());
    this.pointers.clear();
    for (const k of keys) this.keypad.release(k);
  }

  get activeKeys() { return [...new Set(this.pointers.values())].sort((a, b) => a - b); }
}

/** Wire a TouchPad to a DOM element using pointer events (multi-touch aware). */
export function attachTouchPad(el, pad) {
  const pos = (e) => { const r = el.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  el.style.touchAction = 'none';
  el.addEventListener('pointerdown', (e) => { e.preventDefault(); el.setPointerCapture?.(e.pointerId); pad.down(e.pointerId, ...pos(e)); });
  el.addEventListener('pointermove', (e) => pad.move(e.pointerId, ...pos(e)));
  for (const t of ['pointerup', 'pointercancel']) el.addEventListener(t, (e) => pad.up(e.pointerId));
  return () => pad.releaseAll();
}
