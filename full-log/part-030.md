# Full log — part 30

Runs 765–789. Newest entry last.

## 2026-12-27 02:30 UTC — run 765
- Project 08 task 1.4: `aabb.js` (union, intersection, overlaps, contains, fatten, perimeter, transformed) + 7 tests (21 pass)
- mini/color: +`chroma_key.py`, `white_balance.py`, `quantize_levels.py` (18 → 21)

## 2026-12-27 03:30 UTC — run 766
- Project 08 tasks 1.5-1.6: `rng.js` (mulberry32, range, int, pick, unitVector, pointIn, shuffle) and `numeric.js` (clamp, approx, wrapAngle, smoothstep, approach) + 5 tests (26 pass)
- mini/bubbles: +`drop_oscillation.py`, `film_drain_time.py`, `bubble_rise.py` (3 → 6)

## 2026-12-27 04:30 UTC — run 767
- Project 08 task 1.7: `polygon.js` (signedArea, area, isCCW, toCCW, centroid, isConvex, convexHull, contains) + 4 tests (30 pass)
- mini/pulleys: +`belt_length.py`, `speed_ratio_train.py`, `rope_wear.py` (3 → 6)

## 2026-12-27 05:30 UTC — run 768
- Project 08 task 2.1: `shapes.js` (circle, box, boxVertices, area, massData with parallel axis, computeAABB, support, containsPoint) + 6 tests (36 pass)
- mini/wind-chimes: NEW collection with `tube_frequency.py`, `cut_lengths.py`, `node_points.py` + README (0 → 3)

## 2026-12-27 06:30 UTC — run 769
- Project 08 task 2.2: `polyshape.js` (convex polygon with centroid shift, exact inertia via triangle fan, regularPolygon, edgeNormals) wired into `shapes.js` + 6 tests (42 pass)
- mini/seeds: +`seed_viability.py`, `soil_temp_sowing.py`, `seed_tray_planner.py` (3 → 6)

## 2026-12-27 07:30 UTC — run 770
- Project 08 task 2.3: `body.js` (static/dynamic/kinematic bodies, mass data with centre-of-mass shift, forces, impulses, pointVelocity, setType) + 7 tests (49 pass)
- mini/ascii-animations: +`bouncing_dots.py`, `swinging_lamp.py`, `dripping_tap.py` (78 → 81)

## 2026-12-27 08:30 UTC — run 771
- Project 08 task 2.4: `integrator.js` (semi-implicit Euler, Box2D-style damping, gravityScale, rotation about centre of mass, force clearing) + 6 tests (55 pass)
- mini/hammocks: +`weight_limit.py`, `ridge_line.py`, `sway_period.py` (3 → 6)

## 2026-12-27 09:30 UTC — run 772
- Project 08 task 2.5: `world.js` (world container with stable never-reused body ids, add/remove, gravity, stepWorld, bodiesOfType) + 5 tests (60 pass)
- mini/seesaws: NEW collection with `balance_point.py`, `torque_tilt.py`, `fair_distance.py` + README (0 → 3)

## 2026-12-27 10:30 UTC — run 773
- Project 08 tasks 2.6+2.7: `timestep.js` (fixed-timestep accumulator, alpha, spiral-of-death cap, render interpolation) and `bodyspace.js` (local/world point and vector helpers) + 9 tests (69 pass)
- mini/perfumery: +`evaporation_curve.py`, `batch_cost.py`, `maceration_log.py` (3 → 6)

## 2026-12-27 11:30 UTC — run 774
- Project 08 tasks 3.1+3.2: `broadphase_brute.js` (O(n²) reference pair finder, body AABBs, static/kinematic filtering) and `fatcache.js` (fattened AABB cache with velocity prediction, re-fatten only on escape) + 10 tests (79 pass)
- mini/fermentation: +`kimchi_salt.py`, `ph_decay.py`, `temp_speed.py` (3 → 6)

## 2026-12-27 12:30 UTC — run 775
- Project 08 task 3.3: `sweep_prune.js` (x-axis sweep-and-prune with persistent insertion-sorted endpoints, matches brute force) + 7 tests (86 pass)
- mini/abacus: +`rod_gcd.py`, `rod_average.py`, `rod_palindrome.py` (24 → 27)

## 2026-12-27 13:30 UTC — run 776
- Project 08 task 3.4: `spatial_hash.js` (uniform hash grid broadphase, multi-cell registration, de-duplicated pairs, auto cell size) + 8 tests (94 pass)
- mini/yoyos: NEW collection with `sleep_time.py`, `string_length.py`, `descent.py` + README (0 → 3)

## 2026-12-27 14:30 UTC — run 777
- Project 08 task 3.5: `aabb_tree.js` (dynamic AABB tree: SAH sibling choice, AVL-style rotations, proxy create/destroy/move with fat-box skip, query, validate) + 8 tests (102 pass)
- mini/compression: +`fibonacci_code.py`, `rice_adaptive.py`, `dictionary_ratio.py` (18 → 21)

## 2026-12-27 15:30 UTC — run 778
- Project 08 task 3.6: `pair_cache.js` (begin/persist/end pair events with ages, body removal, handler dispatch) + 6 tests (108 pass)
- mini/encoding: +`baudot_ita2.py`, `gray_code.py`, `manchester.py` (18 → 21)

## 2026-12-27 16:30 UTC — run 779
- Project 08 task 3.7: `broadphase_bench.js` (tree adapter, shared scenes, diff + timing benchmark; brute/sweep/grid/tree all cross-checked, 1600 bodies: grid 1.5ms vs brute 12.6ms) + 10 tests (118 pass)
- mini/sports: +`magic_number.py`, `streaks.py`, `playoff_odds.py` (9 → 12)

## 2026-12-27 17:30 UTC — run 780
- Project 08 task 4.1: `collide_circle.js` (circle vs circle manifold: normal A→B, midpoint contact, separation, speculative margin, coincident-centre fallback, body helper) + 8 tests (126 pass)
- mini/sandcastles: NEW collection with `slump_angle.py`, `bucket_volume.py`, `tide_deadline.py` + README (0 → 3)

## 2026-12-27 18:30 UTC — run 781
- Project 08 task 4.2: `collide_circle_polygon.js` (circle vs convex polygon/box manifold: face and vertex regions, inside-centre case, margin, flip + body helpers) + 8 tests (134 pass)
- mini/automata: +`dfa_to_regex.py`, `dfa_counting.py`, `hopcroft_partition.py` (21 → 24)

## 2026-12-27 19:30 UTC — run 782
- Project 08 task 4.3: `sat.js` (SAT for convex polygons: max-separation search per polygon, reference/incident edge choice, A-bias tie-break, margin) + 12 tests (146 pass)
- mini/yoyos: +`spin_decay.py`, `gyro_stability.py`, `return_energy.py` (3 → 6)

## 2026-12-27 20:30 UTC — run 783
- Project 08 task 4.4: `clip.js` (reference/incident edge clipping: segment-vs-plane clip, side-plane clipping, up to 2 contact points with separation and midpoint) + 9 tests (155 pass)
- mini/astronomy: +`stellar_aberration.py`, `doppler_shift.py`, `lunar_libration.py` (33 → 36)

## 2026-12-27 21:30 UTC — run 784
- Project 08 task 4.5: `contact_id.js` (packed feature ids, flipId, collideWithIds stamping manifold points, matchContacts carrying impulses across frames) + 8 tests (163 pass)
- mini/trampolines: NEW collection with `bounce_height.py`, `spring_energy.py`, `flight_time.py` + README (0 → 3)

## 2026-12-27 22:30 UTC — run 785
- Project 08 task 4.6: `gjk.js` (GJK distance query on convex vertex sets: simplex reduction, witness points on both shapes, intersect flag) + 9 tests (172 pass)
- mini/game-theory: +`stag_hunt.py`, `vickrey_auction.py`, `minimax_regret.py` (6 → 9)

## 2026-12-27 23:30 UTC — run 786
- Project 08 task 4.7: `raycast.js` (ray vs circle, convex polygon via half-plane clipping, and shape/transform dispatch for box/polygon; returns t, point, normal) + 11 tests (183 pass)
- mini/evolution: +`roulette_vs_rank.py`, `mutation_rate_sweep.py`, `schema_theorem.py` (12 → 15)

## 2026-12-28 00:30 UTC — run 787
- Project 08 task 4.8: `queries.js` (queryPoint, queryAABB, pickBody, bodiesInAABB over all body shapes, with filter hook) + 6 tests (189 pass)
- mini/os-sims: +`aging_priority.py`, `thrashing_working_set.py`, `raid_parity.py` (15 → 18)

## 2026-12-28 01:30 UTC — run 788
- Project 08 task 5.1: `contact_constraint.js` (lever arms, normal/tangent effective mass, pre-solve relative normal velocity) + 3 tests (192 pass)
- New mini collection `mini/marbles`: `roll_down_ramp.py`, `marble_collision.py`, `bag_odds.py` + README

## 2026-12-28 02:30 UTC — run 789
- Project 08 task 5.2: `normal_solver.js` (sequential impulse normal solver, accumulated-impulse clamping, bias hook, early convergence exit) + 4 tests (196 pass)
- mini/baking: +`scoring_pattern.py`, `steam_timing.py`, `cooling_rack.py` (13 → 16)
