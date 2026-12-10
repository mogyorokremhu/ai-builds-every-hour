import { newGame } from './core/state.js';
import { loadGame, saveGame } from './core/save.js';
import { GalaxyMap } from './ui/map.js';
import { createMarkets } from './economy/simulation.js';
import { ensureTradeState } from './economy/trade.js';
import { mountTradePanel } from './ui/trade.js';
import { mountShipPanel } from './ui/ship.js';
import { buildJumpGraph } from './world/jumps.js';
import { previewRoute, mountRoutePanel } from './ui/routepreview.js';
import { moveTo } from './core/state.js';
import { mountEncounterPanel, beginEncounter } from './ui/encounter.js';
import { mountFactionPanel } from './ui/factions.js';
import { mountJournalPanel } from './ui/journal.js';
import { mountAchievementsPanel } from './ui/achievements.js';
import { travel, dateLabel } from './world/clock.js';
import { mountLayout, PANELS, setActiveTab } from './ui/layout.js';
import { mountHelp } from './ui/help.js';
import { mountShortcuts } from './ui/shortcuts.js';
import { mountSound } from './ui/sound.js';
import { mountMotion } from './ui/motion.js';
import { mountA11y } from './ui/a11y.js';
import { optionsFromParams } from './core/share.js';
import { mountShare } from './ui/share.js';

const layoutCtl = mountLayout(document, window, window.localStorage);
mountHelp(document);
const sound = mountSound(document, window, window.localStorage);
const motion = mountMotion(document, window, window.localStorage);
mountShortcuts(document, layoutCtl, setActiveTab, PANELS);
const params = new URLSearchParams(location.search);
const opts = optionsFromParams(params);
const state = (opts.fromShare ? null : loadGame()) ?? newGame(opts.seed, { difficulty: opts.difficulty, start: opts.start });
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
const panel = mountTradePanel(document.getElementById('trade'), state, { onChange: () => { sound.play('trade'); saveGame(state); } });
const shipPanel = mountShipPanel(document.getElementById('ship'), state, { onChange: () => { saveGame(state); panel.render(); } });
const encPanel = mountEncounterPanel(document.getElementById('encounter'), state, { onResolved: () => { document.getElementById('date').textContent = `${dateLabel(state.day)} (day ${state.day})`; saveGame(state); panel.render(); shipPanel.render(); } });
const routePanel = mountRoutePanel(document.getElementById('route'), {
  onModeChange: () => showRoute(),
  onJump: (p) => {
    const sum = travel(state, p.route, moveTo);
    if (!sum) return;
    document.getElementById('date').textContent = `${dateLabel(state.day)} (day ${state.day})`;
    if (sum.started.length) info.innerHTML = sum.started.map((e) => `News: ${e.type} at system ${e.systemId}`).join('<br>');
    sound.play('jump'); motion.play(motion.fx, 'jump');
    beginEncounter(state, p.route.days); encPanel.render();
    target = null; saveGame(state); showRoute(); panel.render(); shipPanel.render(); facPanel.render(); journalPanel.render(); achPanel.render();
  },
});
document.getElementById('date').textContent = `${dateLabel(state.day)} (day ${state.day})`;
const facPanel = mountFactionPanel(document.getElementById('factions'), state);
const journalPanel = mountJournalPanel(document.getElementById('journal'), state, () => saveGame(state));
const achPanel = mountAchievementsPanel(document.getElementById('achievements'), state);
showRoute();
mountA11y(document, map, state);
mountShare(document, window, state, info);
