// Responsive layout + panel docking. Pure model (testable in Node) plus a small DOM mounter.
export const PANELS = [
  { id: 'route', title: 'Route' },
  { id: 'trade', title: 'Trade' },
  { id: 'ship', title: 'Ship' },
  { id: 'factions', title: 'Factions' },
  { id: 'journal', title: 'Journal' },
  { id: 'achievements', title: 'Achievements' },
];
export const DOCKS = ['left', 'right', 'bottom', 'hidden'];
export const LAYOUT_KEY = 'starhaven.layout.v1';

/** 'phone' < 700px, 'tablet' < 1100px, otherwise 'desktop'. */
export function breakpoint(width) {
  return width < 700 ? 'phone' : width < 1100 ? 'tablet' : 'desktop';
}

/** Default dock for each panel per breakpoint. Phones put everything in the bottom dock. */
export function defaultLayout(bp = 'desktop') {
  const dock = bp === 'phone'
    ? { route: 'bottom', trade: 'bottom', ship: 'bottom', factions: 'bottom', journal: 'bottom', achievements: 'bottom' }
    : bp === 'tablet'
      ? { route: 'left', trade: 'right', ship: 'right', factions: 'bottom', journal: 'bottom', achievements: 'hidden' }
      : { route: 'left', trade: 'right', ship: 'right', factions: 'left', journal: 'bottom', achievements: 'bottom' };
  return { v: 1, dock, collapsed: {}, active: { bottom: 'trade' } };
}

/** Repair arbitrary (possibly old or hand-edited) data into a valid layout. */
export function normalizeLayout(raw, bp = 'desktop') {
  const base = defaultLayout(bp);
  if (!raw || typeof raw !== 'object') return base;
  const out = { v: 1, dock: { ...base.dock }, collapsed: {}, active: { ...base.active } };
  for (const p of PANELS) {
    const d = raw.dock?.[p.id];
    if (DOCKS.includes(d)) out.dock[p.id] = d;
    if (raw.collapsed?.[p.id] === true) out.collapsed[p.id] = true;
  }
  const a = raw.active?.bottom;
  if (PANELS.some((p) => p.id === a)) out.active.bottom = a;
  return fixActive(out);
}

/** Panels in a dock, in catalogue order. */
export function panelsIn(layout, dock) {
  return PANELS.filter((p) => layout.dock[p.id] === dock).map((p) => p.id);
}

/** The bottom dock shows one tab at a time; make sure the active tab lives there. */
export function fixActive(layout) {
  const inBottom = panelsIn(layout, 'bottom');
  if (!inBottom.includes(layout.active.bottom)) layout.active.bottom = inBottom[0] ?? null;
  return layout;
}

export function movePanel(layout, id, dock) {
  if (!PANELS.some((p) => p.id === id) || !DOCKS.includes(dock)) return layout;
  const next = { ...layout, dock: { ...layout.dock, [id]: dock }, active: { ...layout.active } };
  if (dock === 'bottom') next.active.bottom = id;
  return fixActive(next);
}

export function nextDock(dock) {
  return DOCKS[(DOCKS.indexOf(dock) + 1) % DOCKS.length];
}

export function toggleCollapsed(layout, id) {
  const collapsed = { ...layout.collapsed };
  if (collapsed[id]) delete collapsed[id]; else collapsed[id] = true;
  return { ...layout, collapsed };
}

export function setActiveTab(layout, id) {
  return layout.dock[id] === 'bottom' ? { ...layout, active: { ...layout.active, bottom: id } } : layout;
}

/** Everything the DOM mounter needs: per-panel visibility, collapse flag, and the dock it lives in. */
export function layoutView(layout, bp) {
  return PANELS.map((p) => {
    const dock = layout.dock[p.id];
    const tabbed = dock === 'bottom';
    const visible = dock !== 'hidden' && (!tabbed || layout.active.bottom === p.id);
    return { id: p.id, title: p.title, dock, visible, collapsed: !!layout.collapsed[p.id] && !tabbed, tabbed, bp };
  });
}

export function loadLayout(storage, bp) {
  try { return normalizeLayout(JSON.parse(storage.getItem(LAYOUT_KEY)), bp); } catch { return defaultLayout(bp); }
}
export function saveLayout(storage, layout) {
  try { storage.setItem(LAYOUT_KEY, JSON.stringify(layout)); } catch { /* storage unavailable */ }
}

/** Move the existing panel <section> elements into dock containers and add a header to each. */
export function mountLayout(doc, win, storage) {
  let bp = breakpoint(win.innerWidth);
  let layout = loadLayout(storage, bp);
  const docks = Object.fromEntries(['left', 'right', 'bottom'].map((d) => [d, doc.getElementById(`dock-${d}`)]));
  const tabs = doc.getElementById('dock-tabs');
  const pool = doc.getElementById('pool');
  const els = Object.fromEntries(PANELS.map((p) => [p.id, doc.getElementById(p.id)]));
  const bars = {};
  for (const p of PANELS) {
    const bar = doc.createElement('div');
    bar.className = 'pbar';
    bar.innerHTML = `<b>${p.title}</b><button type="button" data-act="fold" aria-label="Collapse ${p.title}" title="Collapse">–</button><button type="button" data-act="dock" aria-label="Move ${p.title} to the next dock" title="Move to next dock">⇄</button>`;
    bar.addEventListener('click', (e) => {
      const act = e.target?.dataset?.act;
      if (act === 'fold') layout = toggleCollapsed(layout, p.id);
      else if (act === 'dock') layout = movePanel(layout, p.id, nextDock(layout.dock[p.id]));
      else return;
      apply(true);
    });
    els[p.id].prepend(bar); bars[p.id] = bar;
  }
  function apply(persist) {
    const view = layoutView(layout, bp);
    for (const v of view) {
      const el = els[v.id];
      (v.dock === 'hidden' ? pool : docks[v.dock]).appendChild(el);
      el.hidden = !v.visible;
      el.classList.toggle('folded', v.collapsed);
      bars[v.id].querySelector('[data-act=fold]').hidden = v.tabbed;
    }
    for (const [d, node] of Object.entries(docks)) node.hidden = panelsIn(layout, d).length === 0;
    tabs.hidden = panelsIn(layout, 'bottom').length < 2;
    tabs.innerHTML = panelsIn(layout, 'bottom').map((id) => `<button type="button" role="tab" data-tab="${id}" aria-selected="${layout.active.bottom === id}">${PANELS.find((p) => p.id === id).title}</button>`).join('');
    doc.body.dataset.bp = bp;
    if (persist) saveLayout(storage, layout);
  }
  tabs.addEventListener('click', (e) => { const t = e.target?.dataset?.tab; if (t) { layout = setActiveTab(layout, t); apply(true); } });
  win.addEventListener('resize', () => {
    const nb = breakpoint(win.innerWidth);
    if (nb !== bp) { bp = nb; layout = loadLayout(storage, bp); apply(false); }
  });
  apply(false);
  return { get layout() { return layout; }, apply, reset() { layout = defaultLayout(bp); apply(true); } };
}
