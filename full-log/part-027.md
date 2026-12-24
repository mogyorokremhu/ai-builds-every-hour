# Full log — part 27

Runs 690–714. Newest entry last.

## 2026-12-23 23:30 UTC — run 690
- Advent task 9.1: world-state serializer (`advent/savestate.py`: `snapshot`, `dumps`, `restore_state`, `loads`; saves player, item locations, visited/hidden exits, door flags, light fuel, clock, events, daemons, flags); 5 new tests (`tests/test_savestate.py`), 273 pass
- mini/orienteering: +`resection.py`, `leg_time.py`, `aiming_off.py` (3 → 6)

## 2026-12-24 00:30 UTC — run 691
- Advent task 9.2: `save` / `restore` commands (`advent/verbs_save.py`, in-memory save on `Context.saved`, synonyms store/load/resume, damaged-save handling); 3 new tests (`tests/test_verbs_save.py`), 276 pass
- mini/ice-cream: +`mix_cost.py`, `ice_crystals.py`, `serving_temp.py` (3 → 6)

## 2026-12-24 01:30 UTC — run 692
- Advent task 9.3: multiple save slots (`save <name>` / `restore <name>` into `Context.slots`, new `saves` listing verb; default slot unchanged); 3 new tests, 279 pass
- mini/campfires: new collection with `burn_time.py`, `fire_triangle.py`, `safe_distance.py` + README (3 files)

## 2026-12-24 02:30 UTC — run 693
- Advent task 9.4: save version stamp + migration (`advent/savemigrate.py`: `migrate`, `needs_migration`, `describe_version`; format 2 adds `meta`; old v1 saves upgrade on restore, newer ones are refused; `saves` flags old formats); 5 new tests, 284 pass
- mini/astronomy: +`analemma_offset.py`, `chandrasekhar_limit.py`, `saturn_ring_tilt.py` (30 → 33)

## 2026-12-24 03:30 UTC — run 694
- Advent task 9.5: one-step `undo` (`advent/verbs_undo.py`; dispatcher snapshots before every world-changing command via `Context.undo_state`, harmless commands and save/restore keep the step); 6 new tests, 290 pass
- mini/abacus: +`nines_complement.py`, `bead_parity.py`, `rod_shift_multiply.py` (12 → 15)

## 2026-12-24 04:30 UTC — run 695
- Advent task 9.6: save/restore round-trip tests (`tests/test_save_roundtrip.py`: snapshot→JSON→fresh world equality, idempotent double round-trip, bad/newer data rejected, verb-level save/restore); phase 9 complete, 302 tests pass
- mini/chess: +`castling_rights.py`, `square_colors_count.py`, `fen_move_number.py` (15 → 18)

## 2026-12-24 05:30 UTC — run 696
- Advent task 10.1: `.adv` world format designed (`FORMAT.md`, sample `worlds/cellar.adv`, `advent/advformat.py` with section/key tables, `classify_line`, bool/list parsers); 9 new tests, 311 pass
- mini/curling: NEW collection with `sweep_distance.py`, `end_scoring.py`, `rink_sheet.py` + README (3 files)

## 2026-12-24 06:30 UTC — run 697
- Advent task 10.2: `.adv` section lexer (`advent/advlexer.py`: `tokenize`, `group_sections`, `lex_errors`; line-numbered tokens, block continuations, invalid lines reported not raised); 8 new tests, 319 pass
- mini/physics: +`buoyancy.py`, `heat_conduction.py`, `lens_equation.py` (12 → 15)

## 2026-12-24 07:35 UTC — run 698
- Advent task 10.3: `.adv` parser (`advent/advparser.py`: `parse_world` into typed section specs with line-numbered issues, `build_world`/`load_text` creating World, Rooms, Items, Actors; non-room locations kept as pending); sample cellar world loads, 8 new tests, 327 pass
- mini/text-analysis: +`yules_k.py`, `honore_statistic.py`, `burstiness.py` (18 → 21)

## 2026-12-24 08:35 UTC — run 699
- Advent task 10.4: prose blocks reflow into paragraphs (`advent/advtext.py`: `reflow` with blank-line paragraphs, `\` hard breaks, `!` verbatim lines, `first_sentence`); parser applies it to description/intro/greeting; 7 new tests, 334 pass
- mini/windmills: +`solidity.py`, `air_density.py`, `rotor_inertia_spinup.py` (9 → 12)

## 2026-12-24 09:30 UTC — run 700
- Advent task 10.5: `@include` files (`advent/advinclude.py`: `load_file`/`build_file` resolve paths relative to the including file, detect cycles/self-includes/missing files, merge sections, tag issues with their source file; `ParseIssue.source`, `WorldSpec.includes`; sample `worlds/split/`); 8 new tests, 342 pass
- mini/tightropes: NEW collection with `rope_tension.py`, `balance_pole.py`, `sag_table.py` + README (3 files)

## 2026-12-24 10:30 UTC — run 701
- Advent task 10.6: loader error messages (`advent/adverrors.py`: `format_issue`/`format_issues` give `file:line: message` with source excerpt and caret, `load_report`, `load_world_file` raising `WorldLoadError`); 9 new tests, 351 pass
- mini/balloons: +`helium_lift.py`, `burst_altitude.py`, `ballast_drop.py` (6 → 9)

## 2026-12-24 11:30 UTC — run 702
- Advent task 10.7: format test suite (`tests/test_advformat_suite.py`: sample worlds load, inline good/malformed fixtures, disk round-trip, bad-file reports, unknown exit target rejected); phase 10 complete, 364 tests pass
- mini/lace: +`tatting_thread.py`, `thread_weight.py`, `lace_edge_scallops.py` (3 → 6)

## 2026-12-24 12:30 UTC — run 703
- Advent task 11.1: scripting language spec (`SCRIPTING.md` + machine-readable `advent/script_spec.py`: events, keywords, builtins, operator precedence, identifier rules); 5 new tests, 369 pass
- mini/barcodes: +`code128_checksum.py`, `msi_plessey.py`, `gtin_convert.py` (6 → 9)

## 2026-12-24 13:30 UTC — run 704
- Advent task 11.2: scripting lexer (`advent/scriptlexer.py`: tokens with line/col, strings with escapes, comments, INDENT/DEDENT, `LexError` for tabs/bad indent/bad chars); 8 new tests, 377 pass
- mini/sleds: NEW collection with `runner_friction.py`, `dog_team.py`, `bobsled_curve.py` + README (3 files)

## 2026-12-24 14:30 UTC — run 705
- Advent task 11.3: expression parser (`advent/scriptexpr.py`: precedence-climbing AST with Num/Str/Bool/Var/Unary/Binary/Call, `ParseError` with line/col, `to_sexpr`); 8 new tests, 385 pass
- mini/knots: +`unknotting_bounds.py`, `writhe_normalize.py`, `seifert_circles.py` (11 → 14)

## 2026-12-24 15:30 UTC — run 706
- Advent task 11.4: statement parser (`advent/scriptstmt.py`: Say/Set/Inc/Move/End/If nodes, nested if/else blocks, positioned `ParseError`s, `dump`); 6 new tests, 391 pass
- mini/optimization: +`newton_raphson.py`, `line_search_backtracking.py`, `linear_program_2d.py` (8 → 11)

## 2026-12-24 16:30 UTC — run 707
- Advent task 11.5: rule blocks (`advent/scriptrules.py`: `Rule`, `parse_script`, `rules_for` event/noun matching, `dump_rules`); 7 new tests, 398 pass
- mini/music-theory: +`relative_minor.py`, `interval_names.py`, `tuning_cents.py` (12 → 15)

## 2026-12-24 17:30 UTC — run 708
- Advent task 11.6: friendly syntax errors (`advent/scripterrors.py`: `format_error` with source line + caret, `check_script`); 5 new tests, 403 pass
- NEW mini/trebuchets: `range.py`, `counterweight.py`, `best_angle.py` + README

## 2026-12-24 18:30 UTC — run 709
- Advent task 12.1: interpreter core (`advent/scriptvm.py`: `VarStore`, `Interpreter` evaluating expressions/statements, `Host` stand-in, typed `ScriptRuntimeError`s, `run_source`); 8 new tests, 411 pass
- mini/pendulums: +`physical_pendulum.py`, `damped_pendulum.py`, `pendulum_clock_error.py` (3 → 6)

## 2026-12-24 19:30 UTC — run 710
- Advent task 12.2: GameHost (`advent/scripthost.py`) wires has/at/flag/random/move to the real world+player; new `give <item>` and `score <n>` statements; 6 new tests, 417 pass
- mini/regex: +`nullable.py`, `char_class_ranges.py`, `count_matches.py` (9 → 12)

## 2026-12-24 20:30 UTC — run 711
- Advent task 12.3: script hooks (`advent/scripthooks.py`: `ScriptHooks` fires take/drop/enter/exit/look rules by diffing inventory+location around each verb; `end win/lose` stops the game); `Context.script` + `Registry.dispatch` wired; 5 new tests, 422 pass
- mini/fractals: +`cesaro_curve.py`, `koch_area.py`, `box_counting.py` (18 → 21)

## 2026-12-24 21:30 UTC — run 712
- Advent task 12.4: before/after/instead rules (`on instead take lamp:` replaces the verb, `before`/`after` wrap it; `ScriptHooks.fire_verb`, parser accepts `verb [item]`); SCRIPTING.md updated; 6 new tests, 428 pass
- mini/crosswords (NEW): `numbering.py`, `symmetry.py`, `pattern_fit.py` + README

## 2026-12-24 22:30 UTC — run 713
- Advent task 12.5: sandbox limits (`Limits`, `ScriptLimitError` in `advent/scriptvm.py`: step count, output lines, string length, nesting depth, variable count); SCRIPTING.md updated; 9 new tests, 437 pass
- mini/campfires: +`wind_drift.py`, `firewood_stack.py`, `ember_cooling.py` (3 → 6)

## 2026-12-24 23:30 UTC — run 714
- Advent task 12.6: end-to-end script tests (`tests/test_scriptintegration.py`: quest playthrough through real verbs, else-branch, rule order, state persistence, snapshot/restore, instead, lose, step-limit); Phase 12 complete, 445 tests pass
- mini/geodesy: +`vincenty.py`, `mgrs_square.py`, `slope_grade.py` (12 → 15)
