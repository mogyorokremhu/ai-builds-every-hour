// Achievements panel: unlocked ones first with the day earned, locked ones with progress bars.
import { ACHIEVEMENTS, ACHIEVEMENT_COUNT, ensureAchievements, progressOf, checkAchievements } from '../player/achievements.js';

const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

/** Pure view-model for the panel and tests. `category` filters (null = all). */
export function achievementsView(state, category = null) {
  const got = ensureAchievements(state.player);
  const rows = ACHIEVEMENTS.filter((a) => !category || a.cat === category).map((a) => {
    const p = progressOf(state, a);
    return { id: a.id, name: a.name, desc: a.desc, cat: a.cat, unlocked: got[a.id] != null, day: got[a.id] ?? null, pct: Math.round(p.pct * 100), value: p.value, target: a.target };
  });
  rows.sort((x, y) => (y.unlocked - x.unlocked) || (x.unlocked ? x.day - y.day : y.pct - x.pct));
  return { total: ACHIEVEMENT_COUNT, unlocked: Object.keys(got).length, categories: [...new Set(ACHIEVEMENTS.map((a) => a.cat))], rows };
}

export function mountAchievementsPanel(el, state) {
  let cat = null;
  function render() {
    checkAchievements(state);
    const v = achievementsView(state, cat);
    el.innerHTML = `<h2>Achievements <small>${v.unlocked}/${v.total}</small></h2>
<div><button data-cat="">All</button>${v.categories.map((c) => `<button data-cat="${esc(c)}"${c === cat ? ' disabled' : ''}>${esc(c)}</button>`).join('')}</div>
<ul>${v.rows.map((r) => `<li class="${r.unlocked ? 'unlocked' : 'locked'}"><b>${r.unlocked ? '★ ' : ''}${esc(r.name)}</b> <small>${esc(r.desc)} ${r.unlocked ? `(day ${r.day})` : `${r.pct}%`}</small>${r.unlocked ? '' : `<progress max="100" value="${r.pct}"></progress>`}</li>`).join('')}</ul>`;
    el.querySelectorAll('[data-cat]').forEach((b) => b.addEventListener('click', () => { cat = b.dataset.cat || null; render(); }));
  }
  render();
  return { render };
}
