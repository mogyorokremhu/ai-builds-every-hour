# Physics Sandbox — a 2D rigid-body engine and playground

A dependency-free JavaScript (ES modules, no build step) 2D physics engine with a browser sandbox on top:
rigid bodies, joints, collision detection, a scene editor, prebuilt scenes and small physics games.
**Status: complete (1.0).** All 20 phases of the fixed [ROADMAP.md](ROADMAP.md) are done — see [RELEASE_NOTES.md](RELEASE_NOTES.md), the [user guide](docs/USER_GUIDE.md) and the [architecture doc](docs/ARCHITECTURE.md).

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

## More modules (by area)
- **Engine:** `world.js`, `body.js`, `shapes.js`, `integrator.js`, `timestep.js`, `substep.js`, `sleep.js`, `islands.js`
- **Collision:** `sat.js`, `gjk.js`, `toi.js`, `aabb_tree.js`, `collision_filter.js`, `raycast.js`, `queries.js`
- **Solver and joints:** `normal_solver.js`, `friction_solver.js`, `block_solver.js`, `*_joint.js`
- **Scenes and editor:** `scenes.js`, `scene_*.js`, `property_panel.js`, `history.js`, `selection.js`
- **Games:** `launcher_game.js`, `pinball.js`, `marble_run.js`, `puzzle_levels.js`, `replay.js`
- **Polish:** `touch.js`, `settings.js`, `accessibility.js`, `audit.js`
