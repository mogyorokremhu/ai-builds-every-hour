// Body colors by type and sleeping state (8.3).
import { drawBody } from './draw_shapes.js';

export const PALETTE = {
  static: { fill: '#8d99ae', stroke: '#2b2d42' },
  dynamic: { fill: '#4a90d9', stroke: '#1d3557' },
  kinematic: { fill: '#e9c46a', stroke: '#6b5b1f' },
};

/** Parse #rrggbb into [r,g,b]. */
export function parseHex(hex) {
  const m = /^#([0-9a-f]{6})$/i.exec(hex);
  if (!m) throw new TypeError(`bad color ${hex}`);
  const n = parseInt(m[1], 16);
  return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
}

export function toHex([r, g, b]) {
  return '#' + [r, g, b].map((c) => Math.round(Math.max(0, Math.min(255, c))).toString(16).padStart(2, '0')).join('');
}

/** Blend color a toward b by t (0..1). */
export function mix(a, b, t) {
  const pa = parseHex(a), pb = parseHex(b);
  return toHex(pa.map((c, i) => c + (pb[i] - c) * t));
}

/** Style for a body: palette by type; sleeping bodies are washed toward grey and dimmed. */
export function bodyStyle(body, palette = PALETTE) {
  const base = palette[body.type] ?? palette.dynamic;
  if (body.awake === false) {
    return { fill: mix(base.fill, '#999999', 0.6), stroke: mix(base.stroke, '#999999', 0.4), alpha: 0.7 };
  }
  return { fill: base.fill, stroke: base.stroke, alpha: 1 };
}

/** Draw a body using type/sleep colors; `override` wins over the computed style. */
export function drawColoredBody(ctx, camera, body, override = {}) {
  drawBody(ctx, camera, body, { ...bodyStyle(body), ...override });
}
