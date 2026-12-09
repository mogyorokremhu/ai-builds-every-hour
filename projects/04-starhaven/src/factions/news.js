// News feed: turns world events (wars, captures, market events) into dated headlines.
// Headlines live in state.news (newest last, capped). Pure text generation, deterministic.
import { describeEvent } from '../economy/events.js';

export const MAX_NEWS = 60;

/** Create the feed on a state (idempotent, old saves safe). */
export function ensureNews(state) {
  if (!state.news) state.news = { items: [], seenWar: 0 };
  return state.news;
}

const fname = (state, id) => {
  const f = state.galaxy.factions.find((x) => x.id === id);
  return f ? f.name : String(id);
};
const sname = (state, id) => {
  const s = state.galaxy.systems[id];
  return s ? s.name : `system ${id}`;
};

/** Add a headline. kind: war | peace | capture | market | other. Returns the item. */
export function pushNews(state, kind, text, day = state.day) {
  const n = ensureNews(state);
  const item = { day, kind, text };
  n.items.push(item);
  if (n.items.length > MAX_NEWS) n.items.splice(0, n.items.length - MAX_NEWS);
  return item;
}

/** Headline text for one wars.history entry. */
export function warHeadline(state, ev) {
  const a = fname(state, ev.a), b = fname(state, ev.b);
  if (ev.type === 'war') return `${a} and ${b} declare war along their shared border`;
  if (ev.type === 'peace') return `Ceasefire: ${a} and ${b} sign a peace accord`;
  if (ev.type === 'capture') {
    return `${fname(state, ev.to)} forces seize ${sname(state, ev.system)} from ${fname(state, ev.from)}`;
  }
  return 'Unrest reported on the frontier';
}

/** Pull any war-history entries not yet reported into the feed. Returns the new items. */
export function collectWarNews(state) {
  const n = ensureNews(state);
  const hist = state.wars ? state.wars.history : [];
  // history is capped by splicing the front, so track by absolute day+index of unseen tail
  const fresh = hist.filter((h) => h.day > n.seenWar);
  const out = fresh.map((h) => pushNews(state, h.type, warHeadline(state, h), h.day));
  if (fresh.length) n.seenWar = Math.max(...fresh.map((h) => h.day));
  return out;
}

/** Headline for a market event that just started. */
export function marketHeadline(state, ev) {
  return `Market watch: ${describeEvent(ev, state.galaxy)}`;
}

/** Feed for the UI: newest first, optional kind filter and limit. */
export function newsFeed(state, { limit = 10, kind = null } = {}) {
  const items = ensureNews(state).items.filter((i) => !kind || i.kind === kind);
  return items.slice(-limit).reverse();
}
