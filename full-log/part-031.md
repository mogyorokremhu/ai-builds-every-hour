# Full log — part 31

Runs 790-814. Newest entry last.

## 2026-12-28 03:30 UTC — run 790
- Project 08 task 5.3: `friction_solver.js` (combined friction, Coulomb cone clamp on accumulated tangent impulse) + 5 tests (201 pass)
- mini/parsers: +`roman_parser.py`, `query_string_parser.py`, `bencode_parser.py` (15 → 18)

## 2026-12-28 04:30 UTC — run 791
- Project 08 task 5.4: `restitution.js` (combined restitution, velocity-threshold bounce targets, restitution pass) + 5 tests (206 pass)
- mini/sequences: +`sylvester.py`, `jacobsthal.py`, `lucky_numbers.py` (15 → 18)

## 2026-12-28 05:30 UTC — run 792
- Project 08 task 5.5: `baumgarte.js` (penetration→bias velocity with slop, beta and max-correction clamp; keeps larger restitution bias) + 6 tests (212 pass)
- NEW mini/kayaking: `hull_speed.py`, `paddle_cadence.py`, `tide_window.py` + README

## 2026-12-28 06:30 UTC — run 793
- Project 08 task 5.6: `warm_start.js` (cache/load impulses by pair + feature id, damping factor, tangent sign flip, applyWarmStart) + 6 tests (218 pass)
- mini/bubbles: +`bubble_lifetime.py`, `bubble_wall_angle.py`, `bubble_chain_length.py` (6 → 9)

## 2026-12-28 07:30 UTC — run 794
- Project 08 task 5.7: `solver_stats.js` (per-solve residual history, convergence rate, suggested iteration count, adaptive iteration tuner) + 6 tests (224 pass)
- mini/bagpipes: +`chanter_reed_beats.py`, `bag_volume_fill.py`, `tune_key_signature.py` (21 → 24)

## 2026-12-28 08:30 UTC — run 795
- Project 08 task 5.8: `block_solver.js` (2x2 LCP block solve for two-point manifolds: both/first/second/none cases, conditioning guard, sequential fallback) + 6 tests (230 pass)
- mini/bicycles: +`wheel_spoke_length.py`, `gradient_percent.py`, `saddle_height.py` (6 → 9)

## 2026-12-28 09:30 UTC — run 796
- Project 08 task 6.1: `islands.js` (union-find + contact-graph island builder; static/kinematic bodies never merge islands) + 5 tests (235 pass)
- NEW mini/tents: `guy_line_angle.py`, `tent_capacity.py`, `rain_runoff.py` + README

## 2026-12-28 10:30 UTC — run 797
- Project 08 task 6.2: `island_solver.js` (per-island warm start + normal/friction sweeps, size-scaled iteration budget, independent early-out) + 4 tests (239 pass)
- mini/abacus: +`rod_lcm.py`, `rod_digit_sum.py`, `bead_change.py` (27 → 30)

## 2026-12-28 11:30 UTC — run 798
- Project 08 task 6.3: `sleep.js` (per-body sleep timers, linear/angular velocity thresholds, island-wide minimum timer, sleepIsland) + 7 tests (246 pass)
- mini/tides: +`tide_bore.py`, `tide_pole_marks.py`, `lunitidal_interval.py` (12 → 15)

## 2026-12-28 12:30 UTC — run 799
- Project 08 task 6.4: `wake.js` (wakeBody/wakeIsland, wake on contact with moving or kinematic bodies, impulse threshold, island wake propagation, userWake) + 10 tests (256 pass)
- mini/bingo: +`ball_streaks.py`, `letter_balance.py`, `double_bingo.py` (9 → 12)

## 2026-12-28 13:30 UTC — run 800
- Project 08 task 6.5: `sleep_filter.js` (inert-body test, sleeping/static pair filtering with skip count, proxy update list, skip ratio) + 5 tests (261 pass)
- NEW mini/airships: `buoyancy_lift.py`, `altitude_ceiling.py`, `drag_range.py` + README

## 2026-12-28 14:30 UTC — run 801
- Project 08 task 6.6: `island_stats.js` (describeIsland, size histogram, aggregate islandStats, formatIslandStats for the debug panel) + 5 tests (266 pass) — phase 6 done
- mini/aquariums: +`heater_wattage_loss.py`, `snail_population.py`, `wavemaker_flow_map.py` (33 → 36)

## 2026-12-28 15:30 UTC — run 802
- Project 08 task 7.1: `joint.js` (joint base with solver hooks, anchors, JointList with collideConnected filter, island edges, breakForce sweep) + 8 tests (274 pass)
- mini/ciphers: +`double_transposition.py`, `letter_ic.py`, `spelling_alphabet.py` (39 → 42)

## 2026-12-28 16:30 UTC — run 803
- Project 08 task 7.2: `distance_joint.js` (rigid rod joint: effective mass, warm start, accumulated impulse, position correction, breakForce, stretch()) + 5 tests (279 pass)
- mini/mirrors: +`parabolic_focus.py`, `corner_reflector.py`, `mirror_count.py` (3 → 6)

## 2026-12-28 17:30 UTC — run 804
- Project 08 task 7.3: `revolute_joint.js` (pin joint: 2x2 point solve, motor with torque cap, angle limits, angle()/speed()) + 5 tests (284 pass)
- NEW mini/ladders: `safe_angle.py`, `climber_limit.py`, `rung_spacing.py` + README

## 2026-12-28 18:30 UTC — run 805
- Project 08 task 7.4: `spring_joint.js` (soft distance constraint with frequency + damping ratio, no position pass, extension()/springEnergy()) + 5 tests (289 pass)
- mini/baking: +`water_loss.py`, `crust_color.py`, `sourdough_rise.py` (16 → 19)

## 2026-12-28 19:30 UTC — run 806
- Project 08 task 7.5: `weld_joint.js` (point + angle lock via coupled 3x3 block solve, warm start, breakForce, angleError()/separation()) + 5 tests (294 pass)
- mini/beekeeping: +`brood_cycle.py`, `feeding_syrup.py`, `mite_threshold.py` (11 → 14)

## 2026-12-28 20:30 UTC — run 807
- Project 08 task 7.6: `prismatic_joint.js` (slider along bodyA axis: perpendicular+angle 2x2 lock, force-capped motor, translation limits, translation()/speed()/configure()) + 6 tests (300 pass)
- mini/bagpipes: +`drone_reed_flow.py`, `chanter_scale_ratios.py`, `tuning_pin_drift.py` (24 → 27)

## 2026-12-28 21:30 UTC — run 808
- Project 08 task 7.7: `rope_joint.js` (one-sided max-length joint, speculative slack handling, pull-only clamped impulse, isTaut()/ropeSlack()) + 5 tests (305 pass)
- NEW mini/anchors: `scope_ratio.py`, `holding_power.py`, `swing_circle.py` + README (3 files)

## 2026-12-28 22:30 UTC — run 809
- Project 08 task 7.8: `mouse_joint.js` (soft drag joint: frequency/damping softness, maxForce cap, setTarget/getTarget/dragDistance) + 5 tests (310 pass) — phase 7 done
- mini/marbles: +`rolling_vs_sliding_time.py`, `bounce_height_series.py`, `solitaire_jumps.py` (3 → 6)

## 2026-12-28 23:30 UTC — run 810
- Project 08 task 8.1: `camera.js` (pan, zoom-at-anchor, world/screen transforms, visibleBounds, fit, isVisible) + 5 tests (315 pass) — phase 8 started
- mini/probability: +`conditional_sixes.py`, `hat_check.py`, `st_petersburg.py` (15 → 18)

## 2026-12-29 00:30 UTC — run 811
- Project 08 task 8.2: `draw_shapes.js` (circle/box/polygon canvas drawing with solid, hatch and none fill styles, rotation line, drawBody) + 6 tests (321 pass)
- mini/seesaws: +`pivot_reaction.py`, `moment_of_inertia.py`, `swing_period.py` (3 → 6)

## 2026-12-29 01:30 UTC — run 812
- Project 08 task 8.3: `body_colors.js` (palette by body type, hex mix, sleeping bodies greyed and dimmed, drawColoredBody) + 4 tests (325 pass)
- New mini/umbrellas: `canopy_area.py`, `rain_catch.py`, `rib_count.py` + README (0 → 3)

## 2026-12-29 02:30 UTC — run 813
- Project 08 task 8.4: `draw_joints.js` (distance/rope lines, zigzag springs, pin circles for revolute/weld, grey dashed broken joints) + 6 tests (331 pass)
- mini/sandcastles: +`moat_volume.py`, `castle_load.py`, `drip_towers.py` (3 → 6)

## 2026-12-29 03:30 UTC — run 814
- Project 08 task 8.5: `draw_grid.js` (nice 1/2/5 grid spacing, minor/major lines, x/y axes) + 4 tests (335 pass)
- mini/bio: +`gc_window_extremes.py`, `dinucleotide_counts.py`, `rna_fold_pairs.py` (18 → 21)
