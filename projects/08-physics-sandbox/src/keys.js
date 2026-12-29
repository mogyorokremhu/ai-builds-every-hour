// Interaction 9.6: keyboard shortcuts and help overlay.
// A small binding table maps key names to named actions; `dispatch` runs the handler,
// and `helpLines` renders the table as text rows for an overlay.

export const DEFAULT_BINDINGS = [
  { key: ' ', action: 'toggle', help: 'Pause / resume' },
  { key: '.', action: 'step', help: 'Step one frame (while paused)' },
  { key: '[', action: 'slower', help: 'Slower motion' },
  { key: ']', action: 'faster', help: 'Faster motion' },
  { key: '1', action: 'tool:drag', help: 'Drag tool' },
  { key: '2', action: 'tool:spawn', help: 'Spawn tool' },
  { key: '3', action: 'tool:throw', help: 'Throw tool' },
  { key: 'r', action: 'reset', help: 'Reset scene' },
  { key: 'h', action: 'help', help: 'Show / hide this help' },
  { key: '?', action: 'help', help: null },
];

export class KeyMap {
  /** bindings: array of {key, action, help}; handlers: { action: fn(arg) } */
  constructor(handlers = {}, bindings = DEFAULT_BINDINGS) {
    this.handlers = { ...handlers };
    this.bindings = bindings.map((b) => ({ ...b }));
    this.helpVisible = false;
    this.lastAction = null;
  }

  /** Rebind a key to an action, replacing any previous binding for that key. */
  bind(key, action, help = null) {
    const k = normalize(key);
    this.bindings = this.bindings.filter((b) => normalize(b.key) !== k);
    this.bindings.push({ key, action, help });
  }

  /** Handle a key press. Returns true if a binding matched. Action "tool:x" calls handlers.tool('x'). */
  dispatch(key) {
    const b = this.bindings.find((x) => normalize(x.key) === normalize(key));
    if (!b) return false;
    this.lastAction = b.action;
    if (b.action === 'help') {
      this.helpVisible = !this.helpVisible;
      return true;
    }
    const [name, arg] = b.action.split(':');
    const fn = this.handlers[name];
    if (fn) fn(arg);
    return true;
  }

  /** Text rows "key  description" for the overlay; hidden aliases (help === null) are skipped. */
  helpLines() {
    return this.bindings
      .filter((b) => b.help)
      .map((b) => `${label(b.key).padEnd(6)} ${b.help}`);
  }
}

function normalize(key) {
  return key.length === 1 ? key.toLowerCase() : key;
}

function label(key) {
  return key === ' ' ? 'Space' : key.toUpperCase();
}
