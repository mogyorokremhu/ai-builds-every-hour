// Keyboard shortcuts + focus handling. Pure keymap/focus model (testable in Node) plus a small DOM mounter.
export const SHORTCUTS = [
  { key: '1', action: 'panel:route', label: 'Show Route panel' },
  { key: '2', action: 'panel:trade', label: 'Show Trade panel' },
  { key: '3', action: 'panel:ship', label: 'Show Ship panel' },
  { key: '4', action: 'panel:factions', label: 'Show Factions panel' },
  { key: '5', action: 'panel:journal', label: 'Show Journal panel' },
  { key: '6', action: 'panel:achievements', label: 'Show Achievements panel' },
  { key: 'm', action: 'focus:map', label: 'Focus the galaxy map' },
  { key: 'u', action: 'sound:toggle', label: 'Toggle sound on/off' },
  { key: 'r', action: 'layout:reset', label: 'Reset panel layout' },
  { key: '.', alt: true, action: 'focus:next-panel', label: 'Focus next panel' },
  { key: ',', alt: true, action: 'focus:prev-panel', label: 'Focus previous panel' },
];

const TYPING = new Set(['INPUT', 'TEXTAREA', 'SELECT']);

/** True when keystrokes belong to a text field (or an editable element) and must not trigger shortcuts. */
export function isTypingTarget(el) {
  if (!el) return false;
  return TYPING.has(el.tagName) || el.isContentEditable === true;
}

/** Map a keyboard event-like object to an action id, or null. Ctrl/Meta combos are never captured. */
export function resolveShortcut(ev, shortcuts = SHORTCUTS) {
  if (!ev || ev.ctrlKey || ev.metaKey) return null;
  if (isTypingTarget(ev.target)) return null;
  const key = ev.key?.length === 1 ? ev.key.toLowerCase() : ev.key;
  for (const s of shortcuts) {
    if (s.key.toLowerCase() !== String(key).toLowerCase()) continue;
    if (!!s.alt !== !!ev.altKey) continue;
    if (s.shift !== undefined && !!s.shift !== !!ev.shiftKey) continue;
    return s.action;
  }
  return null;
}

/** Next index in a ring of n items, wrapping both ways; -1 start means "none focused yet". */
export function cycleIndex(current, n, dir = 1) {
  if (n <= 0) return -1;
  if (current < 0 || current >= n) return dir >= 0 ? 0 : n - 1;
  return (current + dir + n) % n;
}

/** Tab trapping for modal dialogs: given the focusable list and active index, where should Tab go? */
export function trapTab(focusables, activeIndex, shift) {
  if (!focusables.length) return -1;
  return cycleIndex(activeIndex, focusables.length, shift ? -1 : 1);
}

/** Human-readable table of shortcuts, for the help overlay. */
export function describeShortcuts(shortcuts = SHORTCUTS) {
  const seen = new Set();
  const rows = [];
  for (const s of shortcuts) {
    if (seen.has(s.action + s.key)) continue;
    seen.add(s.action + s.key);
    if (s.key === 'Tab') continue;
    rows.push({ keys: (s.alt ? 'Alt+' : '') + (s.key.length === 1 ? s.key.toUpperCase() : s.key), label: s.label });
  }
  return rows;
}

export const SHORTCUT_HELP = { id: 'keys', title: 'Keyboard shortcuts', body: describeShortcuts().map((r) => `${r.keys}: ${r.label}`).join(' · ') };

/** Wire shortcuts. `layoutCtl` is the object returned by mountLayout. Returns { run } for tests/other UI. */
export function mountShortcuts(doc, layoutCtl, setActiveTab, PANELS) {
  const ids = PANELS.map((p) => p.id);
  const focusPanel = (id) => {
    const el = doc.getElementById(id);
    if (!el || el.hidden) return false;
    if (!el.hasAttribute('tabindex')) el.setAttribute('tabindex', '-1');
    el.focus();
    return true;
  };
  const showPanel = (id) => {
    const layout = layoutCtl.layout;
    if (layout.dock[id] === 'hidden') layout.dock[id] = 'right';
    else if (layout.dock[id] === 'bottom') layout.active.bottom = id;
    layoutCtl.apply(true);
    focusPanel(id);
  };
  const run = (action) => {
    if (!action) return false;
    if (action.startsWith('panel:')) { showPanel(action.slice(6)); return true; }
    if (action === 'focus:map') { doc.getElementById('map')?.focus(); return true; }
    if (action === 'sound:toggle') { doc.getElementById('mute')?.click(); return true; }
    if (action === 'layout:reset') { layoutCtl.reset(); return true; }
    if (action === 'focus:next-panel' || action === 'focus:prev-panel') {
      const visible = ids.filter((id) => { const e = doc.getElementById(id); return e && !e.hidden; });
      const cur = visible.findIndex((id) => doc.getElementById(id).contains(doc.activeElement));
      const next = visible[cycleIndex(cur, visible.length, action === 'focus:next-panel' ? 1 : -1)];
      return next ? focusPanel(next) : false;
    }
    return false;
  };
  doc.getElementById('map')?.setAttribute('tabindex', '0');
  doc.addEventListener('keydown', (e) => {
    const help = doc.getElementById('help');
    if (help && !help.hidden) {
      if (e.key === 'Tab') {
        const f = [...help.querySelectorAll('button, input')];
        const i = trapTab(f, f.indexOf(doc.activeElement), e.shiftKey);
        if (i >= 0) { e.preventDefault(); f[i].focus(); }
      }
      return;
    }
    const action = resolveShortcut(e);
    if (action && run(action)) e.preventDefault();
  });
  return { run };
}
