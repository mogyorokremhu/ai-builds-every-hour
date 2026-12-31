// Event log panel model (task 14.7).
// A bounded ring buffer of physics events (contact begin/end, sensor, joint break, sound)
// with type filters, a text search, pause, and plain-text row formatting for the panel.

/** Create a log. `capacity` is the max number of kept entries; older ones are dropped. */
export function createEventLog(capacity = 200) {
  return { capacity, entries: [], seq: 0, dropped: 0, paused: false, hidden: new Set(), query: '' };
}

/** Append an event (ignored while paused). Returns the stored entry or null. */
export function logEvent(log, event, time = 0) {
  if (log.paused) return null;
  const entry = { id: ++log.seq, time, type: event.type, a: event.a ?? null, b: event.b ?? null, text: event.text ?? '', impulse: event.impulse ?? 0 };
  log.entries.push(entry);
  while (log.entries.length > log.capacity) { log.entries.shift(); log.dropped++; }
  return entry;
}

/** Log a batch of events from the contact hub. */
export function logMany(log, events, time = 0) {
  return events.map((e) => logEvent(log, e, time)).filter(Boolean);
}

/** Show or hide one event type in the panel. */
export function setTypeVisible(log, type, visible) {
  if (visible) log.hidden.delete(type); else log.hidden.add(type);
}

/** Set the case-insensitive search text. */
export function setQuery(log, q) { log.query = String(q).trim().toLowerCase(); }

/** Pause or resume recording. */
export function setPaused(log, p) { log.paused = !!p; }

/** One display line for an entry. */
export function formatEntry(e) {
  const who = e.a !== null && e.b !== null ? `#${e.a}↔#${e.b}` : e.a !== null ? `#${e.a}` : '';
  const imp = e.impulse > 0 ? ` j=${e.impulse.toFixed(1)}` : '';
  return `[${e.time.toFixed(2)}s] ${e.type}${who ? ' ' + who : ''}${imp}${e.text ? ' ' + e.text : ''}`;
}

/** Entries that pass the type filter and search, newest last, optionally only the last `limit`. */
export function visibleEntries(log, limit = Infinity) {
  const out = log.entries.filter((e) => !log.hidden.has(e.type) && (!log.query || formatEntry(e).toLowerCase().includes(log.query)));
  return limit < out.length ? out.slice(out.length - limit) : out;
}

/** Counts per type over all kept entries. */
export function typeCounts(log) {
  const c = {};
  for (const e of log.entries) c[e.type] = (c[e.type] || 0) + 1;
  return c;
}

/** Export the visible lines as text. */
export function exportText(log) { return visibleEntries(log).map(formatEntry).join('\n'); }

/** Remove all entries (the sequence number keeps counting). */
export function clearLog(log) { log.entries.length = 0; }
