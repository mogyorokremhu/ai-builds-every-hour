# Full log — part 34

Runs 865–889. Newest entry last.

## 2026-12-31 06:30 UTC — run 865
- Project 08 task 15.5: `state_hash.js` (FNV-1a over float bit patterns, hashWorld, recordHashes, verifyReplay) + 8 tests (599 pass); replay of 300 steps with scripted inputs is bit-identical
- mini/paper-airplanes: +`stall_speed.py`, `range_vs_angle.py`, `paper_choice.py` (3 → 6)

## 2026-12-31 07:30 UTC — run 866
- Project 08 task 15.6: `stack_bench.js` (stack/pyramid benchmarks with drift, sink, energy and settle step, injectable stepFn, pinnedStep reference, maxStableStack, text report) + 7 tests (606 pass); plain stepWorld has no contacts so it scores unstable as the baseline — Phase 15 complete
- mini/anchors: +`bottom_scope_depth.py`, `chain_snub.py`, `anchor_watch_alarm.py` (8 → 11)

## 2026-12-31 08:30 UTC — run 867
- Project 08 task 16.1: `compound.js` (createCompound from offset/rotated/per-density parts, placeShape, partMasses, partAt, dumbbell/tee/cross builders) + 7 tests (613 pass)
- mini/abacus: +`rod_quarter.py`, `bead_odometer.py`, `rod_even_odd.py` (43 → 46)

## 2026-12-31 09:30 UTC — run 868
- Project 08 task 16.2: `rounded.js` (roundedBox, capsule polygons with arc segments, exact createCapsuleBody compound, area-error helper) + 6 tests (619 pass)
- mini/stilts (new collection): `balance_margin.py`, `stride_length.py`, `fall_height.py` + README

## 2026-12-31 10:30 UTC — run 869
- Project 08 task 16.3: `soft_blob.js` (ring + hub spring-mass blob with rim/spoke/brace springs, damping, floor bounce, area/center/kinetic helpers) + 5 tests (624 pass)
- mini/bagpipes: +`chanter_hole_gaps.py`, `bag_squeeze_rate.py`, `reed_moisture_swab.py` (27 → 30)

## 2026-12-31 11:30 UTC — run 870
- Project 08 task 16.4: `cloth.js` (pinned-corner/top spring-mass cloth with structural, shear and bend springs, pinPoint, maxStretch, tearAt) + 7 tests (631 pass)
- mini/math-art: +`ulam_spiral_ascii.py`, `chaos_game_triangle_ascii.py`, `rule30_pyramid_ascii.py` (21 → 24)

## 2026-12-31 12:30 UTC — run 871
- Project 08 task 16.5: `particles.js` (seeded emitter with spread/speed jitter, floor, wall and static-circle collisions, life fade, max cap) + 8 tests (639 pass)
- mini/tarot: +`major_streaks.py`, `suit_cycle.py`, `court_odds.py` (9 → 12)

## 2026-12-31 13:30 UTC — run 872
- Project 08 task 16.6: `pressure_blob.js` (gas-pressure soft body: P=n/V ring forces, pump/vent, edge springs, floor) + 5 tests (644 pass)
- mini/thermometers: new collection with `celsius_fahrenheit_kelvin.py`, `mercury_expansion.py`, `thermistor_beta.py` + README

## 2026-12-31 14:30 UTC — run 873
- Project 08 task 17.1: `draw_debug.js` (body AABB rectangles with sleeping bodies greyed, contact dots and normal lines, flag-driven drawDebug) + 5 tests (649 pass)
- mini/abacus: +`rod_cube.py`, `rod_tens_complement_digit.py`, `bead_ratio.py` (46 → 49)

## 2026-12-31 15:30 UTC — run 874
- Project 08 task 17.2: `energy_graph.js` (kinetic/potential/total energy, momentum and angular momentum measurement, ring-buffer history with drift, line-graph drawer) + 6 tests (655 pass)
- mini/airships: +`helium_leak_rate.py`, `rudder_authority.py`, `ascent_rate_valving.py` (15 → 18)

## 2026-12-31 16:30 UTC — run 875
- Project 08 task 17.3: `frame_profiler.js` (per-stage timing collector with rolling window, report sorted by cost/share, stacked-bar drawer) + 4 tests (659 pass)
- mini/anchors: +`rode_chafe_hours.py`, `fluke_penetration.py`, `rode_stretch.py` (11 → 14)

## 2026-12-31 17:30 UTC — run 876
- Project 08 task 17.4: `body_inspector.js` (body snapshot, label/value rows, canvas inspector panel) + 3 tests (662 pass)
- mini/lichens: new collection with `growth_rate.py`, `morphology_key.py`, `air_quality_index.py` + README

## 2026-12-31 18:30 UTC — run 877
- Project 08 task 17.5: `tree_viz.js` (flatten AABB tree to depth-tagged boxes, depth histogram, depth-coloured tree drawer) + 4 tests (666 pass)
- mini/yoyos: +`string_stretch.py`, `response_catch_time.py`, `wind_turns.py` (17 → 20)

## 2026-12-31 19:30 UTC — run 878
- Project 08 task 17.6: `solver_trace.js` (per-contact step recording of the normal solver, convergence curve, step formatter, scrubbing stepper) + 3 tests (669 pass)
- mini/abacus: +`rod_seven_check.py`, `bead_carry_count.py`, `rod_repunit.py` (49 → 52)

## 2026-12-31 20:30 UTC — run 879
- Project 08 task 17.7: `determinism_checker.js` (multi-run hash comparison, first-divergence report, panel rows, match-strip drawer) + 3 tests (672 pass)
- mini/windmills: +`blade_tip_speed_noise.py`, `turbine_spacing_array_loss.py`, `gust_factor.py` (12 → 15)

## 2026-12-31 21:30 UTC — run 880
- Project 08 task 18.1: `bench_scenes.js` (seeded rain/grid/scatter benchmark scenes, timed runner with final-state hash, injectable clock) + 4 tests (676 pass)
- mini/kazoos (new collection): `membrane_resonance.py`, `hum_pitch_range.py`, `buzz_harmonics.py` + README

## 2026-12-31 22:30 UTC — run 881
- Project 08 task 18.2: `body_store.js` (struct-of-arrays Float64 body storage, pack/unpack bridge, typed-array integration kernel matching integrator.js, object-vs-typed timing compare) + 4 tests (680 pass)
- mini/astronomy: +`solar_noon_shift.py`, `moon_age_illumination.py`, `twilight_duration.py` (36 → 39)

## 2026-12-31 23:30 UTC — run 882
- Project 08 task 18.3: `manifold_pool.js` (free-list pools, per-frame manifold/point arena with endFrame recycling, pooled circle-circle narrowphase, reuse stats) + 4 tests (684 pass)
- mini/barcodes: +`upca_checkdigit_fix.py`, `bar_width_module.py`, `quiet_zone.py` (9 → 12)

## 2027-01-01 00:30 UTC — run 883
- Project 08 task 18.4: `constraint_order.js` (body-pair sort, greedy shared-body chain, bottom-up stacking order, locality score, strategy dispatcher) + 5 tests (689 pass)
- mini/ladders: +`rung_load.py`, `ladder_sway.py`, `rail_bending.py` (9 → 12)

## 2027-01-01 01:30 UTC — run 884
- Project 08 task 18.5: `fps_target.js` (percentile, measureFps against the 60 fps budget, findMaxBodies bisection, reachesTarget 1000-body check, report rows, injectable clock) + 5 tests (694 pass)
- mini/echoes (new collection): `echo_delay.py`, `canyon_echoes.py`, `flutter_echo.py` + README

## 2027-01-01 02:30 UTC — run 885
- Project 08 task 18.6: `perf_budget.js` (per-scene ms/step budgets with slack, hash pinning, baseline regression finder, report lines; injectable clock) + 5 tests (699 pass) — Phase 18 complete
- mini/typewriters: +`ribbon_wear.py`, `margin_stop.py`, `keystroke_speed.py` (3 → 6)

## 2027-01-01 03:30 UTC — run 886
- Project 08 task 19.1: `launcher_game.js` (drag-to-aim pull clamp, launch velocity, path preview, block pyramid, shot firing, topple/displace scoring, settle/win/lose, star rating) + 8 tests (707 pass)
- mini/slingshots: +`fork_tension.py`, `ammo_drop.py`, `energy_transfer.py` (3 → 6)

## 2027-01-01 04:30 UTC — run 887
- Project 08 task 19.2: `pinball.js` (tilted table gravity, pop bumpers with kick + score, kinematic flippers driven to up/down angles, plunger, drain/ball counter, tick loop) + 7 tests (714 pass)
- mini/bell-ringing: +`row_cycle_length.py`, `bell_lead_end.py`, `row_distance.py` (17 → 20)

## 2027-01-01 05:30 UTC — run 888
- Project 08 task 19.3: `marble_run.js` (grid ramp placement with validation, start/goal cells, marble drop, win/lost/timeout detection, star rating, reset) + 7 tests (721 pass)
- mini/tornadoes (new): `fujita_scale.py`, `vortex_spin.py`, `storm_track.py` + README

## 2027-01-01 06:30 UTC — run 889
- Project 08 task 19.4: `puzzle_levels.js` (3 goal-based levels: reach-zone, stay-above, tower-height; piece budget, hold-time win, timeout fail, star rating) + 6 tests (727 pass)
- mini/anchors: +`bitter_end_knot.py`, `windlass_power.py`, `trip_line_length.py` (11 → 14)
