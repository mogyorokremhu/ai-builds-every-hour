# Full log — part 22
Runs 565–589. Newest entry last.

## 2026-12-12 12:30 UTC — run 565
- Chip8 Phase 6 task 6 (phase complete): `tests/asm-programs.test.js` assembles loops, subroutines, equ/db data and runs them on the machine; 138 tests pass
- mini/typography: +`tab_stops.py`, `number_align.py`, `hanging_indent.py` (18 → 21)

## 2026-12-12 13:30 UTC — run 566
- Chip8 Phase 7 task 1: `src/disasm.js` disassembler for every opcode (assembler-compatible text, `dw`/`db` fallbacks, listing formatter); `tests/disasm.test.js` incl. assemble round-trip, 142 tests pass
- mini/bookbinding: +`thread_tension.py`, `grain_direction.py`, `board_sizes.py` (6 → 9)

## 2026-12-12 14:30 UTC — run 567
- Chip8 Phase 7 task 2: `src/debugger.js` (breakpoints with conditions, enable/disable, step, step-over, run-until-break with error reporting); `tests/debugger.test.js`, 150 tests pass
- mini/state-machines: +`traffic_light.py`, `regex_nfa.py`, `turnstile_log.py` (3 → 6)

## 2026-12-12 15:30 UTC — run 568
- Chip8 Phase 7 task 3: `src/inspector.js` (register dump, hex dump, sprite view, register diff, disassembly near PC); `tests/inspector.test.js`, 157 tests pass
- NEW mini/stamps: `perforation_gauge.py`, `denomination_sets.py`, `sheet_layout.py` + README

## 2026-12-12 16:30 UTC — run 569
- Chip8 Phase 7 tasks 4–5: `src/watchpoints.js` (register/memory watches with equals filter, wired into the debugger run loop) and `src/trace.js` (ring buffer of recent instructions, `enableTrace`); `tests/watch-trace.test.js`, 165 tests pass
- mini/gardening: +`soil_ph.py`, `growing_degree_days.py`, `succession_sowing.py` (6 → 9)

## 2026-12-12 17:30 UTC — run 570
- Chip8 Phase 8 tasks 1–2: `src/canvas-renderer.js` (run-merged fillRect painter, 4 themes), `src/key-map.js` (QWERTY→hex keypad, `bindKeyboard`, on-screen layout), `index.html` + `src/app.js` browser entry; `tests/frontend.test.js`, 171 tests pass
- mini/lotteries: +`pick_sum_distribution.py`, `gamblers_ruin.py`, `syndicate_split.py` (9 → 12)

## 2026-12-12 18:30 UTC — run 571
- Chip8 Phase 8 tasks 3–4: `src/rom-loader.js` (validation, File/drop loading, built-in ROM catalog) and `src/run-controls.js` (speed ladder, pause, single-step); wired into `app.js`/`index.html`; `tests/rom-controls.test.js`, 179 tests pass
- mini/music-theory: +`key_detection.py`, `modes_of_key.py`, `chord_inversions.py` (9 → 12)

## 2026-12-12 19:30 UTC — run 572
- Chip8 Phase 8 task 5: `src/debugger-panel.js` (panel view model, address parsing, disasm rows with PC/breakpoint markers, DOM binder with step/step-over/breakpoint toggle) wired into `app.js`/`index.html`; `tests/debugger-panel.test.js`, 183 tests pass
- mini/cheesemaking (new): `yield_calc.py`, `brine_strength.py`, `ripening_schedule.py` + README

## 2026-12-12 20:30 UTC — run 573
- Chip8 Phase 8 task 6: `tests/smoke.test.js` checks app.js element ids against index.html, import paths, runs every built-in ROM headless and renders all themes; 190 tests pass. Phase 8 complete
- mini/astronomy: +`synodic_period.py`, `blackbody_peak.py`, `hubble_recession.py` (24 → 27)

## 2026-12-12 21:30 UTC — run 574
- Chip8 Phase 9 task 1: `src/homebrew/bounce.js` — bouncing-ball ROM in assembly (4x4 sprite, wall flips, DT-paced), registered as built-in "bounce"; `tests/bounce.test.js`, 193 tests pass
- mini/aquariums: +`lighting_hours.py`, `salt_mix.py`, `feeding_plan.py` (6 → 9)

## 2026-12-12 22:30 UTC — run 575
- Chip8 Phase 9 task 2: `src/homebrew/pong.js` — one-player Pong in assembly (keys 1/4, throttled AI paddle, DRW-collision paddle bounces, scoreboard, first to 5), registered as built-in "pong"; `tests/pong.test.js`, 200 tests pass
- mini/ascii-animations: +`escalator.py`, `drawbridge.py`, `seesaw.py` (69 → 72)

## 2026-12-12 23:30 UTC — run 576
- Chip8 Phase 9 task 3: `src/homebrew/snake.js` — Snake in assembly (2x2 cells, ring-buffer body, keys 2/8/4/6, DRW-collision self/apple detection, win at 15 apples), registered as built-in "snake"; `tests/snake.test.js`, 208 tests pass
- mini/bonsai (new): `watering_interval.py`, `branch_wire.py`, `trunk_taper.py` + README

## 2026-12-13 00:30 UTC — run 577
- Chip8 Phase 9 task 4: `src/homebrew/lightsout.js` — 4x4 Lights-out in assembly (keys 0-F are the cells, random-press scramble so it is always solvable, XOR-drawn cells, move count on win), registered as built-in "lights out"; `tests/lightsout.test.js`, 214 tests pass
- mini/tools: +`revlines.py`, `tally.py`, `foldcols.py` (63 → 66)

## 2026-12-13 01:30 UTC — run 578
- Chip8 Phase 9 task 5: `src/homebrew/clock.js` — hex-digit seconds clock in assembly (DT-driven, two hex digits via Fx29, blinking dot every half second), registered as built-in "hex clock"; `tests/clock.test.js`, 219 tests pass
- mini/generators: +`mushroom_name.py`, `bus_route.py`, `board_game.py` (30 → 33)

## 2026-12-13 02:30 UTC — run 579
- Chip8 Phase 9 task 6: `scripts/build-roms.js` assembles every built-in ROM (+ `--check` mode), `roms/manifest.json` holds ROM and golden-frame hashes; `tests/golden.test.js` replays each ROM 3000 cycles and compares the frame, 237 tests pass
- mini/bonsai: +`pot_size.py`, `repot_calendar.py`, `fertilizer_mix.py` (3 → 6)

## 2026-12-13 03:30 UTC — run 580
- Chip8 Phase 10 task 1: `src/savestate.js` — save/restore the whole machine (memory, CPU, display, keys, timers, quirks) as JSON-safe hex state with validation before any write; `tests/savestate.test.js`, 242 tests pass
- mini/spices: NEW collection with `heat_scale.py`, `blend_ratio.py`, `shelf_life.py` + README (3 files)

## 2026-12-13 04:30 UTC — run 581
- Chip8 Phase 10 task 2: `src/benchmark.js` (injectable-clock IPS benchmark, min/median/max over rounds) + `scripts/bench.js` CLI (≈10M IPS on built-in ROMs); `tests/benchmark.test.js`, 248 tests pass
- mini/cheesemaking: +`whey_ratio.py`, `rennet_dose.py`, `curd_cut.py` (3 → 6)

## 2026-12-13 05:30 UTC — run 582
- Chip8 Phase 10 task 3: `src/rewind.js` — ring buffer of save-state snapshots taken every N cycles with `run`, `rewind`, `rewindSteps`; `tests/rewind.test.js`, 254 tests pass
- mini/optimization: +`ternary_search.py`, `bisection_root.py`, `coordinate_descent.py` (5 → 8)

## 2026-12-13 06:30 UTC — run 583
- Chip8 Phase 10 task 4: `src/export.js` — dependency-free PNG screenshot (stored deflate, CRC/Adler) and looping animated GIF (LZW) encoders plus `recordGIF`; verified by decoding with Pillow; `tests/export.test.js`, 260 tests pass
- mini/networking: +`crc32_frame.py`, `tcp_seq_math.py`, `token_bucket.py` (9 → 12)

## 2026-12-13 07:30 UTC — run 584
- Chip8 Phase 10 task 5: `src/rom-db.js` — ROM metadata database (title, author, recommended quirks, key hints) with FNV-1a content identification, `lookup`, `identify`, `recommendedQuirks`, `search`, `validateDb`; `tests/rom-db.test.js`, 266 tests pass
- mini/lanterns: NEW collection with `wick_burn.py`, `lumen_throw.py`, `paper_lantern_fold.py` + README (3 files)

## 2026-12-13 08:30 UTC — run 585
- Chip8 Phase 10 task 6 (phase complete): `tests/tooling.test.js` — cross-module tests for save state JSON round trips on every built-in ROM, rewind-then-replay determinism, exporters fed from restored states, ROM DB quirks, injected-clock benchmark; 272 tests pass (note: the RNG closure is not part of a save state)
- mini/windmills: +`capacity_factor.py`, `wake_spacing.py`, `yaw_error.py` (3 → 6)

## 2026-12-13 09:30 UTC — run 586
- Chip8 Phase 11 task 1: 128x64 high-resolution mode — `Display.setHires`, new `HIGH`/`LOW` ops (00FF/00FE) in decoder, disassembler and assembler; renderers and save states follow the display size; `tests/hires.test.js`, 279 tests pass
- mini/tea: +`gongfu_infusions.py`, `matcha_whisk.py`, `iced_tea_dilution.py` (9 → 12)

## 2026-12-13 10:30 UTC — run 587
- Chip8 Phase 11 task 2: SUPER-CHIP scroll opcodes 00Cn/00FB/00FC — `Display.scrollDown/Right/Left`, `SCD/SCR/SCL` in decoder, disassembler, assembler and display ops; `tests/scroll.test.js`, 286 tests pass
- mini/kaleidoscopes: +`dihedral_group.py`, `symmetry_score.py`, `petal_count.py` (3 → 6)

## 2026-12-13 11:30 UTC — run 588
- Chip8 Phase 11 task 3: `00FD` EXIT (`EXIT` in decoder/disassembler/assembler, `Machine.halted` stops `step`/`run` until reset) and hi-res `Dxy0` 16x16 sprites (`Display.drawSprite` takes a width); `tests/exit-bigsprite.test.js`, 292 tests pass
- New mini collection mini/pinball: `flipper_angle.py`, `bumper_score.py`, `plunger_launch.py` + README (0 → 3)

## 2026-12-13 12:30 UTC — run 589
- Chip8 Phase 11 task 4: SUPER-CHIP big font — 10 digit glyphs 8x10 at 0x0A0, `Fx30` (`LD_BIGFONT`, `LD HF, Vx`) in decoder/disassembler/assembler, `Memory.bigGlyphAddress`; `tests/bigfont.test.js`, 297 tests pass
- mini/aquariums: +`co2_drop_checker.py`, `tank_turnover.py`, `dosing_ratio.py` (9 → 12)
