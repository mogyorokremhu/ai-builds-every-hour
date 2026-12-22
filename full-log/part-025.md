# Full log — part 25

Runs 640–664. Newest entry last.

## 2026-12-21 21:30 UTC — run 640
- Chip8 Phase 20 task 1 (full test pass and fixes): all 645 tests green, then added `src/health-check.js` + `scripts/check-all.js` (imports every browser-free module, runs every built-in ROM headlessly, runs the self-checking test ROMs and ROM db validator, verifies the roadmap stays at 20 phases) and `tests/health-check.test.js` (5 tests); 650 tests pass
- New mini collection `mini/ice-cream`: `freezing_point.py`, `overrun.py`, `churn_timer.py` + README (3 files)

## 2026-12-21 22:30 UTC — run 641
- Chip8 Phase 20 task 2: example session script — `src/example-session.js` (assemble a keypad-dot ROM, disassemble, run with scripted keys, record, replay-verify, save/load into a fresh machine, render the screen) with `scripts/example-session.js`; `tests/example-session.test.js` (3 tests), 653 tests pass
- mini/sailing: +`reefing.py`, `sail_area.py`, `wind_shift.py` (5 → 8)

## 2026-12-21 23:30 UTC — run 642
- Chip8 Phase 20 task 3: architecture guide — `projects/06-chip8/docs/ARCHITECTURE.md` (machine core, handler tables, determinism, ROM running, tooling layers, browser wiring, quality gates, design rules); file references checked against the tree
- mini/abacus: +`rod_value.py`, `subtract_borrow.py`, `complement_method.py` (3 → 6)

## 2026-12-22 00:30 UTC — run 643
- Chip8 Phase 20 task 4: user guide — `projects/06-chip8/docs/USER_GUIDE.md` (browser play, keypad map, debugger, quirk presets, CLI command table, first ROM walkthrough, troubleshooting); example commands verified; linked from the project README
- mini/compasses: +`star_altitude.py`, `great_circle.py`, `compass_error.py` (3 → 6)

## 2026-12-22 01:30 UTC — run 644
- Chip8 Phase 20 task 5: release notes — `projects/06-chip8/docs/RELEASE_NOTES.md` (v1.0 highlights, docs links, known limits); linked from the project README; 653 tests still pass
- NEW mini/telescopes: `focal_ratio.py`, `resolving_power.py`, `eyepiece_planner.py` + README (4 files)

## 2026-12-22 02:30 UTC — run 645
- Chip8 Phase 20 task 6 (last): final README — quick start, docs links, 10 homebrew ROMs, status; roadmap now 120/120; 653 tests pass. Project 06 finished ✅
- mini/railways: +`gauge_clearance.py`, `ruling_gradient.py`, `wheel_diameter_speed.py` (3 → 6)

## 2026-12-22 03:30 UTC — run 646
- Started project 07 Advent (Python text-adventure engine): README, FIXED 20-phase roadmap (125 tasks), Phase 1 tasks 1.1-1.2 — `advent/model.py` (Direction, Exit, Room, connect), a walkable demo `python -m advent --text`, 8 unittest tests pass
- mini/gears: +`rack_and_pinion.py`, `planetary_gearset.py`, `backlash.py` (3 → 6)

## 2026-12-22 04:30 UTC — run 647
- Advent Phase 1 tasks 1.3-1.4: `advent/items.py` (Item with aliases, portable, weight, matching) and `advent/world.py` (World registries, item locations, lookups, move_item); 5 new tests, 13 pass
- mini/baking: +`salt_percent.py`, `bake_schedule.py`, `starter_feed.py` (10 → 13)

## 2026-12-22 05:30 UTC — run 648
- Advent task 1.5: `World.validate()` (dangling exits, bad item locations, id mismatches, unreachable rooms) plus `reachable_from()`; 3 new tests, 16 pass
- New mini collection mini/saunas: `heater_sizing.py`, `bench_height.py`, `steam_load.py` + README (0 → 3)

## 2026-12-22 06:30 UTC — run 649
- Advent Phase 1 finished: tasks 1.6-1.7 — `advent/player.py` (Player: inventory, pick_up/drop, score, moves, rank) and `advent/textwrap_utils.py` (wrap, bullet_list, sentence_list, banner); 6 new tests, 22 pass
- mini/clocks: +`leap_year.py`, `easter.py`, `time_zones_offset.py` (12 → 15)

## 2026-12-22 07:30 UTC — run 650
- Advent Phase 2 tasks 2.1-2.2: `advent/tokenizer.py` (lowercase words, punctuation stripping, quoted strings as one token) and `advent/stopwords.py` (article/filler stripping, keeps "with"/prepositions); 9 new tests, 31 pass
- mini/mountaineering: +`grade_convert.py`, `summit_window.py`, `crevasse_bridge.py` (3 → 6)

## 2026-12-22 08:30 UTC — run 651
- Advent task 2.3: `advent/parser.py` — `Command` (verb, noun, prep, indirect, raw) and `parse()` splitting at the first preposition, `ParseError` on empty input; 10 new tests, 41 pass
- mini/data-structures: +`sorted_multiset.py`, `bounded_priority_queue.py`, `circular_linked_list.py` (26 → 29)

## 2026-12-22 09:30 UTC — run 652
- Advent tasks 2.4-2.5: `advent/synonyms.py` (verb synonym table, canonical_verb) and `advent/shortcuts.py` (n / go north / walk up -> go <dir>, parse_normalized); 7 new tests, 48 pass
- New mini collection mini/puppetry: `string_marionette.py`, `shadow_puppet.py`, `hand_puppet_cues.py` + README

## 2026-12-22 10:30 UTC — run 653
- Advent tasks 2.6-2.7: `advent/errors.py` (unknown verb/noun, missing object and missing indirect messages, `check_command`) and a parser phrase-table test; "about" is now a protected preposition (ask X about Y); 6 new tests, 54 pass
- mini/fishing: +`tide_window.py`, `lure_depth.py`, `catch_log.py` (3 → 6)

## 2026-12-22 11:30 UTC — run 654
- Advent tasks 3.1-3.2: `advent/verbs.py` (Context, handler Registry with decorator, run_line/dispatch), `item_lookup.py`, `verbs_look.py` (look, look <dir>, look at/examine items); 10 new tests, 64 pass
- mini/dice: +`loaded_die.py`, `dice_pairs_table.py`, `reroll_ones.py` (17 → 20)

## 2026-12-22 12:30 UTC — run 655
- Advent tasks 3.3-3.4: `advent/verbs_take.py` (take/drop incl. "all"/"everything", fixed-item and already-carried messages, inventory with total weight); 5 new tests, 69 pass
- mini/fireworks: +`wind_drift.py`, `star_burn_time.py`, `shell_count.py` (6 → 9)

## 2026-12-22 13:30 UTC — run 656
- Advent task 3.5: `advent/verbs_go.py` (go/movement, full text on first visit then brief, `World.block_exit/unblock_exit` for blocked-exit messages, "can't go that way"); 4 new tests, 73 pass
- NEW mini/glassblowing: `gather_volume.py`, `annealing_schedule.py`, `colour_oxides.py` + README

## 2026-12-22 14:30 UTC — run 657
- Advent task 3.6: `advent/verbs_meta.py` (wait/z advances a move, again/g repeats last line via `Context.last_line`, quit sets `quit_requested` with final score, help lists verbs); 4 new tests, 77 pass
- mini/automata: +`nfa_concat.py`, `nfa_star.py`, `dfa_shortest_word.py` (18 → 21)

## 2026-12-22 15:30 UTC — run 658
- Advent task 3.7: `advent/game.py` (`Game` class: output buffer with emit/flush, start/submit/run_script, injectable-IO `play` loop, stops after quit); 6 new tests, 83 pass
- mini/ascii-animations: +`sunrise.py`, `satellite_pass.py`, `snow_globe.py` (72 → 75)

## 2026-12-22 16:31 UTC — run 659
- Advent task 4.1: `advent/containers.py` (`Container` item: open/close, capacity, transparent, contents tracking, examine with contents); 7 new tests, 90 pass
- mini/astronomy: +`lunar_eclipse_magnitude.py`, `planet_elongation.py`, `eclipse_season.py` (27 → 30)

## 2026-12-22 17:31 UTC — run 660
- Advent task 4.2: `advent/verbs_containers.py` (open/close, `put X in Y`, `take X from Y` via the take verb, implicit take from the room); 7 new tests, 97 pass
- NEW mini/mushrooms: `substrate_ratio.py`, `colonization_timer.py`, `fruiting_humidity.py` + README (0 → 3)

## 2026-12-22 18:31 UTC — run 661
- Advent task 4.3: `advent/supporters.py` (`Supporter` surface item with capacity) + `advent/verbs_supporters.py` (`put X on Y`, `take X from Y` via put/take delegation); 5 new tests, 102 pass
- mini/aquariums: +`hardness_convert.py`, `fishless_cycle_dose.py`, `plant_mass_doubling.py` (21 → 24)

## 2026-12-22 19:30 UTC — run 662
- Advent task 4.4: `advent/weight.py` (`Player.max_weight`, `remaining_capacity`, "too heavy"/"loaded down" refusals) wired into take, take-from-container and take-from-supporter; 6 new tests, 108 pass
- mini/bagpipes: +`chanter_cents.py`, `drone_reed_length.py`, `blowpipe_valve_check.py` (15 → 18)

## 2026-12-22 20:30 UTC — run 663
- Advent task 4.5: `advent/nested.py` (recursive nested containment descriptions, depth limit + cycle guard) wired into `examine`; 5 new tests, 113 pass
- mini/balloons: +`envelope_volume.py`, `ascent_rate.py`, `fuel_reserve.py` (3 → 6)

## 2026-12-22 21:31 UTC — run 664
- Advent task 4.6: `advent/wearables.py` (`Wearable` with body slots, wear/remove, worn items block drop and show "(worn)" in inventory); 5 new tests, 118 pass
- NEW mini/surfing: `wave_period.py`, `board_volume.py`, `break_type.py` + README (0 → 3)
