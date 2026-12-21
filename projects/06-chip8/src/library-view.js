// ROM library browser model: filtering, sorting, tag chips, favourites and recently played,
// plus escaped HTML for the cards. Pure logic so it can be tested without a DOM.
import { ROM_DB, lookup } from './rom-db.js';

export const SORTS = Object.freeze(['title', 'year', 'size', 'favourites']);
const MAX_RECENT = 5;

/** HTML-escape a value for safe insertion into markup. */
export function esc(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}

/** All tags used in the database with how many ROMs carry each, most common first. */
export function tagCounts(db = ROM_DB) {
  const counts = new Map();
  for (const r of Object.values(db)) for (const t of r.tags) counts.set(t, (counts.get(t) || 0) + 1);
  return [...counts].map(([tag, count]) => ({ tag, count })).sort((a, b) => b.count - a.count || a.tag.localeCompare(b.tag));
}

/** Persistent-ish library state: favourites and recents, stored as JSON via any getItem/setItem object. */
export class LibraryState {
  constructor(storage = null, key = 'chip8.library') {
    this.storage = storage; this.key = key;
    this.favourites = new Set(); this.recent = [];
    this.#load();
  }
  #load() {
    try {
      const raw = this.storage && this.storage.getItem(this.key);
      const o = raw ? JSON.parse(raw) : null;
      if (o && Array.isArray(o.favourites)) this.favourites = new Set(o.favourites.filter((n) => typeof n === 'string' && lookup(n)));
      if (o && Array.isArray(o.recent)) this.recent = o.recent.filter((n) => typeof n === 'string' && lookup(n)).slice(0, MAX_RECENT);
    } catch { /* corrupt or unavailable storage: start empty */ }
  }
  #save() {
    try { if (this.storage) this.storage.setItem(this.key, JSON.stringify({ favourites: [...this.favourites], recent: this.recent })); } catch { /* ignore */ }
  }
  /** Toggle a favourite; returns the new state. Unknown ROMs are ignored (false). */
  toggleFavourite(name) {
    const info = lookup(name);
    if (!info) return false;
    const on = !this.favourites.delete(info.name) && (this.favourites.add(info.name), true);
    this.#save();
    return on;
  }
  /** Record a play: moves the ROM to the front of the recent list (deduplicated, capped). */
  played(name) {
    const info = lookup(name);
    if (!info) return;
    this.recent = [info.name, ...this.recent.filter((n) => n !== info.name)].slice(0, MAX_RECENT);
    this.#save();
  }
}

/**
 * Filter and sort the library.
 * @param {{text?:string, tags?:string[], favouritesOnly?:boolean, sort?:string}} q
 * @param {LibraryState} state
 * @param {(name:string)=>number} sizeOf  ROM size in bytes (used by the "size" sort)
 */
export function browse(q = {}, state = new LibraryState(), sizeOf = () => 0) {
  const text = (q.text || '').toLowerCase().trim();
  const tags = q.tags || [];
  const sort = SORTS.includes(q.sort) ? q.sort : 'title';
  let rows = Object.keys(ROM_DB).map((n) => lookup(n));
  rows = rows.filter((r) => (!text || [r.title, r.author, r.description, ...r.tags].some((s) => s.toLowerCase().includes(text)))
    && tags.every((t) => r.tags.includes(t))
    && (!q.favouritesOnly || state.favourites.has(r.name)));
  const byTitle = (a, b) => a.title.localeCompare(b.title);
  const cmp = {
    title: byTitle,
    year: (a, b) => a.year - b.year || byTitle(a, b),
    size: (a, b) => sizeOf(a.name) - sizeOf(b.name) || byTitle(a, b),
    favourites: (a, b) => Number(state.favourites.has(b.name)) - Number(state.favourites.has(a.name)) || byTitle(a, b),
  }[sort];
  return rows.sort(cmp).map((r) => ({ ...r, favourite: state.favourites.has(r.name), size: sizeOf(r.name) }));
}

/** One escaped HTML card for a browse() row. */
export function renderCard(r) {
  const tags = r.tags.map((t) => `<span class="tag">${esc(t)}</span>`).join(' ');
  return `<article class="card" data-rom="${esc(r.name)}"><h3>${esc(r.title)}${r.favourite ? ' ★' : ''}</h3>`
    + `<p>${esc(r.description)}</p><p class="keys">Keys: ${esc(r.keys)}</p>`
    + `<p class="meta">${esc(r.author)}, ${esc(r.year)}${r.size ? `, ${esc(r.size)} bytes` : ''}</p>`
    + `<p>${tags}</p><button data-play="${esc(r.name)}">Play</button> <button data-fav="${esc(r.name)}">${r.favourite ? 'Unfavourite' : 'Favourite'}</button></article>`;
}

/** Whole grid HTML, or a friendly empty message. */
export function renderGrid(rows) {
  return rows.length ? rows.map(renderCard).join('\n') : '<p class="empty">No ROMs match.</p>';
}
