// Route preview: pure view-model for the planned route plus a small DOM panel.
import { planRoute, firstUnaffordableLeg } from '../world/routes.js';

export const MODES = ['fuel', 'time', 'distance'];

/**
 * Build everything the UI needs to show a route: polyline points, summary and affordability.
 * Returns null when from === to or no route exists.
 */
export function previewRoute(graph, galaxy, from, to, mode = 'fuel', fuelLeft = Infinity) {
  if (from === to) return null;
  const route = planRoute(graph, from, to, mode);
  if (!route) return null;
  const points = route.path.map((id) => ({ id, x: galaxy.systems[id].x, y: galaxy.systems[id].y }));
  const bad = firstUnaffordableLeg(graph, route, fuelLeft);
  const names = route.path.map((id) => galaxy.systems[id].name);
  return {
    route, points, mode,
    affordable: bad === -1,
    strandedAt: bad === -1 ? null : names[bad],
    summary: `${route.jumps} jump(s) · ${route.fuel} fuel · ${route.days} day(s) · ${route.distance} ly`,
    names,
  };
}

/** Mount the route panel; `onJump(preview)` is called when the player confirms. */
export function mountRoutePanel(el, { onModeChange, onJump }) {
  let current = null, mode = 'fuel';
  const render = (preview) => {
    current = preview;
    el.innerHTML = `<h2>Route</h2><div>${MODES.map((m) => `<button data-mode="${m}"${m === mode ? ' disabled' : ''}>${m}</button>`).join(' ')}</div>`
      + (preview
        ? `<p>${preview.names.join(' → ')}</p><p>${preview.summary}</p>`
          + (preview.affordable ? '' : `<p class="msg">Not enough fuel — you would be stranded near ${preview.strandedAt}.</p>`)
          + `<button data-jump${preview.affordable ? '' : ' disabled'}>Jump</button>`
        : '<p>Click a system to plan a route.</p>');
  };
  el.addEventListener('click', (e) => {
    const m = e.target.dataset?.mode;
    if (m) { mode = m; onModeChange(m); }
    else if (e.target.dataset?.jump !== undefined && current) onJump(current);
  });
  render(null);
  return { render, get mode() { return mode; } };
}
