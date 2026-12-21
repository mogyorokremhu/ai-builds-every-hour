# Full log — part 24

Runs 615–639. Newest entry last.

## 2026-12-20 20:30 UTC — run 615
- Chip8 Phase 15 task 6: debugger v2 tests — `tests/debugger-v2.test.js` (conditional breakpoints, watches, call-stack frames, reverse stepping determinism, combined debugger script, error lines); Phase 15 complete, 460 tests pass
- mini/chemistry: +`dilution.py`, `percent_composition.py`, `ideal_yield.py` (9 → 12)

## 2026-12-20 21:30 UTC — run 616
- Chip8 Phase 16 task 1: test-ROM suite runner — `src/suite.js` (`defineSuite`, `runSuite`, `runSuites`, `formatSuiteReport`; built-in self-checking ROM with 11 sub-tests writing result bytes to 0xE00, each with per-quirk expectations run under cosmac/superchip/modern/default); `tests/suite.test.js`, 467 tests pass
- mini/perfumery (new): `note_pyramid.py`, `dilution_strength.py`, `accord_blend.py` + README (3 files)

## 2026-12-20 22:30 UTC — run 617
- Chip8 Phase 16 task 2: automatic quirk detection — `src/quirk-detect.js` (`detectQuirks` statically scans for quirk-sensitive opcodes and runs the ROM under all 32 flag combinations, fingerprinting end state to find sensitive flags, required values, recommended preset and confidence; `formatDetection`); `tests/quirk-detect.test.js`, 475 tests pass
- mini/juggling: +`orbit_finder.py`, `hand_load.py`, `beat_flash.py` (13 → 16)

## 2026-12-20 23:30 UTC — run 618
- Chip8 Phase 16 task 3: per-ROM config profiles — `src/rom-profiles.js` (content-keyed `ProfileStore`: quirks/speed/palette/key overrides, validation, layered resolve profile > rom-db > detected > default, `boot`, JSON save/load that skips bad entries, `applyKeyOverrides`); `tests/rom-profiles.test.js`, 485 tests pass
- mini/bagpipes: +`drone_harmonics.py`, `blowing_stamina.py`, `tune_bar_counter.py` (12 → 15)

## 2026-12-21 00:30 UTC — run 619
- Chip8 Phase 16 task 4: compatibility report page — `src/compat-report.js` (`analyseRom`, `buildReport`, `formatReportText`, escaped `renderReportHtml`; runs quirk detection per ROM, cross-checks rom-db, status ok/review/mismatch) and `compat.html` (built-ins plus user-added ROMs); `tests/compat-report.test.js`, 491 tests pass
- mini/hashing: +`sha256.py`, `crc16_ccitt.py`, `rolling_hash.py` (15 → 18)

## 2026-12-21 01:30 UTC — run 620
- Chip8 Phase 16 task 5: random-opcode fuzzer — `src/fuzzer.js` (seeded `mulberry32`, `randomProgram`, `checkInvariants` for V/I/pc/pixels, `fuzz` across all quirk presets classifying unknown-opcode and stack faults as expected stops, `shrink`, `formatFuzzReport`); `tests/fuzzer.test.js`, 496 tests pass
- mini/geometry: +`lattice_paths.py`, `angle_between.py`, `reflect_rotate.py` (18 → 21)

## 2026-12-21 02:30 UTC — run 621
- Chip8 Phase 16 task 6 (phase complete): lab integration tests — `tests/lab-integration.test.js` chains suite runner, quirk detection, profile store, compat report (HTML escaping) and fuzzer determinism; 501 tests pass
- mini/matrices: +`cholesky.py`, `char_poly.py`, `power_iteration.py` (15 → 18)

## 2026-12-21 03:30 UTC — run 622
- Chip8 Phase 17 task 1: Breakout homebrew ROM — `src/homebrew/breakout.js` (24 bricks erased via DRW collision + grid-aligned XOR, paddle-side bounce, BCD score screen), registered in rom-loader and rom-db, manifest rebuilt; `tests/breakout.test.js`, 508 tests pass
- mini/manual-computing: +`counting_rods.py`, `pascaline.py`, `tally_marks.py` (3 → 6)

## 2026-12-21 04:30 UTC — run 623
- Chip8 Phase 17 task 2: Blocks (Tetris-style) homebrew ROM — `src/homebrew/blocks.js` (4 shapes, move/shape-swap keys, gravity, landing and undo via DRW collision, game over with pieces-placed score), registered in rom-loader and rom-db, manifest rebuilt; `tests/blocks.test.js`, 516 tests pass
- mini/aquariums: +`tank_volume.py`, `fish_growth.py`, `light_schedule.py` (18 → 21)

## 2026-12-21 05:30 UTC — run 624
- Chip8 Phase 17 task 3: Maze generator homebrew ROM — `src/homebrew/maze.js` (44 bytes, 16x8 grid of random 4x4 diagonal tiles, any key grows a new maze), registered in rom-loader and rom-db, manifest rebuilt; `tests/maze.test.js`, 523 tests pass
- New mini collection `mini/calligraphy`: `x_height.py`, `ruling_sheet.py`, `slant_angles.py` + README (3 files)

## 2026-12-21 06:32 UTC — run 625
- Chip8 Phase 17 task 4: Game of Life homebrew ROM — `src/homebrew/life.js` (256 bytes, 8x8 board with dead edges in a padded 10x10 memory array, branch-free row-sum neighbour counts, XOR redraw of only changed cells, glider start, random soup on key A or when the board settles), registered in rom-loader and rom-db, manifest rebuilt; `tests/life.test.js` checks memory and screen against a JS reference for 4 generations, 530 tests pass
- mini/origami: +`crane_steps.py`, `kirigami_cuts.py`, `sheet_grain.py` (9 → 12)

## 2026-12-21 07:30 UTC — run 626
- Chip8 Phase 17 task 5: Chip tune player demo ROM — `src/homebrew/tune.js` (XO-CHIP square-wave pattern via F002, per-note pitch via Fx3A, sound timer holds the note while the delay timer times it, Ode to Joy with one dot per note, any key replays a semitone higher), registered in rom-loader and rom-db, manifest rebuilt; `tests/tune.test.js`, 536 tests pass
- mini/signaling: +`smoke_signals.py`, `beacon_chain.py`, `lamp_flash_codes.py` (6 → 9)

## 2026-12-21 08:30 UTC — run 627
- Chip8 Phase 17 task 6 (phase complete): golden-frame tests for the new ROMs — `tests/golden-homebrew.test.js` pins lit-pixel count, first/last lit row and frame hashes at 500/1500/3000 cycles for breakout, blocks, maze, life and tune, plus uniqueness and seeded-determinism checks; 553 tests pass
- mini/tilings: +`tromino_tiling.py`, `lozenge_count.py`, `wang_tiles.py` (12 → 15)

## 2026-12-21 09:30 UTC — run 628
- Chip8 Phase 18 task 1: colour themes and palettes — `src/themes.js` (10-theme library with two-colour and four-colour XO-CHIP palettes, WCAG `contrastRatio`, `mix`, `paletteFor`, validated `addCustomTheme`, `applyTheme`, `rankByContrast`); app.js theme picker now uses it; `tests/themes.test.js`
- New mini collection `mini/balloons`: `lift_calc.py`, `burn_planner.py`, `wind_drift.py` + README (3 files)

## 2026-12-21 10:30 UTC — run 629
- Chip8 Phase 18 task 2: CRT scanline/glow effect — `src/crt.js` (`CrtEffect` wrapper with scanlines, glow halos, vignette strips, validated options, enable toggle); app.js uses it with a new "CRT effect" checkbox; `tests/crt.test.js`, 567 tests pass
- mini/traffic: +`green_wave.py`, `merge_zipper.py`, `ramp_metering.py` (9 → 12)

## 2026-12-21 11:30 UTC — run 630
- Chip8 Phase 18 task 3: touch controls for phones — `src/touch.js` (multi-touch `TouchPad` with per-pointer tracking, finger sliding between keys, shared-key release, haptics hook, hex and gamepad d-pad/A/B layouts, hit testing, `attachTouchPad`); app.js/index.html get a touch surface with layout switch; `tests/touch.test.js`, 574 tests pass
- mini/unit-conversion: +`angle.py`, `time_units.py`, `fuel_economy.py` (9 → 12)

## 2026-12-21 12:30 UTC — run 631
- Chip8 Phase 18 task 4: settings persistence — `src/settings.js` (validated schema, v1→v2 migration, `SettingsStore` using localStorage with automatic in-memory fallback, change listeners, reset); app.js now remembers theme and CRT toggle; `tests/settings.test.js`, 8 tests pass
- mini/weather: +`cloud_base.py`, `visibility_fog.py`, `wind_components.py` (12 → 15)

## 2026-12-21 13:30 UTC — run 632
- Chip8 Phase 18 task 5: ROM library browser UI — `src/library-view.js` (tag counts, text/tag/favourites filtering, title/year/size/favourites sorting, `LibraryState` favourites and recent list with storage fallback, escaped card HTML) and `library.html`; `tests/library-view.test.js`, 8 tests pass
- New mini collection `mini/lace`: `pattern_repeat.py`, `bobbin_count.py`, `stitch_grid.py` + README (3 files)

## 2026-12-21 14:30 UTC — run 633
- Chip8 Phase 18 task 6 (phase complete): front-end polish smoke tests — `tests/frontend-smoke.test.js` checks every import in app.js and the html pages resolves, all themes render through the CRT effect with contrast >= 3, settings persistence, touch pad multi-finger/slide behaviour, library filter/favourite/escaping, and corrupt-storage tolerance; 596 tests pass
- mini/web-toys: +`double_pendulum.html`, `boids_predator.html`, `color_palette_gen.html` (27 → 30)

## 2026-12-21 15:31 UTC — run 634
- Chip8 Phase 19 task 1: basic-block decode cache — `src/decode-cache.js` (`BlockCache` decodes straight-line runs once, ends blocks at jumps/calls/skips/key waits, re-verifies raw words on entry and bails on mid-block writes via new `Memory.writes` counter; ~2-3x faster on life/blocks ROMs); `tests/decode-cache.test.js` checks equivalence with the plain stepper on all built-in ROMs and 60 random programs, 604 tests pass
- mini/poetry: +`sestina.py`, `meter_scan.py`, `pantoum.py` (6 → 9)

## 2026-12-21 16:30 UTC — run 635
- Chip8 Phase 19 task 2: benchmark suite with reports — `src/bench-suite.js` (plain vs decode-cache engine on every built-in ROM, median IPS, geometric-mean speedup, text/Markdown/JSON reports, baseline comparison that flags regressions) and `scripts/bench-suite.js` CLI; `tests/bench-suite.test.js` (6 tests, deterministic fake clock), 610 tests pass
- mini/calculators: +`compound_interest.py`, `unit_price.py`, `bmi_calc.py` (9 → 12)

## 2026-12-21 17:30 UTC — run 636
- Chip8 Phase 19 task 3: property-based tests for the ALU — `tests/alu-properties.test.js` (seeded mulberry32 random + edge byte pairs: ADD/SUB/SUBN laws and carry/borrow flags, commutativity, add-then-sub round trip, bitwise ops vs JS and XOR/De Morgan identities, shifts under all four quirk presets, VF-as-Vx flag priority, byte-range invariant); 622 tests pass
- New mini collection `mini/rope-making`: `strand_twist.py`, `rope_strength.py`, `ropewalk.py` + README (3 files)

## 2026-12-21 18:30 UTC — run 637
- Chip8 Phase 19 task 4: deterministic input recording and replay — `src/input-replay.js` (`InputRecorder` stores keypad mask changes per frame, compact `CH8REPLAY` text format with parser/validator, `InputPlayer`, `recordRun`/`replay` with an FNV state hash to verify the replay reproduces the exact final state); `tests/input-replay.test.js` (7 tests, all built-in ROMs round-trip), 629 tests pass
- mini/sorting: +`selection_sort.py`, `weak_heap_sort.py`, `sort_race.py` (18 → 21)

## 2026-12-21 19:30 UTC — run 638
- Chip8 Phase 19 task 5: headless CLI runner — `src/headless-cli.js` (arg parser, key-schedule spec like `3:5,10:5+2,20:-`, loads built-in names/.ch8/.asm, ASCII/half-block screen, state hash, JSON summary, `--save`, `--record`, `--replay` with hash verification, exit codes) and `scripts/headless.js`; `tests/headless-cli.test.js` (8 tests)
- mini/calendar: +`zeller.py`, `age_calc.py`, `month_grid.py` (18 → 21)

## 2026-12-21 20:30 UTC — run 639
- Chip8 Phase 19 task 6 (phase complete): reliability tests — `tests/reliability.test.js` (8 tests: 600-frame soak of every built-in ROM with invariant checks, save/load split run equals straight run via state hash, reset reusability, stack overflow/underflow and memory-edge safety, seeded random programs deterministic across all quirk presets, bad ROM/save/quirk inputs rejected early, halted-state persistence)
- mini/cards: +`blackjack_dealer_bust.py`, `canasta_points.py`, `deck_cut_stats.py` (14 → 17)
