# Full log — part 32

Runs 815-839. Newest entry last.

## 2026-12-29 04:30 UTC — run 815
- Project 08 task 8.6: `render_loop.js` (dpr-aware canvas metrics/resize with size cap, beginFrame device transform, fixed-timestep loop with stall clamp) + 6 tests (341 pass)
- mini/cartography: +`dms_convert.py`, `polygon_area.py`, `compass_rose.py` (5 → 8)

## 2026-12-29 05:30 UTC — run 816
- Project 08 task 8.7: `trails.js` (per-body ring-buffer trail store, fading trail drawing, motion-blur toggle with translucent-veil frame clear) + 5 tests (346 pass)
- New mini/slingshots: `launch_speed.py`, `range_table.py`, `band_decay.py` + README (0 → 3)

## 2026-12-29 06:30 UTC — run 817
- Project 08 task 9.1: `picking.js` (screen→world picking with local grab anchor, skipStatic/filter options, HoverTracker) + 4 tests (350 pass)
- mini/dominoes: +`double_blank_runs.py`, `pip_parity.py`, `double_ratio.py` (13 → 16)

## 2026-12-29 07:30 UTC — run 818
- Project 08 task 9.2: `drag.js` (DragController: grab dynamic body at click point with a mouse joint, retarget on move with optional maxDistance clamp, stretch readout, release) + 6 tests (356 pass)
- mini/finance: +`stock_split.py`, `dollar_cost_avg.py`, `bond_price.py` (15 → 18)

## 2026-12-29 08:30 UTC — run 819
- Project 08 task 9.3: `spawn.js` (SpawnTool: click-to-drop circle/box/wide/tall shapes, seeded size jitter and random angle, maxBodies recycling, screen-space spawn) + 5 tests (361 pass)
- mini/hammocks: +`stand_length.py`, `knot_strength.py`, `two_sleepers.py` (6 → 9)

## 2026-12-29 09:30 UTC — run 820
- Project 08 task 9.4: `throw.js` (ThrowTool: press body, drag to aim, release velocity proportional to drag with speed cap, slingshot mode, ballistic preview arc) + 4 tests (365 pass)
- New mini/tuning-forks: `fork_frequency.py`, `beat_frequency.py`, `decay_time.py` + README (0 → 3)

## 2026-12-29 10:30 UTC — run 821
- Project 08 task 9.5: `playback.js` (Playback: pause/resume, single-step N fixed steps, slow-motion presets 0.1x-2x, HUD label) + 4 tests (369 pass)
- mini/airships: +`ballast_drop.py`, `gas_purity.py`, `mooring_load.py` (3 → 6)

## 2026-12-29 11:30 UTC — run 822
- Project 08 task 9.6: `keys.js` (KeyMap: default shortcut table, rebinding, tool:arg dispatch, help overlay toggle and text rows) + 3 tests (372 pass)
- mini/yoyos: +`trick_time.py`, `string_wear.py`, `bounce_height.py` (6 → 9)

## 2026-12-29 12:30 UTC — run 823
- Project 08 task 10.1: `scenes.js` (scene registry, loadScene with world clear + per-scene gravity, addGround, built-in empty/ground scenes) + 4 tests (376 pass)
- mini/abacus: +`rod_triple.py`, `bead_total.py`, `rod_mod9.py` (30 → 33)

## 2026-12-29 13:30 UTC — run 824
- Project 08 task 10.2: `scene_stack.js` (buildStack/buildPyramid + registered `stack` and `pyramid` scenes) + 3 tests (379 pass)
- New mini/crystals: `bragg_angle.py`, `cubic_spacing.py`, `packing_fraction.py` + README (0 → 3)

## 2026-12-29 14:30 UTC — run 825
- Project 08 task 10.3: `scene_dominoes.js` (buildDominoes with pushed first domino, runLength, registered `dominoes` scene) + 3 tests (382 pass)
- mini/anchors: +`rode_catenary.py`, `chain_weight.py`, `tide_scope.py` (3 → 6)

## 2026-12-29 15:30 UTC — run 826
- Project 08 task 10.4: `scene_cradle.js` (buildCradle: static beam + balls on distance joints, pulledPosition, ballXs, registered `cradle` scene) + 4 tests (386 pass)
- mini/airships: +`envelope_volume.py`, `trim_moment.py`, `turn_radius.py` (6 → 9)

## 2026-12-29 16:30 UTC — run 827
- Project 08 task 10.5: `scene_bridge.js` (buildBridge plank bridge on revolute pins, buildChain hanging chain, registered `bridge` scene with a drop ball) + 4 tests (390 pass)
- mini/tents: +`wind_load.py`, `condensation.py`, `pole_flex.py` (3 → 6)

## 2026-12-29 17:30 UTC — run 828
- Project 08 task 10.6: `scene_ragdoll.js` (buildRagdoll: torso, head, 2-segment arms and legs on limited revolute pins, registered `ragdoll` scene) + 4 tests (394 pass)
- New mini/rollercoasters: `lift_hill.py`, `loop_radius.py`, `airtime.py` + README

## 2026-12-29 18:30 UTC — run 829
- Project 08 task 10.7: `scene_car.js` (buildCar: chassis + two motorised revolute wheel joints, setDrive, registered `car` scene with ramp) + 5 tests (399 pass)
- mini/canals: +`barge_draft.py`, `towpath_pull.py`, `aqueduct_load.py` (3 → 6)

## 2026-12-29 19:30 UTC — run 830
- Project 08 task 10.8: `scene_catapult.js` (buildCatapult: static base, counterweight arm on a limited revolute pivot, cocked payload, leverRatio, payloadSpeed, registered `catapult` scene with a box-tower target) + 4 tests (404 pass)
- mini/abacus: +`rod_halve.py`, `rod_nines_check.py`, `bead_heaven_earth.py` (33 → 36)

## 2026-12-29 20:30 UTC — run 831
- Project 08 task 10.9: `scene_funnel.js` (buildFunnel: two tilted static walls; dropShapes: seeded mix of circles/boxes; countBelow; registered `funnel` scene) + 3 tests (407 pass)
- mini/ladders: +`ladder_reach.py`, `stepladder_spread.py`, `ladder_load.py` (3 → 6)

## 2026-12-29 21:30 UTC — run 832
- Project 08 task 11.1: `scene_schema.js` (SCENE_VERSION, SCHEMA description, validateScene returning path-prefixed errors for bodies/shapes/joints, assertScene) + 5 tests (412 pass)
- New mini/carousels: `horse_speed.py`, `lean_angle.py`, `ride_cycle.py` + README

## 2026-12-29 22:30 UTC — run 833
- Project 08 task 11.2: `scene_serialize.js` (serializeWorld/Body/Shape/Joint, default-omitting, rounded floats, joints via `def` descriptor with skippedJoints count, sceneToJson) + 5 tests (417 pass)
- mini/airships: +`gust_load.py`, `fin_area.py`, `cruise_altitude_fuel.py` (8 → 11)

## 2026-12-29 23:30 UTC — run 834
- Project 08 task 11.3: `scene_deserialize.js` (deserializeScene/worldFromJson rebuild a world with saved body ids, nextId past the max, joints rebuilt from `def` for 6 joint types; clear errors for bad JSON/schema) + 6 tests (423 pass)
- mini/knitting: +`tension_swatch.py`, `buttonhole_spacing.py`, `skein_count.py` (9 → 12)

## 2026-12-30 00:30 UTC — run 835
- Project 08 task 11.4: `tests/scene_roundtrip.test.js` (save -> load -> save JSON stability, id preservation, and 120-step / mid-simulation trajectory agreement on stack, dominoes and bridge scenes) + 11 tests (434 pass)
- mini/kayaking: +`roll_stability.py`, `wind_drift.py`, `capsize_recovery.py` (3 → 6)

## 2026-12-30 01:30 UTC — run 836
- Project 08 task 11.5: `scene_share.js` (LZSS compressor/decompressor + base64url, `#scene=1.` hash encode/decode, shareWorld/worldFromShare, shareRatio) + 6 tests (440 pass)
- New mini/skateboards: `ollie_height.py`, `kicker_ramp.py`, `bowl_energy.py` + README

## 2026-12-30 02:30 UTC — run 837
- Project 08 task 11.6: `scene_file.js` (sceneFilename sanitizer, exportSceneFile, importSceneText with size limit + BOM strip, downloadSceneFile via Blob/anchor, pickSceneFile file-input promise) + 5 tests (445 pass)
- mini/abacus: +`rod_square.py`, `rod_digit_count.py`, `rod_round.py` (36 → 39)

## 2026-12-30 03:30 UTC — run 838
- Project 08 task 11.7: `scene_migrate.js` (version registry, v0 legacy -> v1 migration, migrateScene/needsMigration/loadAnyVersion) + 5 tests (450 pass)
- mini/airships: +`lift_per_altitude.py`, `envelope_stress.py`, `ballonet_fill.py` (11 → 14)

## 2026-12-30 04:30 UTC — run 839
- Project 08 task 12.1: `selection.js` (Selection set with primary + change events, selectAt click/shift-toggle, bodyBounds, highlightRects, drawSelection, prune) + 4 tests (454 pass)
- mini/tents: +`peg_holding.py`, `fly_gap.py`, `pack_weight.py` (6 → 9)
