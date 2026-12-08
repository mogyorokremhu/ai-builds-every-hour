import { newGame } from './core/state.js';
import { loadGame, saveGame } from './core/save.js';
import { GalaxyMap } from './ui/map.js';
import { createMarkets } from './economy/simulation.js';
import { ensureTradeState } from './economy/trade.js';
import { mountTradePanel } from './ui/trade.js';
import { mountShipPanel } from './ui/ship.js';
import { buildJumpGraph } from './world/jumps.js';
import { previewRoute, mountRoutePanel } from './ui/routepreview.js';
import { moveTo, advanceDays } from './core/state.js';

const state = loadGame() ?? newGame(new URLSearchParams(location.search).get('seed') || 'starhaven');
ensureTradeState(state, createMarkets(state.galaxy));
const graph = buildJumpGraph(state.galaxy);
let target = null;
const showRoute = () => {
  const p = target === null ? null : previewRoute(graph, state.galaxy, state.player.location, target, routePanel.mode, state.player.ship?.fuel ?? Infinity);
  routePanel.render(p); map.setRoute(p ? p.points : null);
};
const info = document.getElementById('info');
const legend = document.getElementById('legend');
legend.innerHTML = state.galaxy.factions.map((f) => `<span style="color:${f.color}">● ${f.name}</span>`).join(' ');
const map = new GalaxyMap(document.getElementById('map'), state, {
  onHover: (d) => { info.innerHTML = d ? `<b>${d.title}</b><br>${d.lines.join('<br>')}` : 'Hover a system. Drag to pan, wheel to zoom.'; },
  onSelect: (s) => { target = s.id; showRoute(); },
});
const panel = mountTradePanel(document.getElementById('trade'), state, { onChange: () => saveGame(state) });
const shipPanel = mountShipPanel(document.getElementById('ship'), state, { onChange: () => { saveGame(state); panel.render(); } });
const routePanel = mountRoutePanel(document.getElementById('route'), {
  onModeChange: () => showRoute(),
  onJump: (p) => {
    if (state.player.ship) state.player.ship.fuel -= p.route.fuel;
    advanceDays(state, p.route.days); moveTo(state, p.route.path[p.route.path.length - 1]);
    target = null; saveGame(state); showRoute(); panel.render(); shipPanel.render();
  },
});
showRoute();
