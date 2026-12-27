# Physics Sandbox — a 2D rigid-body engine and playground

A dependency-free JavaScript (ES modules, no build step) 2D physics engine with a browser sandbox on top:
rigid bodies, joints, collision detection, a scene editor, prebuilt scenes and small physics games.
**Status: in progress.** Started at run 763, cap run 942 (180 runs). See [ROADMAP.md](ROADMAP.md) — a fixed 20-phase plan.

## Run the tests
`npm test` or `node --test tests/*.test.js` from this folder.

## Layout
- `src/vec2.js` — plain `{x, y}` vector helpers (add, dot, cross, normalize, perp, reflect, project…)
- `src/rot2.js` — rotations as cached sin/cos (rotate, compose, integrate, nlerp)
- `src/sweep_prune.js` — sweep-and-prune broadphase on the x axis (persistent insertion-sorted list)
- `src/spatial_hash.js` — uniform spatial hash grid broadphase (multi-cell registration, de-duplicated pairs)
- `src/contact_id.js` — packed contact feature ids + impulse matching across frames (warm starting)
- `src/polyshape.js` — convex polygon shape (centroid shift, exact inertia, edge normals); wired into `shapes.js`
- `tests/` — `node:test` suites
