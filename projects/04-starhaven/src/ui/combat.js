// Combat UI: pure view-model helpers (testable in Node) and a DOM panel with status bars,
// action buttons, a scrolling combat log and CSS-driven hit/destroy animations.
import { RNG } from '../core/rng.js';
import { makeCombatant } from '../combat/model.js';
import { createBattle, playerTurn, availableActions, fleeChance, BOOST_COST, EVADE_COST } from '../combat/loop.js';
import { policyFor } from '../combat/ai.js';
import { resolveOutcome, collectVictory, handleDeath } from '../combat/aftermath.js';
import { createShip } from '../ship/hulls.js';

const pct = (v, max) => (max > 0 ? Math.max(0, Math.min(100, Math.round((v / max) * 100))) : 0);

/** Status bars (shield / armour / hull / energy) for one combatant, as percentages plus raw numbers. */
export function statusBars(c) {
  return [
    { key: 'shield', label: 'Shield', pct: pct(c.shield, c.maxShield), text: `${Math.round(c.shield)}/${c.maxShield}` },
    { key: 'armour', label: 'Armour', pct: pct(c.armour, c.maxArmour), text: `${Math.round(c.armour)}/${c.maxArmour}` },
    { key: 'hull', label: 'Hull', pct: pct(c.hull, c.maxHull), text: `${Math.round(c.hull)}/${c.maxHull}` },
    { key: 'energy', label: 'Energy', pct: pct(c.energy, c.energyMax), text: `${c.energy}/${c.energyMax}` },
  ];
}

const LABELS = {
  fire: () => 'Fire all weapons', boost: () => `Boost shields (${BOOST_COST} energy)`,
  evade: () => `Evade (${EVADE_COST} energy)`, flee: () => 'Flee', hail: () => 'Hail (ask for truce)',
};

/** Whole-battle view-model: both sides' bars, buttons (enabled/disabled), recent log and outcome text. */
export function battleView(b, logLines = 8) {
  const usable = new Set(availableActions(b));
  return {
    turn: b.turn, over: b.over, outcome: b.outcome,
    player: { name: b.player.name, bars: statusBars(b.player), stance: b.player.boosted ? 'shields boosted' : b.player.evading ? 'evading' : '' },
    enemy: { name: b.enemy.name, bars: statusBars(b.enemy), stance: b.enemy.boosted ? 'shields boosted' : b.enemy.evading ? 'evading' : '' },
    buttons: ['fire', 'boost', 'evade', 'flee', 'hail'].map((id) => ({
      id, label: LABELS[id](), disabled: b.over || !usable.has(id),
      hint: id === 'flee' && !b.over ? `${Math.round(fleeChance(b.player, b.enemy) * 100)}% to escape` : '',
    })),
    log: b.log.slice(-logLines).map((l) => `T${l.turn} ${l.text}`),
    summary: b.over ? OUTCOME_TEXT[b.outcome] ?? 'The fight is over.' : '',
  };
}

export const OUTCOME_TEXT = {
  victory: 'Victory! The wreck drifts apart.', defeat: 'Your ship is destroyed.', fled: 'You escaped.',
  'enemy-fled': 'The enemy broke off the fight.', truce: 'A truce is agreed.', stalemate: 'Both ships disengage, battered.',
};

/** Start a fight between the player's ship and an enemy hull; `trait` picks the AI behaviour. */
export function startFight(state, enemyHull, { trait = 'raider', name } = {}) {
  const rng = new RNG(`${state.seed}:fight:${state.day}:${state.player.location}:${enemyHull}`);
  const enemyShip = createShip(enemyHull);
  const enemy = makeCombatant(enemyShip, { name: name ?? `Hostile ${enemyHull}` });
  const player = makeCombatant(state.player.ship, { name: 'Your ship' });
  const b = createBattle(player, enemy, rng, { policy: policyFor(trait, enemy) });
  b.enemyShip = enemyShip;
  return b;
}

/** Apply the aftermath of a finished battle to the state. Returns a text line for the UI. */
export function settleFight(state, b) {
  const kind = resolveOutcome(b);
  if (kind === 'loot') {
    const r = collectVictory(state.player, b.enemyShip, b.rng);
    return `Salvage collected: ${JSON.stringify(r)}`;
  }
  if (kind === 'death') {
    const r = handleDeath(state.player, createShip);
    return r.wasInsured ? `Insurance paid ${r.payout} cr. You wake in a new skiff.` : `Uninsured: lost ${r.creditsLost} cr.`;
  }
  return OUTCOME_TEXT[b.outcome] ?? '';
}

/** Mount the DOM panel. `begin(battle)` shows a fight; `onDone(text)` fires after the aftermath is applied. */
export function mountCombatPanel(el, state, { onDone = () => {} } = {}) {
  let battle = null;
  const bar = (b) => {
    const d = document.createElement('div'); d.className = 'bar'; d.dataset.key = b.key;
    d.innerHTML = `<span>${b.label}</span><i style="width:${b.pct}%"></i><em>${b.text}</em>`;
    return d;
  };
  const side = (v, cls) => {
    const s = document.createElement('div'); s.className = `cside ${cls}`;
    const h = document.createElement('h3'); h.textContent = v.name + (v.stance ? ` (${v.stance})` : '');
    s.append(h, ...v.bars.map(bar)); return s;
  };
  const render = (flash) => {
    el.innerHTML = '';
    if (!battle) { el.hidden = true; return; }
    el.hidden = false; el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'Combat');
    const v = battleView(battle);
    const top = document.createElement('div'); top.className = 'cbody';
    const pS = side(v.player, 'mine'), eS = side(v.enemy, 'theirs');
    if (flash) (flash === 'player' ? eS : pS).classList.add('hit');
    if (v.over && v.outcome === 'victory') eS.classList.add('boom');
    if (v.over && v.outcome === 'defeat') pS.classList.add('boom');
    top.append(pS, eS);
    const log = document.createElement('ol'); log.className = 'clog'; log.setAttribute('aria-live', 'polite');
    for (const l of v.log) { const li = document.createElement('li'); li.textContent = l; log.append(li); }
    const row = document.createElement('div'); row.className = 'cbtns';
    if (!v.over) {
      for (const bt of v.buttons) {
        const b = document.createElement('button'); b.textContent = bt.label; b.disabled = bt.disabled; b.title = bt.hint;
        b.onclick = () => { const hp = battle.enemy.hull + battle.enemy.shield; playerTurn(battle, { type: bt.id }); render(battle.enemy.hull + battle.enemy.shield < hp ? 'player' : 'enemy'); };
        row.append(b);
      }
    } else {
      const p = document.createElement('p'); p.textContent = v.summary; const b = document.createElement('button'); b.textContent = 'Continue';
      b.onclick = () => { const t = settleFight(state, battle); battle = null; render(); onDone(t); };
      row.append(p, b);
    }
    el.append(top, log, row);
    const f = el.querySelector('button:not([disabled])'); if (f) f.focus();
  };
  return { begin(b) { battle = b; render(); }, render, get battle() { return battle; } };
}
