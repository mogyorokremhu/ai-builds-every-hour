import { newGame } from './core/state.js';
import { loadGame, saveGame } from './core/save.js';
import { GalaxyMap } from './ui/map.js';
import { createMarkets } from './economy/simulation.js';
import { ensureTradeState } from './economy/trade.js';
import { mountTradePanel } from './ui/trade.js';
import { mountShipPanel } from './ui/ship.js';

const state = loadGame() ?? newGame(new URLSearchParams(location.search).get('seed') || 'starhaven');
ensureTradeState(state, createMarkets(state.galaxy));
const info = document.getElementById('info');
const legend = document.getElementById('legend');
legend.innerHTML = state.galaxy.factions.map((f) => `<span style="color:${f.color}">● ${f.name}</span>`).join(' ');
const map = new GalaxyMap(document.getElementById('map'), state, {
  onHover: (d) => { info.innerHTML = d ? `<b>${d.title}</b><br>${d.lines.join('<br>')}` : 'Hover a system. Drag to pan, wheel to zoom.'; },
  onSelect: (s) => { state.player.location = s.id; saveGame(state); map.draw(); panel.render(); shipPanel.render(); },
});
const panel = mountTradePanel(document.getElementById('trade'), state, { onChange: () => saveGame(state) });
const shipPanel = mountShipPanel(document.getElementById('ship'), state, { onChange: () => { saveGame(state); panel.render(); } });
