// Tooltips + in-game help overlay. Pure content/search model (testable in Node) plus a small DOM mounter.
export const TOOLTIPS = {
  fuel: 'Fuel is spent on every jump. Refuel at stations that sell it; running dry strands you.',
  cargo: 'Cargo hold space. Each unit of any commodity takes one slot.',
  credits: 'Your money. Buy low, sell high; repairs, fuel and upgrades all cost credits.',
  hull: 'Hull integrity. At zero your ship is destroyed. Repair at a shipyard.',
  shields: 'Shields absorb damage first and recharge between combat rounds.',
  reputation: 'Standing with a faction. High reputation unlocks better prices and missions; low invites attacks.',
  mode: 'Route mode: fastest minimises days, safest avoids dangerous lanes, cheapest minimises fuel.',
  difficulty: 'Difficulty changes starting credits, prices spread and enemy strength.',
  sound: 'Toggle sound effects (shortcut: U). Your choice is remembered.',
  xp: 'Experience points earned from trades, missions and combat. Levels grant skill points.',
  achievements: 'Milestones derived from your game state; progress bars show how close you are.',
};

import { SHORTCUT_HELP } from './shortcuts.js';

export const HELP_SECTIONS = [
  { id: 'goal', title: 'Goal', body: 'Build a trading fortune across the galaxy. Buy goods where they are cheap, sell where they are scarce, and keep your ship alive.' },
  { id: 'map', title: 'The map', body: 'Drag to pan and use the wheel to zoom. Click a system to plan a route; hover for details.' },
  { id: 'trade', title: 'Trading', body: 'Open the Trade panel at a station. Prices drift with supply, demand, wars and news events.' },
  { id: 'travel', title: 'Travel', body: 'Jumps follow the lane graph and cost fuel and days. Encounters can happen on the way.' },
  { id: 'combat', title: 'Combat', body: 'Fights are turn based. Choose to attack, evade or flee; your ship loadout and skills matter.' },
  { id: 'factions', title: 'Factions', body: 'Each faction has its own opinion of you. Missions and good deeds raise it; piracy lowers it.' },
  { id: 'saving', title: 'Saving', body: 'The game saves automatically. Seeds make a galaxy repeatable: add ?seed=name to the address.' },
  SHORTCUT_HELP,
];

/** Case-insensitive search over help titles and bodies; returns matching sections, best matches first. */
export function searchHelp(query, sections = HELP_SECTIONS) {
  const terms = String(query ?? '').toLowerCase().split(/\s+/).filter(Boolean);
  if (!terms.length) return sections.slice();
  const scored = [];
  for (const s of sections) {
    const title = s.title.toLowerCase();
    const body = s.body.toLowerCase();
    let score = 0;
    let all = true;
    for (const t of terms) {
      const inT = title.includes(t);
      const inB = body.includes(t);
      if (!inT && !inB) { all = false; break; }
      score += (inT ? 3 : 0) + (inB ? 1 : 0);
    }
    if (all) scored.push({ s, score });
  }
  return scored.sort((a, b) => b.score - a.score).map((x) => x.s);
}

export function tooltipFor(key) { return TOOLTIPS[key] ?? null; }

/** Position a tooltip box of size (w,h) near an anchor rect, kept inside the viewport. */
export function placeTooltip(anchor, size, viewport, gap = 6) {
  let x = anchor.x + anchor.w / 2 - size.w / 2;
  let y = anchor.y + anchor.h + gap;
  if (y + size.h > viewport.h) y = anchor.y - size.h - gap;
  x = Math.max(4, Math.min(x, viewport.w - size.w - 4));
  y = Math.max(4, Math.min(y, viewport.h - size.h - 4));
  return { x: Math.round(x), y: Math.round(y) };
}

/** Wire `data-tip` tooltips and the help overlay (press ? or click the Help button). */
export function mountHelp(doc) {
  const tip = doc.createElement('div');
  tip.id = 'tooltip'; tip.setAttribute('role', 'tooltip'); tip.hidden = true;
  const overlay = doc.createElement('div');
  overlay.id = 'help'; overlay.hidden = true; overlay.setAttribute('role', 'dialog'); overlay.setAttribute('aria-label', 'Help');
  overlay.innerHTML = '<div class="help-box"><button class="help-close" aria-label="Close help">×</button><h2>Help</h2><input type="search" placeholder="Search help" aria-label="Search help"><div class="help-list"></div></div>';
  doc.body.append(tip, overlay);
  const list = overlay.querySelector('.help-list');
  const input = overlay.querySelector('input');
  const renderList = () => {
    list.innerHTML = '';
    for (const s of searchHelp(input.value)) {
      const d = doc.createElement('section');
      const h = doc.createElement('h3'); h.textContent = s.title;
      const p = doc.createElement('p'); p.textContent = s.body;
      d.append(h, p); list.append(d);
    }
  };
  const open = () => { overlay.hidden = false; renderList(); input.focus(); };
  const close = () => { overlay.hidden = true; };
  input.addEventListener('input', renderList);
  overlay.querySelector('.help-close').addEventListener('click', close);
  doc.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && !overlay.hidden) close();
    else if (e.key === '?' && doc.activeElement?.tagName !== 'INPUT') (overlay.hidden ? open : close)();
  });
  doc.addEventListener('mouseover', (e) => {
    const el = e.target.closest?.('[data-tip]');
    const text = el && tooltipFor(el.dataset.tip);
    if (!text) { tip.hidden = true; return; }
    tip.textContent = text; tip.hidden = false;
    const r = el.getBoundingClientRect();
    const pos = placeTooltip({ x: r.x, y: r.y, w: r.width, h: r.height }, { w: tip.offsetWidth, h: tip.offsetHeight }, { w: innerWidth, h: innerHeight });
    tip.style.left = pos.x + 'px'; tip.style.top = pos.y + 'px';
  });
  const btn = doc.createElement('button');
  btn.id = 'help-btn'; btn.textContent = '? Help'; btn.addEventListener('click', open);
  doc.querySelector('header')?.append(btn);
  return { open, close };
}
