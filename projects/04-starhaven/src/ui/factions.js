// Faction panel: relations matrix, player standing per faction and recent history.
import { relationsMatrix, factionRows } from '../factions/relations.js';

export const SYMBOL = { self: '·', war: '⚔', tense: '!', peace: '–' };
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

/** Pure view-model used by the DOM panel and tests. */
export function factionView(state) {
  const rows = factionRows(state);
  const m = relationsMatrix(state);
  const short = Object.fromEntries(rows.map((r) => [r.id, r.name.split(' ')[0]]));
  return {
    header: m.ids.map((id) => short[id]),
    matrix: m.ids.map((a, i) => ({ name: short[a], color: rows[i].color, cells: m.cells[i].map((c) => ({ kind: c, symbol: SYMBOL[c] })) })),
    rows,
  };
}

export function mountFactionPanel(el, state) {
  function render() {
    const v = factionView(state);
    el.innerHTML = `<h2>Factions</h2>
<table class="relmatrix" aria-label="Faction relations"><tr><th></th>${v.header.map((h) => `<th scope="col">${esc(h)}</th>`).join('')}</tr>
${v.matrix.map((r) => `<tr><th scope="row" style="color:${r.color}">${esc(r.name)}</th>${r.cells.map((c) => `<td class="rel-${c.kind}" title="${c.kind}">${c.symbol}</td>`).join('')}</tr>`).join('')}</table>
<small>⚔ war · ! shared border · – distant</small>
<ul>${v.rows.map((r) => `<li><b style="color:${r.color}">${esc(r.name)}</b> ${r.systems} sys · ${esc(r.standing)} (${r.rep})${r.history.length ? `<br><small>${esc(r.history[0].text)} (day ${r.history[0].day})</small>` : ''}</li>`).join('')}</ul>`;
  }
  render();
  return { render };
}
