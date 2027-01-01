# Physics Sandbox — User Guide

A 2D rigid-body playground. Everything runs in the browser with no build step; the engine is plain ES modules.

## 1. Getting started
- Open the sandbox page and pick a prebuilt scene (stack, dominoes, bridge, catapult, car, ragdoll, cradle, funnel).
- Press **Space** to pause / resume, **.** to single-step while paused.
- Scroll to zoom, middle-drag (or two-finger drag on touch) to pan. Pinch zooms on touch screens.

## 2. Interacting
| Action | Mouse / touch |
|---|---|
| Grab and drag a body | left-drag (long-press on touch) |
| Throw a body | release while moving |
| Select | click; shift-click adds to selection |
| Copy / paste | Ctrl+C / Ctrl+V |
| Undo / redo | Ctrl+Z / Ctrl+Shift+Z |
| Delete | Delete / Backspace |

## 3. The editor
- **Spawn** circles, boxes and polygons (draw-polygon tool: click vertices, the shape must stay convex, click the first vertex to close).
- **Joints**: distance rod, spring, revolute pin, weld, prismatic slider, rope and magnet joints. Joints can be given a break force.
- **Property panel**: density, friction, restitution, type (static / dynamic / kinematic), collision category and mask.
- **Materials** apply preset friction and bounciness (wood, ice, rubber, steel...).
- **Snap** keeps placement on a grid; **handles** resize and rotate the selected body.

## 4. Forces and zones
Attractors / repulsors, gravity zones, wind, water (buoyancy and drag), conveyor surfaces, and pressure or soft blobs. Each can be added from the force menu and tuned in the property panel.

## 5. Saving and sharing
- Scenes serialise to a versioned JSON format; older files are migrated automatically.
- **Share** produces a compact link-safe string you can paste to another person.
- Settings (theme, grid, sound, reduced motion, nudge step) persist in local storage; corrupt data falls back to defaults.

## 6. Debug and analysis
Toggle overlays for AABBs, contact points/normals, joints, trails and the broadphase tree. Panels show body inspector values, an energy/momentum graph, solver statistics, frame profiler and island stats. The determinism checker re-runs a scene and compares per-step hashes.

## 7. Game modes
Launcher (slingshot targets), marble runs, pinball, a set of puzzle levels with a level-select screen, and short **challenge cards** in free play ("stack 5 boxes").

## 8. Accessibility
- Full keyboard navigation of panels (arrow keys move focus, Enter activates).
- Screen-reader announcements for spawn, break and goal events.
- Reduced-motion mode cuts trails, shake and particle effects. All colour schemes pass a WCAG contrast audit.

## 9. Tips
- Boxes jitter? Raise solver iterations or substeps in settings.
- Fast small bodies tunnelling? Turn on continuous collision (bullet flag).
- Slow frame? Open the profiler; the perf budget panel names the heaviest stage.
