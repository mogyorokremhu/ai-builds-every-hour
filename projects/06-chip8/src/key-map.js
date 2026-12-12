// Keyboard mapping: the classic CHIP-8 hex keypad laid out on the left of a QWERTY keyboard.
//   1 2 3 C        1 2 3 4
//   4 5 6 D   <=   Q W E R
//   7 8 9 E        A S D F
//   A 0 B F        Z X C V
export const KEYPAD_LAYOUT = [
  [0x1, 0x2, 0x3, 0xc],
  [0x4, 0x5, 0x6, 0xd],
  [0x7, 0x8, 0x9, 0xe],
  [0xa, 0x0, 0xb, 0xf],
];

export const QWERTY_KEYS = ['1234', 'qwer', 'asdf', 'zxcv'];

export const DEFAULT_KEY_MAP = (() => {
  const map = {};
  QWERTY_KEYS.forEach((row, r) => [...row].forEach((ch, c) => { map[ch] = KEYPAD_LAYOUT[r][c]; }));
  return map;
})();

/** Hex key for a KeyboardEvent.key value, or -1. Case-insensitive. */
export function keyForChar(ch, map = DEFAULT_KEY_MAP) {
  const k = map[String(ch).toLowerCase()];
  return k === undefined ? -1 : k;
}

/** Keyboard glue: attach to anything with addEventListener (window) and a Keypad. Returns a detach function. */
export function bindKeyboard(target, keypad, map = DEFAULT_KEY_MAP) {
  const down = (e) => { const k = keyForChar(e.key, map); if (k >= 0) { keypad.press(k); e.preventDefault?.(); } };
  const up = (e) => { const k = keyForChar(e.key, map); if (k >= 0) { keypad.release(k); e.preventDefault?.(); } };
  target.addEventListener('keydown', down);
  target.addEventListener('keyup', up);
  return () => { target.removeEventListener('keydown', down); target.removeEventListener('keyup', up); };
}

/** The 16 on-screen buttons in layout order: [{key, label, qwerty}]. */
export function onScreenKeypad() {
  const out = [];
  KEYPAD_LAYOUT.forEach((row, r) => row.forEach((key, c) => out.push({ key, label: key.toString(16).toUpperCase(), qwerty: QWERTY_KEYS[r][c].toUpperCase() })));
  return out;
}
