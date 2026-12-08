// Trade panel: renders the market table with buy/sell buttons and the profit ledger.
import { tradeRows, buy, sell, ledgerSummary, snapshotPrices } from '../economy/trade.js';

export function mountTradePanel(el, state, { onChange = () => {} } = {}) {
  let qty = 1, msg = '';
  const faction = () => state.galaxy.systems[state.player.location].faction ?? null;
  function render() {
    const rows = tradeRows(state, faction());
    const sum = ledgerSummary(state.player.ledger);
    el.innerHTML = `<h2>Market</h2><div>Credits: <b>${Math.round(state.player.credits)}</b> · Qty <input id="tq" type="number" min="1" value="${qty}" style="width:4em"></div>
<table><tr><th>Good</th><th>Ask</th><th>Bid</th><th>Stock</th><th>Own</th><th>Trend</th><th></th></tr>${rows.map((r) =>
      `<tr><td>${r.name}${r.black ? ' ⚠' : ''}</td><td>${r.ask}</td><td>${r.bid}</td><td>${r.stock}</td><td>${r.owned}</td><td>${r.trend}</td>
<td><button data-b="${r.goodId}">Buy</button><button data-s="${r.goodId}">Sell</button></td></tr>`).join('')}</table>
<div class="msg">${msg}</div><div>Trades: ${sum.trades} · Profit: ${sum.profit}</div>`;
    el.querySelector('#tq').onchange = (e) => { qty = Math.max(1, Math.floor(+e.target.value || 1)); };
    el.querySelectorAll('[data-b]').forEach((b) => (b.onclick = () => act(buy(state, b.dataset.b, qty, faction()))));
    el.querySelectorAll('[data-s]').forEach((b) => (b.onclick = () => act(sell(state, b.dataset.s, qty, faction()))));
  }
  function act(r) { msg = r.ok ? `Done: ${r.total} cr` : r.reason; onChange(); snapshotPrices(state, faction()); render(); }
  snapshotPrices(state, faction());
  render();
  return { render };
}
