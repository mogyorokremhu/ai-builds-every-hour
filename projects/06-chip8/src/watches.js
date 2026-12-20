// Expression watches: named expressions re-evaluated after every stop and shown in the debugger panel.
import { parse, evaluateExpr, compileCondition, ExprError } from './debugger-expr.js';

const hex = (n, w) => (n < 0 ? '-' : '') + Math.abs(n).toString(16).toUpperCase().padStart(w, '0');

/** A list of watch expressions with change tracking. */
export class WatchList {
  constructor() {
    this.items = [];
    this.nextId = 1;
  }

  /** Add a watch; throws ExprError for bad syntax or unknown names. Returns its id. */
  add(text, { format = 'hex' } = {}) {
    compileCondition(text); // validates syntax and register names
    if (!['hex', 'dec', 'bin'].includes(format)) throw new ExprError(`unknown format '${format}'`);
    const id = this.nextId++;
    this.items.push({ id, text: text.trim(), ast: parse(text), format, last: null, changedAt: 0 });
    return id;
  }

  remove(id) {
    const n = this.items.length;
    this.items = this.items.filter((w) => w.id !== id);
    return this.items.length < n;
  }

  clear() { this.items = []; }

  /** Evaluate all watches. `tick` (e.g. cycle count) is recorded when a value changes. */
  evaluate(machine, tick = 0) {
    return this.items.map((w) => {
      let value = null;
      let error = null;
      try { value = evaluateExpr(w.ast, machine); } catch (e) { error = e.message; }
      const changed = error === null && w.last !== null && value !== w.last;
      const previous = w.last;
      if (error === null) {
        if (changed) w.changedAt = tick;
        w.last = value;
      }
      return { id: w.id, text: w.text, value, previous, changed, error, display: error ? `<${error}>` : formatValue(value, w.format) };
    });
  }
}

/** Format a number as hex ($1F), decimal or binary according to `format`. */
export function formatValue(v, format = 'hex') {
  if (format === 'dec') return String(v);
  if (format === 'bin') return '0b' + (v < 0 ? (v >>> 0) & 0xffff : v).toString(2);
  return '$' + hex(v, v > 0xff ? 4 : 2);
}

/** One line per watch: `#1 V0+1 = $06 (was $05) *`. */
export function formatWatches(rows) {
  if (!rows.length) return '(no watches)';
  return rows.map((r) => `#${r.id} ${r.text} = ${r.display}${r.changed ? ` (was ${r.previous}) *` : ''}`).join('\n');
}
