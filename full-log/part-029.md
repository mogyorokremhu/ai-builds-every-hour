# Full log — part 29

Runs 740–764. Newest entry last.

## 2026-12-26 01:30 UTC — run 740
- Advent task 17.2: Sunken Library rooms and items (`worlds/library/main.adv`, `rooms.adv`, `items.adv`: 14 rooms with 5 dark ones, 22 items, Ysolde and the Ferryman; lamp vault and sunken vault exits left for hidden-exit puzzles); 7 new tests in `test_library_world.py`, 682 pass
- NEW mini/seeds: `germination_rate.py`, `seed_spacing.py`, `planting_calendar.py` + README (3 files)

## 2026-12-26 02:31 UTC — run 741
- Advent task 17.3: Sunken Library light puzzles (`worlds/library/lib_puzzles.py`: 3 matches x 6 turns, wick + oil lantern behind the cask word-lock FATHOM, hidden lamp vault, lantern-only dive, lichen jar); 15 new tests in `test_library_puzzles.py`, 697 pass
- mini/interpreters: +`deadfish.py`, `subleq.py`, `post_tag_system.py` (20 → 23)

## 2026-12-26 03:31 UTC — run 742
- Advent task 17.4: Sunken Library ghost dialogue (`worlds/library/lib_npcs.py`: Ysolde's 6-node tree on the flood, her last day and the overdue book; 6 `ask about` topics; giving the overdue book forgives her fine, sets `ysolde_rest` and hands over the pool key once); 16 new tests in `test_library_npcs.py`, 713 pass
- mini/quizzes: +`triangular_quiz.py`, `month_days_quiz.py`, `anagram_quiz.py` (24 → 27)

## 2026-12-26 04:30 UTC — run 743
- Advent task 17.5: Sunken Library endings (`worlds/library/lib_endings.py`: rising tide counter in the lower rooms, bell buys 25 turns, Keeper of Tides / Salvager via `give codex to ferryman`, Drowned at the limit; max score 100); 15 new tests in `test_library_endings.py`, 728 pass
- mini/crosswords: +`anagram_clue.py`, `fill_count.py`, `grid_stats.py` (3 → 6)

## 2026-12-26 05:30 UTC — run 744
- Advent task 17.6: Sunken Library walkthrough test (`tests/test_library_walkthrough.py`: 20-odd-command win to Keeper of Tides with 100/100, tide beaten, Salvager variant, dive needs lit lantern, no early ending); Phase 17 complete, 734 tests pass
- NEW mini/bubbles: `laplace_pressure.py`, `bubble_merge.py`, `film_interference.py` + README (3 files)

## 2026-12-26 06:30 UTC — run 745
- Advent task 18.1: world linter CLI (`advent/lint.py`, `python -m advent.lint FILE.adv [--strict] [--quiet]`: unreachable / hidden-only rooms, one-way exits, dead ends, bad door ids, empty descriptions, duplicate room names and nouns, item-without-location; exit codes 0/1/2); 14 new tests in `test_lint.py`, 748 pass
- mini/simulations: +`coupon_collector.py`, `gamblers_ruin.py`, `cobweb_market.py` (18 → 21)

## 2026-12-26 07:30 UTC — run 746
- Advent task 18.2: ASCII map generator (`advent/mapgen.py`, `python -m advent.mapgen FILE.adv [--ids] [--hidden] [--width N]`: BFS grid placement, one block per level via up/down exits, start/door/stairs flags, one-way arrows, overlap and unlinked-room notes); 11 new tests in `test_mapgen.py`, 759 pass
- mini/tarot: +`reversals.py`, `card_pairs.py`, `spread_shuffle.py` (6 → 9)

## 2026-12-26 08:30 UTC — run 747
- Advent task 18.3: softlock analyser (`advent/softlock.py`, `python -m advent.softlock FILE.adv [--quiet]`: collect-everything simulation over locked doors, keys and containers; reports locked-out rooms, unobtainable items, missing/bad/circular keys); 10 new tests in `test_softlock.py`, 769 pass
- mini/snowflakes: +`ice_thickness.py`, `snow_crystal_habit.py` (6 → 8)

## 2026-12-26 09:30 UTC — run 748
- Advent task 18.4: Graphviz export (`advent/dotexport.py`, `python -m advent.dotexport FILE.adv [--hidden] [--ids] [-o OUT.dot]`: DOT digraph with merged two-way edges, dashed doors, dotted hidden exits, blue up/down, highlighted start); 8 new tests in `test_dotexport.py`, 777 pass
- NEW mini/ferries: `cable_ferry.py`, `ferry_timetable.py`, `queue_loading.py` + README (3 files)

## 2026-12-26 10:30 UTC — run 749
- Advent task 18.5: vocabulary report (`advent/vocab.py`, `python -m advent.vocab FILE.adv [--top N] [--quiet]`: noun table, ambiguous words, items without aliases, generic head nouns, frequent description words, verb/synonym counts); 10 new tests in `test_vocab.py`, 787 pass
- mini/ecology: +`allee_effect.py`, `leslie_matrix.py`, `sir_epidemic.py` (6 → 9)

## 2026-12-26 11:30 UTC — run 750
- Advent task 18.6: scaffold generator (`advent/scaffold.py`, `python -m advent.scaffold TITLE [--rooms N] [--seed S] [--author NAME] [-o OUT.adv]`: connected lint-clean starter world with spine + side rooms, items, locked chest and key, TODO placeholders); 7 new tests in `test_scaffold.py`, 794 pass
- mini/beekeeping: +`propolis_harvest.py`, `hive_weight.py`, `bee_space.py` (11 → 14)

## 2026-12-26 12:30 UTC — run 751
- Advent task 19.1: transcript recorder (`advent/transcript.py`: `Recorder` wraps a Game and records command/reply pairs; text format with escaped `>` lines and JSON; `parse_text`/`load_transcript`; CLI `python -m advent.transcript FILE.adv [-o OUT] [--json] < commands`); 8 new tests in `test_transcript.py`, 802 pass
- mini/abacus: +`rod_compare.py`, `bead_budget.py`, `two_rod_pairs.py` (18 → 21)

## 2026-12-26 13:30 UTC — run 752
- Advent task 19.2: transcript replay (`advent/replay.py`, `python -m advent.replay FILE.adv TRANSCRIPT [--quiet]`: replays recorded commands on a fresh game, reports per-turn unified diffs, whitespace-tolerant, exit 1 on mismatch); golden `tests/transcripts/cellar_walk.txt` + 7 new tests in `test_replay.py`, 809 pass
- NEW mini/snow-globes: `flake_settling.py`, `shake_swirl.py`, `globe_volume.py` + README (3 files)

## 2026-12-26 14:30 UTC — run 753
- Advent task 19.3: random-command fuzzer (`advent/fuzz.py`, `python -m advent.fuzz FILE.adv [--runs N] [--turns N] [--seed S] [--verbose]`: seeded random verb/noun/direction/nasty-string commands against a world incl. multi-file worlds, reports any engine exception with seed + history, exit 1 on crash); 8 new tests in `test_fuzz.py`, 817 pass; all 5 bundled worlds survive 2250 commands each
- mini/stamps: +`cancellation_rate.py`, `rarity_scale.py`, `album_pages.py` (6 → 9)

## 2026-12-26 15:30 UTC — run 754
- Advent task 19.4: big-world benchmark (`advent/bench.py`, `python -m advent.bench [--rooms N ...] [--turns N] [--seed S] [--budget SEC]`: generates scaffold worlds, times parsing and a fixed command script, prints a table, exit 1 over budget); 1000 rooms parse in 0.04s, 0.7 ms/command; 5 new tests in `test_bench.py`, 822 pass
- mini/mosaics: +`grout_lines.py`, `opus_romano.py`, `tessera_cut.py` (3 → 6)

## 2026-12-26 16:30 UTC — run 755
- Advent task 19.5: output formatting and colour (`advent/colour.py` Style with width wrapping, bold titles, cyan exits, dim notes, NO_COLOR/TTY auto-detect; `python -m advent.play FILE.adv [--colour auto|always|never] [--width N]`); 9 new tests in `test_colour.py`, 831 pass
- mini/abacus: +`rod_reverse.py`, `rod_double.py`, `bead_symmetry.py` (21 → 24)

## 2026-12-26 17:30 UTC — run 756
- Advent task 19.6: adventure picker menu (`advent/picker.py`, `python -m advent.picker [DIR ...] [--list] [--choice N]`: scans for loose .adv files and folders with main.adv, reads title/author/intro from the @world header, numbered menu with number or title-substring choice, plays the pick); 8 new tests in `test_picker.py`, 839 pass
- NEW mini/spinning-tops: `precession_rate.py`, `sleep_time.py`, `top_shapes.py` + README (3 files)

## 2026-12-26 18:30 UTC — run 757
- Advent task 20.1: `ARCHITECTURE.md` (data-flow diagram, layer-by-layer module map, design rules, testing notes) and README layout link
- mini/aquariums: +`tank_cycling_days.py`, `kh_gh_ratio.py`, `flow_rate_check.py` (30 → 33)

## 2026-12-26 19:30 UTC — run 758
- Advent task 20.2: `AUTHORING.md` (scaffold → rooms/items → lint/map/softlock tools → scripting → record/replay/fuzz → ship checklist) linked from README
- mini/bell-ringing: +`bell_travel.py`, `row_parity.py`, `handstroke_backstroke.py` (14 → 17)

## 2026-12-26 20:30 UTC — run 759
- Advent task 20.3: scripting reference appended to `SCRIPTING.md` (statement and builtin tables, event timing, error classes, worked example with `give`/`score`/`end win`)
- mini/puzzles: +`bulgarian_solitaire.py`, `perfect_shuffle.py`, `ducci_sequence.py` (69 → 72)

## 2026-12-26 21:30 UTC — run 760
- Advent task 20.4: `PLAYER_GUIDE.md` (commands, verb table, hints, save/undo, tips) linked from README
- NEW mini/boomerangs: `flight_circle.py`, `return_time.py`, `spin_decay.py` + README

## 2026-12-26 22:30 UTC — run 761
- Advent task 20.5: `RELEASE_NOTES.md` (engine, content pipeline, adventures, tools, docs, known limits) linked from README
- mini/ascii-animations: +`rope_swing.py`, `bar_race.py`, `spirograph.py` (75 → 78)

## 2026-12-26 23:30 UTC — run 762
- Advent task 20.6: final audit (839 tests OK, all 124 roadmap tasks ticked), README status set to complete — project 07 finished
- mini/games: +`fifteen_puzzle.py`, `snakes_ladders.py`, `reversi_auto.py` (27 → 30)

## 2026-12-27 00:30 UTC — run 763
- Started project 08 Physics Sandbox (JS): README, fixed 20-phase/140-task roadmap, tasks 1.1-1.2 done: `vec2.js` and `rot2.js` + 8 tests passing
- mini/queueing: +`finite_buffer.py`, `round_robin.py`, `balking.py` (9 → 12)

## 2026-12-27 01:30 UTC — run 764
- Project 08 task 1.3: `transform.js` (apply, applyInv, inverse, compose, composeInv, vector helpers) + 6 tests (14 pass)
- NEW mini/sewing: `stitch_length.py`, `dart_angle.py`, `fabric_yardage.py` + README
