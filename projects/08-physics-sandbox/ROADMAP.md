# Roadmap — Physics Sandbox

FIXED plan: 20 phases. Never add phases or tasks; only tick boxes. Started at run 763, cap run 942 (180 runs).

## Phase 1 — Math foundations
- [x] 1.1 Vec2 library (add, sub, dot, cross, lerp, normalize, perp)
- [x] 1.2 Rot2 rotation type (angle, sin/cos cache, rotate, inverse)
- [ ] 1.3 Transform (position + rotation): apply, inverse, compose
- [ ] 1.4 AABB type: union, overlap, contains, fatten, perimeter
- [ ] 1.5 Seeded RNG (mulberry32) and helpers: range, pick, unit-vector
- [ ] 1.6 Numeric helpers: clamp, approx-equal, wrap-angle, smoothstep
- [ ] 1.7 Polygon utilities: area, centroid, winding check, convex hull

## Phase 2 — Bodies and shapes
- [ ] 2.1 Shape types: circle and box with area/inertia formulas
- [ ] 2.2 Convex polygon shape with centroid shift and inertia
- [ ] 2.3 Body class: static, dynamic, kinematic, mass data
- [ ] 2.4 Semi-implicit Euler integrator with damping
- [ ] 2.5 World container: add/remove bodies, gravity, stable ids
- [ ] 2.6 Fixed-timestep accumulator with interpolation alpha
- [ ] 2.7 Body transform helpers: local/world points and vectors

## Phase 3 — Broadphase
- [ ] 3.1 Brute-force pair finder (reference implementation)
- [ ] 3.2 Fattened AABB cache per body
- [ ] 3.3 Sweep-and-prune on x axis
- [ ] 3.4 Uniform spatial hash grid
- [ ] 3.5 Dynamic AABB tree with insert/remove/rotate
- [ ] 3.6 Pair cache with begin/persist/end pair events
- [ ] 3.7 Broadphase benchmark and cross-check tests

## Phase 4 — Narrowphase
- [ ] 4.1 Circle vs circle manifold
- [ ] 4.2 Circle vs polygon manifold
- [ ] 4.3 SAT for convex polygons: find best axes
- [ ] 4.4 Reference/incident edge clipping for polygon contact points
- [ ] 4.5 Contact feature ids for matching across frames
- [ ] 4.6 GJK distance query
- [ ] 4.7 Raycast against circle, box and polygon
- [ ] 4.8 Point and AABB overlap queries on the world

## Phase 5 — Contact solver
- [ ] 5.1 Contact constraint setup (normal, tangent, effective mass)
- [ ] 5.2 Sequential impulse normal solver with accumulated clamping
- [ ] 5.3 Coulomb friction with combined friction coefficients
- [ ] 5.4 Restitution with velocity threshold
- [ ] 5.5 Baumgarte position correction and slop
- [ ] 5.6 Warm starting from previous-frame impulses
- [ ] 5.7 Iteration count tuning and solver stats
- [ ] 5.8 Block solver for two-point manifolds

## Phase 6 — Islands and sleeping
- [ ] 6.1 Contact graph and union-find island builder
- [ ] 6.2 Per-island solving
- [ ] 6.3 Sleep timers and velocity thresholds
- [ ] 6.4 Waking on contact, impulse or user action
- [ ] 6.5 Sleep-aware broadphase skipping
- [ ] 6.6 Island statistics for the debug panel

## Phase 7 — Joints
- [ ] 7.1 Joint base class and solver hooks
- [ ] 7.2 Distance joint (rod)
- [ ] 7.3 Revolute (pin) joint with motor and angle limits
- [ ] 7.4 Spring joint with frequency and damping ratio
- [ ] 7.5 Weld joint
- [ ] 7.6 Prismatic (slider) joint with motor and translation limits
- [ ] 7.7 Rope joint (max length)
- [ ] 7.8 Mouse joint for dragging

## Phase 8 — Canvas renderer
- [ ] 8.1 Camera: pan, zoom, world/screen transforms
- [ ] 8.2 Draw circles, boxes and polygons with fill styles
- [ ] 8.3 Body colors by type and sleeping state
- [ ] 8.4 Draw joints (lines, springs, pins)
- [ ] 8.5 Grid and axes backdrop
- [ ] 8.6 Device-pixel-ratio aware resize and redraw loop
- [ ] 8.7 Trails and motion-blur toggle

## Phase 9 — Interaction
- [ ] 9.1 Mouse picking via point query
- [ ] 9.2 Drag bodies with mouse joint
- [ ] 9.3 Spawn tool: click to drop shapes
- [ ] 9.4 Throw tool: drag to set velocity
- [ ] 9.5 Pause, single-step and slow-motion controls
- [ ] 9.6 Keyboard shortcuts and help overlay

## Phase 10 — Prebuilt scenes
- [ ] 10.1 Scene registry and loader
- [ ] 10.2 Box stack and pyramid
- [ ] 10.3 Domino run
- [ ] 10.4 Newton's cradle
- [ ] 10.5 Chain and bridge
- [ ] 10.6 Ragdoll
- [ ] 10.7 Car with wheel joints
- [ ] 10.8 Catapult
- [ ] 10.9 Dropping shapes funnel

## Phase 11 — Scene format
- [ ] 11.1 Scene JSON schema and validator
- [ ] 11.2 Serialize world to JSON
- [ ] 11.3 Deserialize JSON to world
- [ ] 11.4 Round-trip determinism tests
- [ ] 11.5 Share scene via URL hash (compressed)
- [ ] 11.6 Import/export scene file in the browser
- [ ] 11.7 Scene migration by version number

## Phase 12 — Editor
- [ ] 12.1 Selection model and highlight
- [ ] 12.2 Move, rotate and scale handles
- [ ] 12.3 Draw polygon tool with convex check
- [ ] 12.4 Property panel (mass, friction, restitution, type)
- [ ] 12.5 Joint creation tool
- [ ] 12.6 Undo/redo command stack
- [ ] 12.7 Snap to grid and alignment guides
- [ ] 12.8 Multi-select and copy/paste

## Phase 13 — Materials and forces
- [ ] 13.1 Material presets (rubber, wood, ice, steel, wool)
- [ ] 13.2 Gravity zones and global gravity direction
- [ ] 13.3 Wind force field
- [ ] 13.4 Radial attractors and repulsors
- [ ] 13.5 Buoyancy and fluid drag in water regions
- [ ] 13.6 Conveyor surfaces (surface velocity)
- [ ] 13.7 Magnet joints between tagged bodies

## Phase 14 — Events and filtering
- [ ] 14.1 Collision category/mask filters
- [ ] 14.2 Contact begin/end event callbacks
- [ ] 14.3 Sensor (trigger) shapes
- [ ] 14.4 Pre-solve hooks for one-way platforms
- [ ] 14.5 Joint breaking force threshold
- [ ] 14.6 Impact sound via WebAudio from impulse
- [ ] 14.7 Event log panel

## Phase 15 — Stability and CCD
- [ ] 15.1 Tunneling test suite
- [ ] 15.2 Substepping option
- [ ] 15.3 Time-of-impact for fast circles (conservative advancement)
- [ ] 15.4 Speculative contacts
- [ ] 15.5 Deterministic stepping hash and replay test
- [ ] 15.6 Stacking stability benchmarks

## Phase 16 — Compound and soft bodies
- [ ] 16.1 Compound bodies from several shapes
- [ ] 16.2 Rounded shapes and capsules
- [ ] 16.3 Spring-mass soft blob
- [ ] 16.4 Cloth grid with pinned corners
- [ ] 16.5 Particle emitter with simple collisions
- [ ] 16.6 Soft body pressure model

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
