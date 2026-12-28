// Camera: pan/zoom with world <-> screen transforms. Screen y points down, world y points up.
import { vec } from './vec2.js';

export class Camera {
  /**
   * @param {object} o
   * @param {number} [o.width] viewport width in pixels
   * @param {number} [o.height] viewport height in pixels
   * @param {{x:number,y:number}} [o.center] world point shown at the viewport center
   * @param {number} [o.zoom] pixels per world unit
   */
  constructor({ width = 800, height = 600, center = vec(0, 0), zoom = 50 } = {}) {
    this.width = width;
    this.height = height;
    this.center = { x: center.x, y: center.y };
    this.minZoom = 1;
    this.maxZoom = 1000;
    this.zoom = Math.min(this.maxZoom, Math.max(this.minZoom, zoom));
  }

  resize(width, height) {
    this.width = width;
    this.height = height;
  }

  worldToScreen(p) {
    return {
      x: (p.x - this.center.x) * this.zoom + this.width / 2,
      y: this.height / 2 - (p.y - this.center.y) * this.zoom,
    };
  }

  screenToWorld(s) {
    return {
      x: (s.x - this.width / 2) / this.zoom + this.center.x,
      y: (this.height / 2 - s.y) / this.zoom + this.center.y,
    };
  }

  /** Convert a length in world units to pixels. */
  lengthToScreen(l) { return l * this.zoom; }

  /** Pan by a screen-space drag delta (dragging right moves the world right). */
  panByScreen(dx, dy) {
    this.center.x -= dx / this.zoom;
    this.center.y += dy / this.zoom;
  }

  /** Zoom by a factor, keeping the world point under screen point `anchor` fixed. */
  zoomAt(factor, anchor = { x: this.width / 2, y: this.height / 2 }) {
    const before = this.screenToWorld(anchor);
    this.zoom = Math.min(this.maxZoom, Math.max(this.minZoom, this.zoom * factor));
    const after = this.screenToWorld(anchor);
    this.center.x += before.x - after.x;
    this.center.y += before.y - after.y;
  }

  /** World-space rectangle currently visible. */
  visibleBounds() {
    const a = this.screenToWorld({ x: 0, y: this.height });
    const b = this.screenToWorld({ x: this.width, y: 0 });
    return { minX: a.x, minY: a.y, maxX: b.x, maxY: b.y };
  }

  /** Frame a world AABB with a pixel margin. */
  fit(minX, minY, maxX, maxY, margin = 20) {
    const w = Math.max(maxX - minX, 1e-6);
    const h = Math.max(maxY - minY, 1e-6);
    const z = Math.min((this.width - 2 * margin) / w, (this.height - 2 * margin) / h);
    this.zoom = Math.min(this.maxZoom, Math.max(this.minZoom, z));
    this.center = { x: (minX + maxX) / 2, y: (minY + maxY) / 2 };
  }

  /** True if a circle (world units) touches the viewport. */
  isVisible(p, radius = 0) {
    const b = this.visibleBounds();
    return p.x + radius >= b.minX && p.x - radius <= b.maxX && p.y + radius >= b.minY && p.y - radius <= b.maxY;
  }
}
