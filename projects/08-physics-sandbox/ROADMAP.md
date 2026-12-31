# Roadmap — Physics Sandbox

FIXED plan: 20 phases. Never add phases or tasks; only tick boxes. Started at run 763, cap run 942 (180 runs).

## Phase 1 — Math foundations
- [x] 1.1 Vec2 library (add, sub, dot, cross, lerp, normalize, perp)
- [x] 1.2 Rot2 rotation type (angle, sin/cos cache, rotate, inverse)
- [x] 1.3 Transform (position + rotation): apply, inverse, compose
- [x] 1.4 AABB type: union, overlap, contains, fatten, perimeter
- [x] 1.5 Seeded RNG (mulberry32) and helpers: range, pick, unit-vector
- [x] 1.6 Numeric helpers: clamp, approx-equal, wrap-angle, smoothstep
- [x] 1.7 Polygon utilities: area, centroid, winding check, convex hull

## Phase 2 — Bodies and shapes
- [x] 2.1 Shape types: circle and box with area/inertia formulas
- [x] 2.2 Convex polygon shape with centroid shift and inertia
- [x] 2.3 Body class: static, dynamic, kinematic, mass data
- [x] 2.4 Semi-implicit Euler integrator with damping
- [x] 2.5 World container: add/remove bodies, gravity, stable ids
- [x] 2.6 Fixed-timestep accumulator with interpolation alpha
- [x] 2.7 Body transform helpers: local/world points and vectors

## Phase 3 — Broadphase
- [x] 3.1 Brute-force pair finder (reference implementation)
- [x] 3.2 Fattened AABB cache per body
- [x] 3.3 Sweep-and-prune on x axis
- [x] 3.4 Uniform spatial hash grid
- [x] 3.5 Dynamic AABB tree with insert/remove/rotate
- [x] 3.6 Pair cache with begin/persist/end pair events
- [x] 3.7 Broadphase benchmark and cross-check tests

## Phase 4 — Narrowphase
- [x] 4.1 Circle vs circle manifold
- [x] 4.2 Circle vs polygon manifold
- [x] 4.3 SAT for convex polygons: find best axes
- [x] 4.4 Reference/incident edge clipping for polygon contact points
- [x] 4.5 Contact feature ids for matching across frames
- [x] 4.6 GJK distance query
- [x] 4.7 Raycast against circle, box and polygon
- [x] 4.8 Point and AABB overlap queries on the world

## Phase 5 — Contact solver
- [x] 5.1 Contact constraint setup (normal, tangent, effective mass)
- [x] 5.2 Sequential impulse normal solver with accumulated clamping
- [x] 5.3 Coulomb friction with combined friction coefficients
- [x] 5.4 Restitution with velocity threshold
- [x] 5.5 Baumgarte position correction and slop
- [x] 5.6 Warm starting from previous-frame impulses
- [x] 5.7 Iteration count tuning and solver stats
- [x] 5.8 Block solver for two-point manifolds

## Phase 6 — Islands and sleeping
- [x] 6.1 Contact graph and union-find island builder
- [x] 6.2 Per-island solving
- [x] 6.3 Sleep timers and velocity thresholds
- [x] 6.4 Waking on contact, impulse or user action
- [x] 6.5 Sleep-aware broadphase skipping
- [x] 6.6 Island statistics for the debug panel

## Phase 7 — Joints
- [x] 7.1 Joint base class and solver hooks
- [x] 7.2 Distance joint (rod)
- [x] 7.3 Revolute (pin) joint with motor and angle limits
- [x] 7.4 Spring joint with frequency and damping ratio
- [x] 7.5 Weld joint
- [x] 7.6 Prismatic (slider) joint with motor and translation limits
- [x] 7.7 Rope joint (max length)
- [x] 7.8 Mouse joint for dragging

## Phase 8 — Canvas renderer
- [x] 8.1 Camera: pan, zoom, world/screen transforms
- [x] 8.2 Draw circles, boxes and polygons with fill styles
- [x] 8.3 Body colors by type and sleeping state
- [x] 8.4 Draw joints (lines, springs, pins)
- [x] 8.5 Grid and axes backdrop
- [x] 8.6 Device-pixel-ratio aware resize and redraw loop
- [x] 8.7 Trails and motion-blur toggle

## Phase 9 — Interaction
- [x] 9.1 Mouse picking via point query
- [x] 9.2 Drag bodies with mouse joint
- [x] 9.3 Spawn tool: click to drop shapes
- [x] 9.4 Throw tool: drag to set velocity
- [x] 9.5 Pause, single-step and slow-motion controls
- [x] 9.6 Keyboard shortcuts and help overlay

## Phase 10 — Prebuilt scenes
- [x] 10.1 Scene registry and loader
- [x] 10.2 Box stack and pyramid
- [x] 10.3 Domino run
- [x] 10.4 Newton's cradle
- [x] 10.5 Chain and bridge
- [x] 10.6 Ragdoll
- [x] 10.7 Car with wheel joints
- [x] 10.8 Catapult
- [x] 10.9 Dropping shapes funnel

## Phase 11 — Scene format
- [x] 11.1 Scene JSON schema and validator
- [x] 11.2 Serialize world to JSON
- [x] 11.3 Deserialize JSON to world
- [x] 11.4 Round-trip determinism tests
- [x] 11.5 Share scene via URL hash (compressed)
- [x] 11.6 Import/export scene file in the browser
- [x] 11.7 Scene migration by version number

## Phase 12 — Editor
- [x] 12.1 Selection model and highlight
- [x] 12.2 Move, rotate and scale handles
- [x] 12.3 Draw polygon tool with convex check
- [x] 12.4 Property panel (mass, friction, restitution, type)
- [x] 12.5 Joint creation tool
- [x] 12.6 Undo/redo command stack
- [x] 12.7 Snap to grid and alignment guides
- [x] 12.8 Multi-select and copy/paste

## Phase 13 — Materials and forces
- [x] 13.1 Material presets (rubber, wood, ice, steel, wool)
- [x] 13.2 Gravity zones and global gravity direction
- [x] 13.3 Wind force field
- [x] 13.4 Radial attractors and repulsors
- [x] 13.5 Buoyancy and fluid drag in water regions
- [x] 13.6 Conveyor surfaces (surface velocity)
- [x] 13.7 Magnet joints between tagged bodies

## Phase 14 — Events and filtering
- [x] 14.1 Collision category/mask filters
- [x] 14.2 Contact begin/end event callbacks
- [x] 14.3 Sensor (trigger) shapes
- [x] 14.4 Pre-solve hooks for one-way platforms
- [x] 14.5 Joint breaking force threshold
- [x] 14.6 Impact sound via WebAudio from impulse
- [x] 14.7 Event log panel

## Phase 15 — Stability and CCD
- [x] 15.1 Tunneling test suite
- [x] 15.2 Substepping option
- [x] 15.3 Time-of-impact for fast circles (conservative advancement)
- [x] 15.4 Speculative contacts
- [x] 15.5 Deterministic stepping hash and replay test
- [x] 15.6 Stacking stability benchmarks

## Phase 16 — Compound and soft bodies
- [x] 16.1 Compound bodies from several shapes
- [x] 16.2 Rounded shapes and capsules
- [x] 16.3 Spring-mass soft blob
- [x] 16.4 Cloth grid with pinned corners
- [x] 16.5 Particle emitter with simple collisions
- [x] 16.6 Soft body pressure model

## Phase 17 — Debug and analysis
- [ ] 17.1 Draw AABBs, contacts and normals
- [ ] 17.2 Energy and momentum graph
- [ ] 17.3 Frame profiler with per-stage timings
- [ ] 17.4 Body inspector
- [ ] 17.5 Broadphase tree visualisation
- [ ] 17.6 Step-by-step solver trace
- [ ] 17.7 Determinism checker UI

## Phase 18 — Performance
- [ ] 18.1 Benchmark scenes with fixed seeds
- [ ] 18.2 Typed-array body storage experiment
- [ ] 18.3 Object pooling for manifolds and contacts
- [ ] 18.4 Cache-friendly constraint ordering
- [ ] 18.5 Reach 1000 bodies at 60 fps benchmark
- [ ] 18.6 Perf regression test with budgets

## Phase 19 — Game modes
- [ ] 19.1 Launcher game (slingshot knock-down)
- [ ] 19.2 Pinball table
- [ ] 19.3 Marble run builder
- [ ] 19.4 Physics puzzle levels with goals
- [ ] 19.5 Level select and star scores
- [ ] 19.6 Sandbox challenge cards
- [ ] 19.7 Replay recording and playback

## Phase 20 — Polish and wrap-up
- [ ] 20.1 Touch support and mobile layout
- [ ] 20.2 Settings panel and persistence
- [ ] 20.3 Accessibility pass (keyboard, contrast, reduced motion)
- [ ] 20.4 User guide and architecture doc
- [ ] 20.5 Final audit of tests and benchmarks
- [ ] 20.6 Release notes and README completion
