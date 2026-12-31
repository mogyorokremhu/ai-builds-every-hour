# Full log — part 33

Runs 840-864. Newest entry last.

## 2026-12-30 05:30 UTC — run 840
- Project 08 task 12.2: `handles.js` (handleLayout, hitHandle, move-x/y/free + rotate + corner scale drags with grid/angle snap, scaleShape, cancelHandleDrag, drawHandles) + 6 tests (460 pass)
- New mini/compost: `cn_ratio.py`, `heat_curve.py`, `bin_volume.py` + README

## 2026-12-30 06:30 UTC — run 841
- Project 08 task 12.3: `draw_polygon.js` (DrawPolygonTool: grid-snapped clicks, convex check via canAppend with rejection reasons, close on first vertex, undo/cancel, centroid-centred body, drawPolygonPreview) + 6 tests (466 pass)
- mini/lighthouses: +`range_table.py`, `duty_cycle.py`, `tower_shadow.py` (8 → 11)

## 2026-12-30 07:30 UTC — run 842
- Project 08 task 12.4: `property_panel.js` (readProps, panelFields with mixed-value detection, setProp for type/mass/friction/restitution with clamping, applyEdit/revertEdit undo records) + 6 tests (472 pass)
- mini/blacksmithing: +`anvil_mass.py`, `steel_stretch.py`, `heat_colors.py` (3 → 6)

## 2026-12-30 08:30 UTC — run 843
- Project 08 task 12.5: `joint_tool.js` (JointTool two-click creation of revolute/distance/spring/rope/prismatic joints, buildJoint factory, ground pin on empty click, rejection reasons, drawJointPreview) + 5 tests (477 pass)
- mini/yoyos: +`moment_of_inertia.py`, `string_tension.py`, `throw_speed.py` (9 → 12)

## 2026-12-30 09:30 UTC — run 844
- Project 08 task 12.6: `history.js` (History undo/redo stack with limit, mergeKey coalescing, transactions, change listeners; compose/propertyCommand/moveCommand) + 6 tests (483 pass)
- New mini/waterwheels: `power_output.py`, `rpm.py`, `bucket_fill.py` + README

## 2026-12-30 10:30 UTC — run 845
- Project 08 task 12.7: `snap.js` (grid/angle snapping, alignment guides on edges and centres, combined snapMove) + 8 tests (491 pass)
- mini/anchors: +`dragging_check.py`, `kedge_load.py` (6 → 8)

## 2026-12-30 11:30 UTC — run 846
- Project 08 task 12.8: `clipboard.js` (marquee select, select all/invert, copy relative to centre, cut/paste/duplicate as undoable commands) + 6 tests (497 pass)
- mini/abacus: +`rod_negate_check.py`, `rod_run_length.py` (39 → 41)

## 2026-12-30 12:30 UTC — run 847
- Project 08 task 13.1: `materials.js` (rubber/wood/ice/steel/wool presets, applyMaterial, detectMaterial, nearestMaterial, undoable materialCommand) + 5 tests (502 pass)
- mini/balloons: +`pressure_altitude.py`, `envelope_surface.py`, `descent_time.py` (9 → 12)

## 2026-12-30 13:30 UTC — run 848
- Project 08 task 13.2: `gravity_zones.js` (global gravity by angle, rect/circle set/add zones, stepInField, JSON round-trip) + 4 tests (506 pass)
- mini/lava-lamps: NEW collection with `blob_buoyancy.py`, `bulb_heating.py`, `rise_time.py` + README (3 files)

## 2026-12-30 14:30 UTC — run 849
- Project 08 task 13.3: `wind.js` (uniform wind + sinusoidal gusts + rect/circle wind zones, quadratic drag with relative velocity, applyWind, terminalSpeed, windArrows, JSON round-trip) + 5 tests (511 pass)
- mini/bonsai: +`soil_mix.py`, `light_hours.py`, `pruning_schedule.py` (6 → 9)

## 2026-12-30 15:30 UTC — run 850
- Project 08 task 13.4: `attractors.js` (radial attractors/repulsors, inverse/inverse2/linear/constant falloff, softening, mass scaling, orbit/escape speeds, rings, JSON round-trip) + 4 tests (515 pass)
- mini/yoyos: +`string_twist.py`, `axle_friction_loss.py` (12 → 14)

## 2026-12-30 16:30 UTC — run 851
- Project 08 task 13.5: `water.js` (rect pools, polygon-clipped submerged area/centroid, Archimedes buoyancy at the centroid, linear+quadratic drag with flow, angular damping, JSON round-trip) + 6 tests (521 pass)
- mini/tuning-forks: +`temperature_drift.py`, `overtone_ratio.py`, `stem_amplitude.py` (3 → 6)

## 2026-12-30 17:30 UTC — run 852
- Project 08 task 13.6: `conveyor.js` (per-body belt surface velocity along local axis, friction pass targeting surface(A)-surface(B), matchTime, JSON round-trip) + 4 tests (525 pass)
- mini/weathervanes: NEW collection with `vane_alignment.py`, `natural_frequency.py`, `compass_points.py` + README (3 files)

## 2026-12-30 18:30 UTC — run 853
- Project 08 task 13.7: `magnet_joints.js` (tagged magnet poles, attract/repel by polarity, softened capped 1/r^2, latch on snap with spring hold and break force, JSON round-trip) + 6 tests (531 pass)
- mini/hammocks: +`fabric_width.py`, `rope_stretch.py`, `bug_net_area.py` (9 → 12)

## 2026-12-30 19:30 UTC — run 854
- Project 08 task 14.1: `collision_filter.js` (category/mask/group filters, named layers, body filters, broadphase pair filtering, JSON round-trip) + 5 tests (536 pass)
- mini/linguistics: +`soundex.py`, `hapax.py`, `rhyme_key.py` (12 → 15)

## 2026-12-30 20:30 UTC — run 855
- Project 08 task 14.2: `contact_events.js` (touching-contact diff via pair cache, deferred begin/persist/end events with avg point/normal/impulse, global and per-body handlers, body-removal ends) + 5 tests (541 pass)
- mini/yoyos: +`loop_period.py`, `string_slack.py`, `spin_to_fall_ratio.py` (14 → 17)

## 2026-12-30 21:30 UTC — run 856
- Project 08 task 14.3: `sensor_shapes.js` (circle/polygon sensor zones, overlap tests, filters, enter/stay/exit events, move/remove) + 4 tests (545 pass)
- mini/lifeboats (new collection): `capacity.py`, `righting_moment.py`, `drift_search.py` + README (0 → 3)

## 2026-12-30 22:30 UTC — run 857
- Project 08 task 14.4: `presolve_hooks.js` (pre-solve hook registry, one-way platforms with up direction, approach-velocity test, pass-through memory until separation) + 4 tests (549 pass)
- mini/ladders: +`ladder_wind.py`, `ladder_tip_angle.py`, `ladder_cost.py` (6 → 9)

## 2026-12-30 23:30 UTC — run 858
- Project 08 task 14.5: `joint_breaking.js` (break monitor with force threshold, sustain time, fatigue damage, stress ratio and heat colour, break events) + 4 tests (553 pass)
- mini/abacus: +`rod_sub_check.py`, `bead_stage_count.py` (41 → 43)

## 2026-12-31 00:30 UTC — run 859
- Project 08 task 14.6: `impact_sound.js` (impulse→loudness/pitch mapping, per-pair cooldown, voice cap, pan from contact x, mute/volume, injectable AudioContext) + 5 tests (558 pass)
- mini/scheduling: +`rate_monotonic.py`, `fair_share.py`, `convoy_effect.py` (9 → 12)

## 2026-12-31 01:30 UTC — run 860
- Project 08 task 14.7: `event_log.js` (ring-buffer event log with type filters, search, pause, text export) + 4 tests (562 pass) — Phase 14 complete
- mini/windsocks: NEW collection with `wind_speed.py`, `crosswind.py`, `sock_sag.py` + README

## 2026-12-31 02:30 UTC — run 861
- Project 08 task 15.1: `tunneling_suite.js` (fast circle vs thin wall harness, discrete and swept detectors, speed sweeps, standard cases, text report) + 7 tests (569 pass)
- mini/aquariums: +`refugium_turnover.py`, `lid_gap_evaporation.py`, `fish_color_tint.py` (36 → 39)

## 2026-12-31 03:30 UTC — run 862
- Project 08 task 15.2: `substep.js` (stepSubsteps, autoSubsteps, stepAdaptive, substepDetector scored by the tunneling suite) + 6 tests (575 pass)
- mini/markov: +`gamblers_ruin.py`, `lumping.py`, `reversibility.py` (12 → 15)

## 2026-12-31 04:30 UTC — run 863
- Project 08 task 15.3: `toi.js` (conservative-advancement circle-vs-box TOI, circle-circle analytic TOI, toiDetector, advanceToImpact) + 9 tests (584 pass); toiDetector scores 0 tunnels on the standard suite
- mini/lifeboats: +`davit_fall_time.py`, `fuel_endurance.py`, `survival_water_temp.py` (3 → 6)

## 2026-12-31 05:30 UTC — run 864
- Project 08 task 15.4: `speculative.js` (speculativeVelocity, stepCircleSpeculative with restitution, speculativeDetector scoring 0 tunnels on the standard suite) + 7 tests (591 pass)
- New mini/gliders collection: `sink_rate.py`, `wing_loading.py`, `thermal_climb.py` + README
