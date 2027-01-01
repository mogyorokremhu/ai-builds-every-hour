// Phase 19.5: level select and star scores. Tracks the best star rating per level across the game modes
// (launcher, marble run, puzzles), decides which levels are unlocked, and (de)serializes progress.

/** Stars needed in total before each successive level opens (first level is always open). */
export const DEFAULT_UNLOCK_STEP = 2;

/** Create an ordered level list. Each entry: { id, name, mode }. */
export function createLevelSelect(levels, { unlockStep = DEFAULT_UNLOCK_STEP } = {}) {
  const seen = new Set();
  for (const l of levels) {
    if (seen.has(l.id)) throw new Error(`duplicate level id: ${l.id}`);
    seen.add(l.id);
  }
  return { levels: levels.map((l) => ({ ...l })), unlockStep, best: {}, selected: 0 };
}

/** Sum of the best stars over all levels. */
export const totalStars = (ls) => Object.values(ls.best).reduce((a, b) => a + b, 0);

/** Maximum stars obtainable. */
export const maxStars = (ls) => ls.levels.length * 3;

/** Level i needs i * unlockStep total stars (level 0 is free). */
export const starsNeeded = (ls, index) => index * ls.unlockStep;

export const isUnlocked = (ls, index) => index >= 0 && index < ls.levels.length && totalStars(ls) >= starsNeeded(ls, index);

/** Record a result; only improves the stored best. Returns true when the best changed. */
export function recordResult(ls, id, stars) {
  if (!ls.levels.some((l) => l.id === id)) throw new Error(`unknown level: ${id}`);
  const s = Math.max(0, Math.min(3, Math.floor(stars)));
  if (s > (ls.best[id] ?? 0)) { ls.best[id] = s; return true; }
  if (!(id in ls.best)) ls.best[id] = 0;
  return false;
}

/** Move the selection by delta over unlocked levels only (wraps); returns the new index. */
export function moveSelection(ls, delta) {
  const n = ls.levels.length;
  let i = ls.selected;
  for (let k = 0; k < n; k++) {
    i = (i + delta + n) % n;
    if (isUnlocked(ls, i)) { ls.selected = i; return i; }
  }
  return ls.selected;
}

/** Index of the first unlocked level that has fewer than 3 stars, or -1 when everything is perfect. */
export function nextToImprove(ls) {
  return ls.levels.findIndex((l, i) => isUnlocked(ls, i) && (ls.best[l.id] ?? 0) < 3);
}

/** Rows for a menu: name, mode, stars, locked flag and what is needed to open it. */
export function menuRows(ls) {
  return ls.levels.map((l, i) => ({
    id: l.id, name: l.name, mode: l.mode, stars: ls.best[l.id] ?? 0,
    locked: !isUnlocked(ls, i), needs: Math.max(0, starsNeeded(ls, i) - totalStars(ls)),
    selected: i === ls.selected,
  }));
}

/** Text rendering of the menu, e.g. "> Drop in the cup [puzzle] ★★☆". */
export function renderMenu(ls) {
  return menuRows(ls).map((r) => {
    const stars = '★'.repeat(r.stars) + '☆'.repeat(3 - r.stars);
    return `${r.selected ? '>' : ' '} ${r.name} [${r.mode}] ${r.locked ? `locked (${r.needs} more ★)` : stars}`;
  }).join('\n');
}

export const saveProgress = (ls) => JSON.stringify({ v: 1, best: ls.best, selected: ls.selected });

/** Restore progress; ignores unknown ids and bad values. */
export function loadProgress(ls, text) {
  let data;
  try { data = JSON.parse(text); } catch { return false; }
  if (!data || data.v !== 1 || typeof data.best !== 'object' || data.best === null) return false;
  ls.best = {};
  for (const l of ls.levels) {
    const s = data.best[l.id];
    if (Number.isInteger(s) && s >= 0 && s <= 3) ls.best[l.id] = s;
  }
  ls.selected = Number.isInteger(data.selected) && isUnlocked(ls, data.selected) ? data.selected : 0;
  return true;
}
