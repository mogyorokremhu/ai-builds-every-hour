// Ship panel: hull, bars, installed modules (sell) and the module shop (buy) for the current station.
import { shipOverview, installOptions, bar, ensureShip } from '../ship/overview.js';
import { SHOP_MODULES as MODULES } from '../ship/modules.js';
import { buyModule, sellModule } from '../ship/shipyard.js';
import { refuel, repair, fuelPrice, repairPrice } from '../ship/repairs.js';

export function mountShipPanel(el, state, { onChange = () => {} } = {}) {
  let msg = '';
  const sys = () => state.galaxy.systems[state.player.location];
  function render() {
    const p = state.player, o = shipOverview(ensureShip(p)), s = sys();
    el.innerHTML = `<h2>Ship: ${o.hull} <small>(${o.role})</small></h2>
<pre>Cargo  ${bar(o.cargo.used, o.cargo.capacity)} ${o.cargo.used}/${o.cargo.capacity}
Fuel   ${bar(o.fuel.now, o.fuel.max)}
Armour ${bar(o.armour.now, o.armour.max)}
Slots  ${o.slots.used}/${o.slots.total}</pre>
<div><button data-fuel>Refuel (${fuelPrice(s)}/u)</button><button data-fix>Repair (${repairPrice(s)}/pt)</button></div>
${o.contraband.length ? '<div class="msg">⚠ Carrying contraband</div>' : ''}
<h3>Installed</h3><ul>${o.modules.map((m) => `<li>${m.name} <button data-sell="${m.id}">Sell ${m.sellValue}</button></li>`).join('') || '<li>none</li>'}</ul>
<h3>Shop</h3><ul>${installOptions(p.ship, MODULES).map((m) => `<li>${m.name} · ${m.price} cr
<button data-buy="${m.id}" ${m.ok && p.credits >= m.price ? '' : 'disabled'} title="${m.ok ? '' : m.reason}">Buy</button></li>`).join('')}</ul>
<div class="msg">${msg}</div>`;
    el.querySelector('[data-fuel]').onclick = () => act(() => `Refuelled ${refuel(p, s).units}`);
    el.querySelector('[data-fix]').onclick = () => act(() => `Repaired ${repair(p, s).points ?? 0}`);
    el.querySelectorAll('[data-buy]').forEach((b) => (b.onclick = () => act(() => (buyModule(p, b.dataset.buy), 'Installed'))));
    el.querySelectorAll('[data-sell]').forEach((b) => (b.onclick = () => act(() => (sellModule(p, b.dataset.sell), 'Sold'))));
  }
  function act(fn) { try { msg = fn(); } catch (e) { msg = e.message; } onChange(); render(); }
  render();
  return { render };
}
