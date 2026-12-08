// Canvas galaxy map: faction-coloured territories, pan (drag), zoom (wheel), hover info.
import { STAR_TYPES } from '../world/galaxy.js';
import { fitView, pan, zoomAt, worldToScreen, hitTest } from './viewport.js';

const factionColor = (galaxy, id) => galaxy.factions?.find((f) => f.id === id)?.color ?? '#888';

/** Describe a system for the hover panel. */
export function describeSystem(galaxy, s) {
  const f = galaxy.factions?.find((x) => x.id === s.owner);
  const star = STAR_TYPES.find((t) => t.id === s.star);
  return {
    title: s.name,
    lines: [
      `${star?.name ?? s.star} · ${s.planets.length} planet(s)`,
      s.stations.length ? s.stations.map((st) => `${st.name} (${st.kind})`).join(', ') : 'No station',
      `Controlled by ${f ? f.name : 'nobody'}`,
    ],
  };
}

export class GalaxyMap {
  constructor(canvas, state, { onHover = () => {}, onSelect = () => {} } = {}) {
    this.canvas = canvas; this.ctx = canvas.getContext('2d');
    this.state = state; this.onHover = onHover; this.onSelect = onSelect;
    this.hover = null; this.drag = null; this.routePoints = null;
    this.resize();
    canvas.addEventListener('wheel', (e) => {
      e.preventDefault();
      const r = canvas.getBoundingClientRect();
      this.view = zoomAt(this.view, e.deltaY < 0 ? 1.15 : 1 / 1.15, e.clientX - r.left, e.clientY - r.top);
      this.draw();
    }, { passive: false });
    canvas.addEventListener('pointerdown', (e) => { this.drag = { x: e.clientX, y: e.clientY, moved: 0 }; canvas.setPointerCapture(e.pointerId); });
    canvas.addEventListener('pointermove', (e) => {
      const r = canvas.getBoundingClientRect();
      if (this.drag) {
        const dx = e.clientX - this.drag.x, dy = e.clientY - this.drag.y;
        this.drag.x = e.clientX; this.drag.y = e.clientY; this.drag.moved += Math.abs(dx) + Math.abs(dy);
        this.view = pan(this.view, dx, dy);
      } else {
        const h = hitTest(this.view, this.state.galaxy.systems, e.clientX - r.left, e.clientY - r.top);
        if (h !== this.hover) { this.hover = h; this.onHover(h ? describeSystem(this.state.galaxy, h) : null); }
      }
      this.draw();
    });
    canvas.addEventListener('pointerup', (e) => {
      const click = this.drag && this.drag.moved < 4;
      this.drag = null;
      if (click) {
        const r = canvas.getBoundingClientRect();
        const h = hitTest(this.view, this.state.galaxy.systems, e.clientX - r.left, e.clientY - r.top);
        if (h) this.onSelect(h);
      }
    });
    window.addEventListener('resize', () => { this.resize(); });
  }

  /** Show (or clear with null) a route preview line on the map. */
  setRoute(points) { this.routePoints = points; this.draw(); }

  resize() {
    const r = this.canvas.getBoundingClientRect();
    this.canvas.width = Math.max(200, r.width | 0); this.canvas.height = Math.max(200, r.height | 0);
    const g = this.state.galaxy;
    this.view = fitView(g.width, g.height, this.canvas.width, this.canvas.height);
    this.draw();
  }

  draw() {
    const { ctx, canvas, state, view } = this;
    const g = state.galaxy;
    ctx.fillStyle = '#05070f'; ctx.fillRect(0, 0, canvas.width, canvas.height);
    // faction halos
    for (const s of g.systems) {
      const p = worldToScreen(view, s.x, s.y);
      const grad = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, 40 * view.scale);
      grad.addColorStop(0, factionColor(g, s.owner) + '55'); grad.addColorStop(1, '#0000');
      ctx.fillStyle = grad; ctx.beginPath(); ctx.arc(p.x, p.y, 40 * view.scale, 0, 7); ctx.fill();
    }
    for (const s of g.systems) {
      const p = worldToScreen(view, s.x, s.y);
      const star = STAR_TYPES.find((t) => t.id === s.star);
      ctx.fillStyle = star?.color ?? '#fff';
      ctx.beginPath(); ctx.arc(p.x, p.y, (2 + (s.stations.length ? 1.5 : 0)) * Math.sqrt(view.scale), 0, 7); ctx.fill();
      if (s.stations.length) { ctx.strokeStyle = factionColor(g, s.owner); ctx.lineWidth = 1; ctx.stroke(); }
      if (view.scale > 1.6) { ctx.fillStyle = '#9fb3c8'; ctx.font = '11px sans-serif'; ctx.fillText(s.name, p.x + 6, p.y - 6); }
    }
    const me = g.systems[state.player.location];
    const mp = worldToScreen(view, me.x, me.y);
    ctx.strokeStyle = '#fff'; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(mp.x, mp.y, 9, 0, 7); ctx.stroke();
    if (this.routePoints && this.routePoints.length > 1) {
      ctx.save(); ctx.strokeStyle = '#4dd0e1'; ctx.lineWidth = 2; ctx.setLineDash([6, 4]); ctx.beginPath();
      this.routePoints.forEach((q, i) => { const p = worldToScreen(view, q.x, q.y); i ? ctx.lineTo(p.x, p.y) : ctx.moveTo(p.x, p.y); });
      ctx.stroke(); ctx.restore();
      const e = this.routePoints[this.routePoints.length - 1], ep = worldToScreen(view, e.x, e.y);
      ctx.strokeStyle = '#4dd0e1'; ctx.beginPath(); ctx.arc(ep.x, ep.y, 9, 0, 7); ctx.stroke();
    }
    if (this.hover) {
      const hp = worldToScreen(view, this.hover.x, this.hover.y);
      ctx.strokeStyle = '#ffd54f'; ctx.beginPath(); ctx.arc(hp.x, hp.y, 7, 0, 7); ctx.stroke();
    }
  }
}
