// Memory heat map: counts fetches, data reads and writes per address while a machine runs.

/**
 * Attach counters to a machine's memory. Opcode fetches (readWord) are counted as `fetch`,
 * every other read as `read`, every write as `write`. Call `detach()` to restore memory.
 */
export function attachHeatmap(machine) {
  const mem = machine.memory;
  const size = mem.bytes.length;
  const fetch = new Uint32Array(size);
  const read = new Uint32Array(size);
  const write = new Uint32Array(size);
  const orig = { read: mem.read, write: mem.write, readWord: mem.readWord };
  let inFetch = false;

  mem.read = function (addr) {
    const v = orig.read.call(this, addr);
    (inFetch ? fetch : read)[addr]++;
    return v;
  };
  mem.write = function (addr, value) {
    orig.write.call(this, addr, value);
    write[addr]++;
  };
  mem.readWord = function (addr) {
    inFetch = true;
    try { return orig.readWord.call(this, addr); } finally { inFetch = false; }
  };

  return {
    fetch, read, write,
    detach() {
      mem.read = orig.read; mem.write = orig.write; mem.readWord = orig.readWord;
      delete mem.read; delete mem.write; delete mem.readWord;
    },
  };
}

/** Total accesses per address (fetch + read + write). */
export function totals(heat) {
  return heat.fetch.map((f, i) => f + heat.read[i] + heat.write[i]);
}

/** Sum accesses into blocks of `blockSize` addresses: [{start, fetch, read, write, total}]. */
export function blocks(heat, { blockSize = 64, start = 0, end = heat.fetch.length } = {}) {
  const out = [];
  for (let a = start; a < end; a += blockSize) {
    let f = 0, r = 0, w = 0;
    for (let i = a; i < Math.min(a + blockSize, end); i++) { f += heat.fetch[i]; r += heat.read[i]; w += heat.write[i]; }
    out.push({ start: a, fetch: f, read: r, write: w, total: f + r + w });
  }
  return out;
}

/** The `n` busiest addresses: [{addr, fetch, read, write, total}], busiest first. */
export function hottest(heat, n = 8) {
  const rows = [];
  for (let i = 0; i < heat.fetch.length; i++) {
    const total = heat.fetch[i] + heat.read[i] + heat.write[i];
    if (total) rows.push({ addr: i, fetch: heat.fetch[i], read: heat.read[i], write: heat.write[i], total });
  }
  return rows.sort((a, b) => b.total - a.total || a.addr - b.addr).slice(0, n);
}

const SHADES = ' ░▒▓█';

/** Shade a count relative to the maximum on a 5-step scale. */
export function shade(count, max) {
  if (!count || !max) return SHADES[0];
  return SHADES[1 + Math.min(3, Math.floor((count / max) * 4 - 1e-9))];
}

/**
 * ASCII heat map: one shaded character per `cell` bytes (total accesses relative to the busiest cell),
 * `perRow` cells per line, each line labelled with its start address.
 */
export function formatHeatmap(heat, { start = 0x200, end = 0x400, cell = 4, perRow = 32 } = {}) {
  const bl = blocks(heat, { blockSize: cell, start, end });
  const max = Math.max(0, ...bl.map((b) => b.total));
  const lines = [`heat map 0x${start.toString(16)}-0x${end.toString(16)}  (1 cell = ${cell} bytes, max ${max} accesses)`];
  for (let i = 0; i < bl.length; i += perRow) {
    const row = bl.slice(i, i + perRow);
    const addr = '0x' + row[0].start.toString(16).toUpperCase().padStart(3, '0');
    lines.push(`${addr} ${row.map((b) => shade(b.total, max)).join('')}`);
  }
  return lines.join('\n');
}
