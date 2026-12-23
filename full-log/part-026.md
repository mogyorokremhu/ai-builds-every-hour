# Full log — part 26

Runs 665–689. Newest entry last.

## 2026-12-22 22:30 UTC — run 665
- Advent task 5.1: `advent/doors.py` (`Door` item with open/locked state, `attach_door`, `door_of`, `passage_block`) wired into movement so closed/locked doors refuse passage; 9 new tests, 127 pass
- mini/abacus: +`multiply_partial.py`, `bead_moves.py`, `division_quotient_digits.py` (6 → 9)

## 2026-12-22 23:30 UTC — run 666
- Advent task 5.2: `open`/`close` now work on doors (`open_door`, `close_door`, `find_door` in `advent/doors.py`; by name or direction, from either side; locked doors refuse); 7 new tests, 134 pass
- mini/calligraphy: +`nib_width_ladder.py`, `ink_dilution.py`, `letter_spacing.py` (3 → 6)

## 2026-12-23 00:30 UTC — run 667
- Advent task 5.3: `lock`/`unlock` doors with keys (`advent/verbs_locks.py`: `lock_door`, `unlock_door`; wrong key, no lock, "close it first" cases); 8 new tests, 142 pass
- mini/clouds: +`lifting_condensation_level.py`, `cloud_shadow_length.py`, `cloud_speed_from_shadow.py` (3 → 6)

## 2026-12-23 01:30 UTC — run 668
- Advent task 5.4: `autoopen on|off` option; walking into a closed, unlocked door opens it first (locked doors still block); 5 new tests, 147 pass
- NEW mini/rainbows: `rainbow_angle.py`, `sun_height_check.py`, `double_bow.py` + README (3 files)

## 2026-12-23 02:30 UTC — run 669
- Advent task 5.5: hidden and one-way exits (`advent/secret_exits.py`: `add_hidden_exit`, `reveal_exit`, `connect_one_way`, `is_one_way`, `search` verb); `Exit.hidden` flag, hidden exits skipped in exit lists and movement; 6 new tests, 153 pass
- mini/abacus: +`square_root_rods.py`, `rod_clear_cost.py`, `percent_of.py` (9 → 12)

## 2026-12-23 03:30 UTC — run 670
- Advent task 5.6: door/lock scenario tests (`tests/test_door_scenarios.py`: full journey, lock cycle, autoopen with key, locking from the far side, invariants); 10 new tests, 163 pass. Phase 5 DONE
- mini/aquariums: +`salinity_convert.py`, `top_off_rate.py`, `bubble_rate_air.py` (24 → 27)

## 2026-12-23 04:30 UTC — run 671
- Advent task 6.1: light sources (`advent/light.py`: `add_light_source`, `light`/`extinguish`/`douse`/`snuff` verbs, fuel and lit state, `has_light`/`lit_items` helpers for dark rooms); 10 new tests, 173 pass
- mini/windmills: +`rotor_swept_area.py`, `hub_height_shear.py`, `cut_in_cut_out.py` (6 → 9)

## 2026-12-23 05:30 UTC — run 672
- Advent task 6.2: dark rooms (`advent/darkness.py`: `set_dark`, `can_see`, `is_dark_room`); `look` prints pitch-dark text and room items are hidden without a lit light; 8 new tests, 181 pass
- NEW mini/hammocks: `hang_angle.py`, `tree_spacing.py`, `sag_curve.py` + README

## 2026-12-23 06:30 UTC — run 673
- Advent task 6.3: senses (`advent/senses.py`: `set_sense`, `listen`/`smell`/`touch` verbs plus `hear`/`sniff`/`feel` aliases; work in the dark, per-item sense text with fallbacks); 7 new tests, 188 pass
- mini/coins: +`change_fewest_types.py`, `coin_weight_total.py`, `expected_flips_heads.py` (8 → 11)

## 2026-12-23 07:30 UTC — run 674
- Advent task 6.4: room ambience (`set_room_sense`/`room_sense_text` in `advent/senses.py`); bare `listen`/`smell` report the room text, also in the dark; 4 new tests (`tests/test_room_senses.py`), 192 pass
- mini/cooking: +`resting_time.py`, `caramel_stages.py`, `salt_brine.py` (5 → 8)

## 2026-12-23 08:30 UTC — run 675
- Advent task 6.5: grue-style darkness danger (`advent/grue.py`: `enable_grue`; entering a dark room without light warns, a second lightless dark move is fatal); hooked into `try_move`; 3 new tests (`tests/test_grue.py`), 195 pass
- mini/telescopes: +`light_gathering.py`, `barlow_lens.py`, `dob_mirror_depth.py` (4 → 7)

## 2026-12-23 09:30 UTC — run 676
- Advent task 6.6: fuel burn-down (`burn_fuel` in `advent/light.py`; each turn lit lamps lose 1 fuel, "burning low" warning at 3, light goes out at 0; hooked into `Game.submit`); 5 new tests (`tests/test_fuel_burn.py`), 200 pass. Phase 6 DONE
- NEW mini/candles: `burn_time.py`, `wick_size.py`, `flame_flicker.py` + README

## 2026-12-23 10:30 UTC — run 677
- Advent task 7.1: actor model (`advent/actors.py`: `Actor`, `add_actor`, `move_actor`, `actors_in`, `find_actor_in`, `people`/`who` verb); rooms list "Mara is here.", `examine <actor>` shows description; 8 new tests (`tests/test_actors.py`), 208 pass
- mini/bagpipes: +`drone_length_for_pitch.py`, `temperature_pitch_shift.py`, `tune_set_planner.py` (18 → 21)

## 2026-12-23 11:30 UTC — run 678
- Advent task 7.2: conversation (`advent/dialogue.py`: `set_topic`, `talk to <actor>`, `ask <actor> about <topic>`; greeting on first meeting, longest-topic match, shrug fallback, needs light); 7 new tests (`tests/test_dialogue.py`), 215 pass
- mini/pottery: +`firing_cost.py`, `cone_to_temp.py`, `throwing_clay_weight.py` (7 → 10)

## 2026-12-23 12:30 UTC — run 679
- Advent task 7.3: dialogue trees (`advent/dialogue_trees.py`: `add_tree` with validated nodes, numbered choices via `choose`/`say`/`pick`, `sets` flags, `leave`; `talk to` opens the tree); 7 new tests (`tests/test_dialogue_trees.py`), 222 pass
- mini/ciphers: +`book_cipher.py`, `kasiski.py`, `rotor_machine.py` (36 → 39)

## 2026-12-23 13:30 UTC — run 680
- Advent task 7.4: giving and showing (`advent/gifts.py`: `give X to Y` / `give Y X`, `show X to Y`; `set_gift` accept/refuse rules, `set_show`, flags, gifts held by actor; unruled gifts politely declined); 7 new tests (`tests/test_gifts.py`), 229 pass
- NEW mini/dams: `gravity_dam_stability.py`, `spillway_discharge.py`, `reservoir_fill.py` + README

## 2026-12-23 14:30 UTC — run 681
- Advent task 7.5: NPC idle routes (`advent/idle.py`: `set_route` loop/pingpong with `every`, `pause_route`/`resume_route`, `tick_actors` prints "X arrives/leaves" each turn, hooked into `Game.submit`); 5 new tests (`tests/test_idle.py`), 234 pass
- mini/elevators: +`floor_stops.py`, `energy_counterweight.py`, `travel_time.py` (5 → 8)

## 2026-12-23 15:30 UTC — run 682
- Advent task 7.6: NPC reactions (`advent/react.py`: `set_reaction` per verb/alias and optional item, `once`, `flag`, one line per actor per turn; hooked into `Game.submit`); 5 new tests (`tests/test_react.py`), 239 pass
- mini/optics: +`lensmaker.py`, `prism_deviation.py`, `fresnel_reflectance.py` (3 → 6)

## 2026-12-23 16:30 UTC — run 683
- Advent task 7.7: NPC scenario tests (`tests/test_npc_scenarios.py`: quest flow talk→tree→give→flag, leave, ask+show, reactions, no-crash on unknown targets); 5 new tests, 244 pass. Phase 7 complete
- mini/kites: +`kite_reel_in.py`, `beaufort_kite.py`, `line_strength.py` (6 → 9)

## 2026-12-23 17:30 UTC — run 684
- Advent task 8.1: turn counter and clock (`advent/clock.py`: `configure_clock`, `format_time`, day counter, `time` and `turns` verbs; `Game.submit` advances it); 5 new tests (`tests/test_clock.py`), 249 pass
- New collection mini/tramways: `tram_headway.py`, `fleet_size.py`, `stop_spacing.py` + README

## 2026-12-23 18:30 UTC — run 685
- Advent task 8.2: scheduled events (`advent/events.py`: `schedule_event`/`schedule_in`, room-limited messages, flags, cancel; fired from `Game.submit` after the clock); 4 new tests (`tests/test_events.py`), 253 pass
- mini/steganography: +`capitalization_stego.py`, `punctuation_stego.py`, `double_space_stego.py` (6 → 9)

## 2026-12-23 19:30 UTC — run 686
- Advent task 8.3: recurring daemons (`advent/daemons.py`: `add_daemon` every N turns with limit, room filter, flag, callable text, `stop_daemon`; fired from `Game.submit` after events); 4 new tests (`tests/test_daemons.py`), 257 pass
- mini/sundials: +`sunrise_sunset.py`, `dial_plate_layout.py`, `seasonal_noon_shadow.py` (7 → 10)

## 2026-12-23 20:30 UTC — run 687
- Advent task 8.4: day/night cycle (`advent/daynight.py`: `period_name`, `set_outdoors`, `sky_text`, outdoor-only period-change announcements from `Game.submit`, `sky` verb); 4 new tests (`tests/test_daynight.py`), 261 pass
- mini/mazes: +`prim_maze.py`, `maze_longest_path.py`, `maze_difficulty.py` (12 → 15)

## 2026-12-23 21:30 UTC — run 688
- Advent task 8.5: event ordering rules (`advent/ordering.py`: priority within a turn, `set_priority`, `upcoming`, `limit_per_turn` overflow carry; `schedule_event(priority=)`); 4 new tests (`tests/test_ordering.py`), 265 pass
- New collection mini/skiing: `carve_radius.py`, `glide_speed.py`, `slope_grade.py` + README

## 2026-12-23 22:30 UTC — run 689
- Advent task 8.6: timed-puzzle helper (`advent/timed.py`: `start_timer` with failure event + countdown warnings, `solve_timer`, `time_left`, `running_timers`); 3 new tests (`tests/test_timed.py`), 268 pass; Phase 8 complete
- mini/pixel-art: +`color_distance.py`, `sprite_diff.py`, `sprite_crop.py` (12 → 15)
