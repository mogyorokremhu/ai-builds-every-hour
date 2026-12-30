// Multi-select helpers and copy/paste for the editor (task 12.8).
// Copy stores serialized bodies (relative to the selection centre); paste creates fresh bodies
// with new ids at an offset, and returns an undoable command for History.
import { serializeBody } from './scene_serialize.js';
import { deserializeBody } from './scene_deserialize.js';
import { addBody, removeBody, getBody } from './world.js';
import { bodyBounds } from './selection.js';

/** Select every body whose bounds intersect the world-space rectangle (marquee select). */
export function marqueeSelect(sel, world, rect, { additive = false } = {}) {
  const x0 = Math.min(rect.x0, rect.x1), x1 = Math.max(rect.x0, rect.x1);
  const y0 = Math.min(rect.y0, rect.y1), y1 = Math.max(rect.y0, rect.y1);
  if (!additive) sel.clear();
  let n = 0;
  for (const b of world.bodies) {
    const a = bodyBounds(b);
    if (!a) continue;
    if (a.max.x >= x0 && a.min.x <= x1 && a.max.y >= y0 && a.min.y <= y1) { sel.add(b.id); n++; }
  }
  return n;
}

/** Select every body in the world. */
export function selectAll(sel, world) { for (const b of world.bodies) sel.add(b.id); return sel.size; }

/** Invert the selection. */
export function invertSelection(sel, world) {
  const keep = new Set(sel.ids);
  sel.clear();
  for (const b of world.bodies) if (!keep.has(b.id)) sel.add(b.id);
  return sel.size;
}

/** Copy the selected bodies into a clipboard object (null when nothing is selected). */
export function copySelection(sel, world) {
  const bodies = sel.list().map((id) => getBody(world, id)).filter(Boolean);
  if (!bodies.length) return null;
  let cx = 0, cy = 0;
  for (const b of bodies) { cx += b.xf.p.x; cy += b.xf.p.y; }
  cx /= bodies.length; cy /= bodies.length;
  const items = bodies.map((b) => {
    const s = serializeBody(b);
    delete s.id;
    s.position = { x: s.position.x - cx, y: s.position.y - cy };
    return s;
  });
  return { version: 1, items };
}

/** Cut = copy + a command that deletes the bodies (undo re-adds them). */
export function cutCommand(sel, world) {
  const clip = copySelection(sel, world);
  if (!clip) return null;
  const ids = sel.list();
  let saved = [];
  return {
    clip,
    cmd: {
      label: 'Cut',
      redo() { saved = ids.map((id) => getBody(world, id)).filter(Boolean); for (const b of saved) removeBody(world, b); sel.clear(); },
      undo() { for (const b of saved) addBody(world, b); sel.clear(); for (const b of saved) sel.add(b.id); },
    },
  };
}

/** Build a paste command placing the clipboard centre at `at` ({x,y}). Selects the new bodies. */
export function pasteCommand(clip, world, sel, at = { x: 0, y: 0 }) {
  if (!clip || !clip.items?.length) return null;
  let made = [];
  return {
    label: `Paste ${clip.items.length}`,
    redo() {
      made = clip.items.map((it) => {
        const b = deserializeBody({ ...it, position: { x: it.position.x + at.x, y: it.position.y + at.y } });
        return addBody(world, b);
      });
      sel.clear(); for (const b of made) sel.add(b.id);
    },
    undo() { for (const b of made) removeBody(world, b); sel.clear(); },
    get ids() { return made.map((b) => b.id); },
  };
}

/** Duplicate = copy + paste at a small offset. */
export function duplicateCommand(sel, world, offset = { x: 0.5, y: -0.5 }) {
  const clip = copySelection(sel, world);
  if (!clip) return null;
  let cx = 0, cy = 0;
  const bodies = sel.list().map((id) => getBody(world, id)).filter(Boolean);
  for (const b of bodies) { cx += b.xf.p.x; cy += b.xf.p.y; }
  const at = { x: cx / bodies.length + offset.x, y: cy / bodies.length + offset.y };
  const cmd = pasteCommand(clip, world, sel, at);
  cmd.label = 'Duplicate';
  return cmd;
}
