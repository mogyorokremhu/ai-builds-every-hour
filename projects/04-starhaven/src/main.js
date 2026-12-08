import { newGame } from './core/state.js';
import { loadGame, saveGame } from './core/save.js';
import { GalaxyMap } from './ui/map.js';

const state = loadGame() ?? newGame(new URLSearchParams(location.search).get('seed') || 'starhaven');
const info = document.getElementById('info');
const legend = document.getElementById('legend');
legend.innerHTML = state.galaxy.factions.map((f) => `<span style="color:${f.color}">● ${f.name}</span>`).join(' ');
const map = new GalaxyMap(document.getElementById('map'), state, {
  onHover: (d) => { info.innerHTML = d ? `<b>${d.title}</b><br>${d.lines.join('<br>')}` : 'Hover a system. Drag to pan, wheel to zoom.'; },
  onSelect: (s) => { state.player.location = s.id; saveGame(state); map.draw(); },
});
