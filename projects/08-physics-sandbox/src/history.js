// Undo/redo command stack for the editor.
// A command is { label, redo(), undo(), mergeKey?, merge?(next) }.
import { applyEdit, revertEdit } from './property_panel.js';

export class History {
  constructor(limit = 100) {
    this.limit = limit;
    this.undoStack = [];
    this.redoStack = [];
    this.listeners = new Set();
    this._group = null;
  }

  onChange(fn) { this.listeners.add(fn); return () => this.listeners.delete(fn); }
  _emit() { for (const fn of this.listeners) fn(this); }

  get canUndo() { return this.undoStack.length > 0; }
  get canRedo() { return this.redoStack.length > 0; }
  get undoLabel() { return this.canUndo ? this.undoStack[this.undoStack.length - 1].label : null; }
  get redoLabel() { return this.canRedo ? this.redoStack[this.redoStack.length - 1].label : null; }

  /** Execute a command and record it. Consecutive commands with the same mergeKey collapse. */
  run(cmd) {
    cmd.redo();
    this._record(cmd);
    return cmd;
  }

  /** Record a command whose effect has already happened (e.g. a finished drag). */
  push(cmd) { this._record(cmd); return cmd; }

  _record(cmd) {
    if (this._group) { this._group.push(cmd); return; }
    this.redoStack.length = 0;
    const top = this.undoStack[this.undoStack.length - 1];
    if (top && cmd.mergeKey && top.mergeKey === cmd.mergeKey && typeof top.merge === 'function') {
      top.merge(cmd);
    } else {
      this.undoStack.push(cmd);
      if (this.undoStack.length > this.limit) this.undoStack.shift();
    }
    this._emit();
  }

  undo() {
    const cmd = this.undoStack.pop();
    if (!cmd) return false;
    cmd.undo();
    this.redoStack.push(cmd);
    this._emit();
    return true;
  }

  redo() {
    const cmd = this.redoStack.pop();
    if (!cmd) return false;
    cmd.redo();
    this.undoStack.push(cmd);
    this._emit();
    return true;
  }

  /** Group everything done inside fn into one undo step. */
  transaction(label, fn) {
    if (this._group) return fn();
    this._group = [];
    let result;
    try { result = fn(); } finally {
      const cmds = this._group;
      this._group = null;
      if (cmds.length) this._record(compose(label, cmds));
    }
    return result;
  }

  clear() { this.undoStack.length = 0; this.redoStack.length = 0; this._emit(); }
}

/** Combine commands (already executed in order) into a single one. */
export function compose(label, cmds) {
  return {
    label,
    redo() { for (const c of cmds) c.redo(); },
    undo() { for (let i = cmds.length - 1; i >= 0; i--) cmds[i].undo(); },
  };
}

/** Command for a property-panel edit. Slider drags on the same key/ids merge into one step. */
export function propertyCommand(world, ids, key, value) {
  let record = null;
  const cmd = {
    label: `Set ${key}`,
    mergeKey: `prop:${key}:${[...ids].sort().join(',')}`,
    value,
    redo() {
      const rec = applyEdit(world, ids, key, cmd.value);
      if (!record) record = rec; // keep the original old values across redo/merge
    },
    undo() { if (record) revertEdit(world, record); },
    merge(next) { cmd.value = next.value; applyEdit(world, ids, key, cmd.value); },
  };
  return cmd;
}

/** Command moving bodies by a delta (not applied until run/redo). */
export function moveCommand(world, ids, dx, dy, getBody) {
  const shift = (sx, sy) => {
    for (const id of ids) { const b = getBody(world, id); if (b) { b.xf.p.x += sx; b.xf.p.y += sy; } }
  };
  return { label: 'Move', redo() { shift(dx, dy); }, undo() { shift(-dx, -dy); } };
}
