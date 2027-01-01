# Physics Sandbox — Architecture

Dependency-free ES modules. Pure logic lives in `src/` and never touches the DOM; rendering takes any
CanvasRenderingContext2D-like object, so everything is testable with `node --test`.

## Layers (bottom to top)
1. **Math** — `vec2`, `rot2` (cached sin/cos), `transform`, `aabb`, `numeric`, `rng` (seeded).
2. **Bodies and shapes** — `body`, `shapes`, `polyshape`, `compound`, `materials`, `rounded`, `sensor_shapes`.
   Bodies are static, dynamic or kinematic; mass data is derived from shapes and density.
3. **Broadphase** — `sweep_prune`, `spatial_hash`, `aabb_tree` (fattened leaves) and `broadphase_brute` as the reference. `pair_cache` and `collision_filter` prune pairs.
4. **Narrowphase** — `collide_circle`, `collide_circle_polygon`, `sat` + `clip` for polygons, `gjk` and `toi` for distance and continuous collision. Manifolds are `{normal, points:[{point, separation}]}`; `contact_id` packs feature ids for warm starting.
5. **Solver** — sequential impulses: `contact_constraint` setup, `normal_solver`, `friction_solver`, `block_solver` (two-point LCP), `baumgarte` / `speculative` position handling, `warm_start`. `islands` + `island_solver` split the world; `sleep` removes resting islands.
6. **Joints** — `distance_joint`, `spring_joint`, `revolute_joint`, `weld_joint`, `prismatic_joint`, `rope_joint`, `mouse_joint`, `magnet_joints`, with `joint_breaking`.
7. **World** — `world.js` owns bodies, joints and the step pipeline; `timestep` (fixed step with accumulator) and `substep` drive it.
8. **Step pipeline** — integrate velocities (forces, gravity zones, wind, water, attractors) → broadphase → narrowphase → build constraints → warm start → iterate velocity solve → integrate positions → position correction / TOI → sleep update → contact events.
9. **Scenes and files** — `scenes`, `scene_*` builders, `scene_schema`, `scene_serialize` / `scene_deserialize`, `scene_migrate`, `scene_share`.
10. **Editor and interaction** — `selection`, `history` (undo/redo commands), `clipboard`, `snap`, `handles`, `drag`, `picking`, `joint_tool`, `draw_polygon`, `property_panel`, `touch`, `keys`.
11. **Rendering** — `camera`, `draw_shapes`, `draw_joints`, `draw_grid`, `draw_debug`, `trails`, `particles`, `render_loop`.
12. **Analysis and tooling** — `energy_graph`, `body_inspector`, `solver_stats`, `frame_profiler`, `perf_budget`, `determinism_checker`, `state_hash`, `bench_scenes`, `tunneling_suite`.
13. **Games and polish** — `launcher_game`, `marble_run`, `pinball`, `puzzle_levels`, `level_select`, `challenge_cards`, `settings`, `accessibility`.

## Design decisions
- **Determinism**: fixed time step, seeded PRNG, stable constraint ordering (`constraint_order`). `state_hash` proves two runs match.
- **No hidden globals**: modules export functions and small classes; the world is passed explicitly.
- **Testability**: drawing and storage are injected, so tests use mock contexts and in-memory stores.
- **Performance**: optional typed-array storage (`body_store`), cache-friendly ordering, manifold pooling (`manifold_pool`), and a per-stage budget (`perf_budget`).
- **Stability first**: warm starting, block solver and sleeping matter more than raw speed; benchmarks guard regressions.

## Adding a feature
1. Write the pure module in `src/`; keep DOM access out.
2. Add a `tests/<name>.test.js` using `node:test`.
3. Hook it into `world.js` (if simulation) or the render loop (if visual).
4. Note it in the README layout and tick the roadmap.
