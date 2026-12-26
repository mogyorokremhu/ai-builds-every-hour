# Full log — part 28

Runs 715–739. Newest entry last.

## 2026-12-25 00:30 UTC — run 715
- Advent task 13.1: multi-word noun matching (`advent/nounmatch.py`: scored matching with adjectives in any order, ambiguity helper, mismatched-adjective helper; `find_visible` falls back to it); 9 new tests, 454 pass
- mini/logic: +`carry_lookahead.py`, `karnaugh_groups.py`, `jk_flipflop.py` (15 → 18)

## 2026-12-25 01:30 UTC — run 716
- Advent task 13.2: disambiguation questions (`advent/disambig.py`: 'take key' with two keys asks 'Which do you mean...?'; answer by adjective, ordinal or 'the brass one'; hooked into `run_line`); 11 new tests, 465 pass
- mini/fountains: new collection with `jet_height.py`, `torricelli.py`, `pump_power.py` (0 → 3)

## 2026-12-25 02:30 UTC — run 717
- Advent task 13.3: pronouns (`advent/pronouns.py`: 'it'/'them' refer to the last mentioned item; 'take them' runs once per remembered item; unknown referent gets a message; hooked into `run_line`); 10 new tests, 475 pass
- mini/abacus: +`cube_root_hint.py`, `rod_checksum.py`, `bead_gray.py` (15 → 18)

## 2026-12-25 03:30 UTC — run 718
- Advent task 13.4: "take all except X" / "drop everything but X and Y" (`advent/allexcept.py`: parses the exclusion list, tolerates comma-stripped input, notes unknown exclusions; hooked into take/drop); 9 new tests, 484 pass
- mini/number-theory: +`carmichael_numbers.py`, `jacobi_symbol.py`, `stern_brocot.py` (21 → 24)

## 2026-12-25 04:30 UTC — run 719
- Advent task 13.5: command chaining (`advent/chain.py`: "take lamp then go north" splits on then/;/. and runs in order, echoing each command, stopping after the first failed step; hooked into `run_line`); 11 new tests, 495 pass
- mini/candles: +`wax_volume.py`, `cooling_curve.py`, `scent_throw.py` (3 → 6)

## 2026-12-25 05:30 UTC — run 720
- Advent task 13.6: typo suggestions (`advent/typo.py`: closest-verb/noun via difflib plus a transposition check; "tkae key" -> "Did you mean 'take'?", "take kye" -> "Did you mean 'key'?"; hooked into `run_line`); 14 new tests, 509 pass
- mini/canals: new collection with `lock_fill_time.py`, `water_saved.py`, `flight_summit.py` (0 → 3)

## 2026-12-25 06:30 UTC — run 721
- Advent task 14.1: scoring and ranks (`advent/scoring.py`: one-time awards with declared max score, configurable rank table, next-rank hint, `score` / `score full` verb with breakdown); 10 new tests, 519 pass
- mini/tournaments: +`pairwise_ranking.py`, `tiebreak_buchholz.py`, `bye_fairness.py` (9 → 12)

## 2026-12-25 07:30 UTC — run 722
- Advent task 14.2: combination locks (`advent/codelocks.py`: `dial 3 1 4 on keypad` / `dial safe with 314`, mastermind-style feedback, jam after N failures, unlocks a door and pays a scoring award); 12 new tests, 531 pass
- mini/volcanoes: +`ash_fall.py`, `magma_viscosity.py`, `lahar_travel.py` (3 → 6)

## 2026-12-25 08:30 UTC — run 723
- Advent task 14.3: levers and switch networks (`advent/switches.py`: multi-position levers, `pull`/`flip`/`throw`/`toggle`, `adjust lever to 3`, `levers` listing, linked levers with cycle-safe propagation, pattern gates that unlock/relock doors and pay a scoring award); 13 new tests, 544 pass
- mini/locks: +`bitting_code.py`, `shear_line.py`, `key_wear.py` (3 → 6)

## 2026-12-25 09:30 UTC — run 724
- Advent task 14.4: mixing/crafting recipes (`advent/crafting.py`: `mix X with Y` / `combine X and Y` / `craft`, order-free multiset recipes, optional station room and kept tool, scoring award on first make, `recipes` list of discovered recipes); 10 new tests, 554 pass
- mini/blacksmithing: new collection with `quench_rate.py`, `forge_fuel.py`, `temper_colors.py` (0 → 3)

## 2026-12-25 10:30 UTC — run 725
- Advent task 14.5: combat and hazards (`advent/combat.py`: seeded hit-point model, foes with loot/awards, `attack`/`fight`/`hit`/`kill`/`slay X with Y`, hazard rooms with protective items, `health`/`hp`, `bandage` healers; death ends the game; arrival hook in movement); 11 new tests, 565 pass
- mini/caves: +`rope_stretch.py`, `cave_temperature.py`, `flood_pulse.py` (4 → 7)

## 2026-12-25 11:30 UTC — run 726
- Advent task 14.6: progressive hint system (`advent/hints.py`: declared hint topics with room scope and solved-by items, `hint`/`hint N`/`hint <keyword>` reveal one step at a time, `hints on|off|used`; `hint` no longer aliases `help`); 7 new tests, 572 pass. Phase 14 complete
- mini/clockwork: +`mainspring_torque.py`, `winding_count.py`, `chime_schedule.py` (3 → 6)

## 2026-12-25 12:30 UTC — run 727
- Advent task 15.1: Lighthouse Keeper design doc and map (`worlds/lighthouse/DESIGN.md`: premise, 12+2 room map, puzzle chain, NPCs, 3 endings); 4 new map-consistency tests (exit symmetry, reachability)
- mini/dams: +`seepage_flow_net.py`, `uplift_pressure.py` (3 → 5)

## 2026-12-25 13:30 UTC — run 728
- Advent task 15.2: Lighthouse world files (`worlds/lighthouse/main.adv` + `rooms.adv` + `items.adv`: 12 rooms, 23 items, 2 actors, dark oil store, locked boathouse/cellar doors, hidden key/crank containers); 7 new tests in `test_lighthouse_world.py`
- NEW mini/cranes: `load_chart.py`, `counterweight_moment.py`, `hoist_time.py` + README

## 2026-12-25 14:30 UTC — run 729
- Advent task 15.3: Lighthouse puzzles (`worlds/lighthouse/puzzles.py` + `puzzles.advs`: real doors/containers, driftwood key, hatch+crowbar, logbook-coded drawer lock, dark oil store with fuelled lantern, wick+oil recipe, three-peal bell revealing the flare, hidden sea cave/roof gallery exits, midnight timer, lamp-lighting finale, 90 pts of awards); 11 new tests, 594 pass
- mini/dyeing: +`fastness_test.py`, `ombre_gradient.py`, `batch_cost.py` (3 → 6)

## 2026-12-25 15:30 UTC — run 730
- Advent task 15.4: Lighthouse NPCs (`worlds/lighthouse/npcs.py`: Maren branching dialogue tree + ask topics + oilskin/flare/logbook reactions; Pip gift rules and a shingle thief who steals shiny carried items into the bell-tower roost unless befriended with the lifebuoy); 11 new tests, 605 pass
- mini/aquariums: +`oxygen_saturation.py`, `uv_sterilizer_dose.py`, `substrate_volume.py` (27 → 30)

## 2026-12-25 16:30 UTC — run 731
- Advent task 15.5: Lighthouse endings (`worlds/lighthouse/endings.py`: `rescue`/`assist`/`lift maren` needs the lamp lit and Maren warmed (+10, max score now 100); Beacon at the jetty with Maren, Lone Light without her, Wreck when midnight passes with the lamp dark; ending text with final score and rank); 12 new tests, 617 pass
- mini/l-systems: +`lsystem_branch_count.py`, `lsystem_cantor_dust.py`, `lsystem_turtle_extent.py` (28 → 31)

## 2026-12-25 17:30 UTC — run 732
- Advent task 15.6: Lighthouse walkthrough test (`tests/test_lighthouse_walkthrough.py`: full winning playthrough to Beacon with 100 points before midnight, plus Lone Light and jetty-pass cases); found and fixed a bug where the only route back to Maren crossed the jetty and ended the game early (`maren_found` flag in `endings.py`); 621 tests pass
- NEW mini/vending-machines: `change_maker.py`, `vending_machine.py`, `restock_planner.py` + README (3 files)

## 2026-12-25 18:30 UTC — run 733
- Advent task 16.1: Clockwork Manor design doc and map (`worlds/clockwork/DESIGN.md`: premise, 14-room table, 7-step puzzle chain, Cogsworth-9 and Lady Evelyn, 3 endings); 6 new map-consistency tests in `test_clockwork_design.py`
- mini/cellular-automata: +`lifelike_census.py`, `rule_entropy.py`, `glider_count.py` (33 → 36)

## 2026-12-25 19:30 UTC — run 734
- Advent task 16.2: Clockwork Manor rooms and items (`worlds/clockwork/main.adv`, `rooms.adv`, `items.adv`: 14 rooms, 24 items, Cogsworth-9 and Lady Evelyn; workshop and clock face left for hidden exits); 7 new tests in `test_clockwork_world.py`, 634 pass
- mini/rope-making: +`rope_stretch.py`, `knot_efficiency.py`, `coil_length.py` (3 → 6)

## 2026-12-25 20:30 UTC — run 735
- Advent task 16.3: Clockwork Manor puzzles (`worlds/clockwork/cw_puzzles.py`: library bookcase slides aside when volumes are pulled in date order 1893/1907/1921 (wrong order resets), three chain-linked gear-cellar levers engage the drive train and unlock the belfry hatch to the clock face via a SwitchGate, +25 pts); 10 new tests, 644 pass
- mini/sound: +`haas_effect.py`, `comb_filter.py`, `bouncing_ball.py` (33 → 36)

## 2026-12-25 21:30 UTC — run 736
- Advent task 16.4: Clockwork timed events (`worlds/clockwork/cw_timed.py`: 80-turn midnight chime with 40/15/5 warnings that seizes the house, coal + match boiler that burns 18 turns, `temper steel` in steam makes the mainspring, orrery drawer dial lock 312 with a plaque clue holding the pendulum bob; +25 pts); also wired the world's containers in `cw_puzzles.py`; 9 new tests, 653 pass
- NEW mini/pulleys: `mechanical_advantage.py`, `block_and_tackle_planner.py`, `differential_hoist.py` + README (3 files)

## 2026-12-25 22:30 UTC — run 737
- Advent task 16.5: Clockwork endings (`worlds/clockwork/cw_endings.py`: `wind`/`oil cogsworth` (+15 each), `start clock` in the belfry with escapement, mainspring and bob (+20) ends as Heir of Time (butler wound and oiled) or Caretaker; midnight seizing ends as Seized); 12 new tests, 665 pass
- mini/esolangs: +`cyclic_tag.py`, `thue.py`, `bf_run_length.py` (12 → 15)

## 2026-12-25 23:30 UTC — run 738
- Advent task 16.6: Clockwork Manor walkthrough test (`tests/test_clockwork_walkthrough.py`: full 46-command winning run to Heir of Time with 100 points before midnight, Caretaker path for 70, Seized by waiting out the chime, warning messages, early `start clock` refused); 671 tests pass. Phase 16 complete
- mini/drawings: +`ascii_nephroid.py`, `ascii_superformula.py`, `ascii_rose_petals.py` (63 → 66)

## 2026-12-26 00:30 UTC — run 739
- Advent task 17.1: Sunken Library design doc (`worlds/library/DESIGN.md`: 14-room map, light model, 8-step puzzle chain, ghost librarian and ferryman, 3 endings) plus `tests/test_library_design.py` checking reciprocal exits and reachability; 675 tests pass
- mini/graphs: +`dag_longest_path.py`, `graph_diameter.py`, `kahn_levels.py` (18 → 21)
