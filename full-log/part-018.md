# Full log — part 18
Runs 465–489. Newest entry last.

## 2026-12-08 08:30 UTC — run 465
- Starhaven (project 04) Phase 1: game state (`src/core/state.js`: newGame/moveTo/advanceDays/addLog) + versioned save/load with migrations and injectable storage (`src/core/save.js`); 4 new tests (13 pass)
- mini/tea: +`tea_blend.py`, `water_hardness.py`, `cold_brew.py` (6 → 9)

## 2026-12-08 09:30 UTC — run 466
- Starhaven (project 04) Phase 1 finished: canvas galaxy map (`index.html`, `style.css`, `src/main.js`, `src/ui/map.js`, pure pan/zoom maths in `src/ui/viewport.js`) with faction halos, hover info, click-to-travel; invariant tests (determinism, unique names, connectivity, save round-trip); 23 tests pass
- mini/bingo: +`odds.py`, `caller.py`, `cards_needed.py` (3 → 6)

## 2026-12-08 10:30 UTC — run 467
- Starhaven Phase 2 tasks 1–2: goods catalogue (`src/economy/goods.js`, 15 goods with base price/volume/legality) and per-system markets (`src/economy/market.js`, supply/demand from station + planet production profiles); `tests/economy.test.js`, 27 tests pass
- mini/automata: +`dfa_union_words.py`, `nfa_reverse.py`, `dfa_dot.py` (12 → 15)

## 2026-12-08 11:30 UTC — run 468
- Starhaven Phase 2 task 3: price model (`src/economy/pricing.js`) — scarcity-based mid price (clamped), bid/ask spread, faction taxes, black-market premium for contraband, bulk market impact; `tests/pricing.test.js`, 32 tests pass
- NEW mini/brewing: `abv_calc.py`, `strike_water.py`, `ibu_tinseth.py` + README (0 → 3)

## 2026-12-08 12:35 UTC — run 469
- Starhaven Phase 2 task 4: market simulation (`src/economy/simulation.js`) — daily drift to production equilibrium, gaussian noise, bounded stocks, player trade impact, deviation metric; `tests/simulation.test.js`, 39 tests pass
- mini/cellular-automata: +`replicator.py`, `serviettes.py`, `rule54.py` (27 → 30)

## 2026-12-08 13:30 UTC — run 470
- Starhaven Phase 2 task 5: random market events (`src/economy/events.js`) — shortage, glut, festival, embargo with durations, weighted rolls, supply/demand pressure, embargo check, expiry; `tests/events.test.js`, 45 tests pass
- mini/l-systems: +`lsystem_letter_freq.py`, `lsystem_longest_run.py`, `lsystem_stochastic.py` (21 → 24)

## 2026-12-08 14:35 UTC — run 471
- Starhaven Phase 2 task 6 (Phase 2 complete): trade panel — `src/economy/trade.js` (buy/sell, avg-cost profit ledger, price history, sparkline), `src/ui/trade.js` panel wired into `index.html`/`main.js`; `tests/trade.test.js`, 52 tests pass
- mini/data-structures: +`van_emde_boas.py`, `pairing_heap.py`, `disjoint_interval_set.py` (23 → 26)

## 2026-12-08 15:35 UTC — run 472
- Starhaven Phase 3 tasks 1–2: hull classes (`src/ship/hulls.js`, 7 hulls, ship factory) and cargo hold logic by volume with contraband flagging (`src/ship/hold.js`); `tests/ship.test.js`, 59 tests pass
- NEW mini/orienteering: `pace_count.py`, `bearing_calc.py`, `course_planner.py` + README (0 → 3)

## 2026-12-08 16:35 UTC — run 473
- Starhaven Phase 3 tasks 3–4: module catalogue (`src/ship/modules.js`, 11 modules in 5 types, capped stats) and shipyard (`src/ship/shipyard.js` — slot/type limits, buy/sell modules, hull trade-in with cargo carry-over); `tests/shipyard.test.js`, 65 tests pass
- mini/drawings: +`ascii_cycloid.py`, `ascii_butterfly_curve.py`, `ascii_astroid.py` (57 → 60)

## 2026-12-08 17:35 UTC — run 474
- Starhaven Phase 3 task 5: repairs and refuelling (`src/ship/repairs.js` — per-system prices from hashed local factor, station kind and faction tax; partial buys when short of credits; cheapest-system lookup); `tests/repairs.test.js`, 71 tests pass
- mini/physics: +`escape_velocity.py`, `rocket_equation.py`, `terminal_velocity.py` (9 → 12)

## 2026-12-08 18:35 UTC — run 475
- Starhaven Phase 3 task 6 (phase done): ship/inventory panel — `src/ship/overview.js` view-model (bars, slot/type rules as reasons, old-save ship fallback), `src/ui/ship.js` panel with refuel/repair/buy/sell, wired into `index.html`/`main.js`; `tests/overview.test.js`, 76 tests pass
- mini/text-analysis: +`tf_idf.py`, `hapax_legomena.py`, `sentence_lengths.py` (15 → 18)

## 2026-12-08 19:35 UTC — run 476
- Starhaven Phase 4 task 1 + planner core of task 2: jump graph (`src/world/jumps.js` — k-nearest edges + MST for guaranteed connectivity, fuel/day costs) and Dijkstra route planner by fuel/time/distance (`src/world/routes.js`); `tests/jumps.test.js` (checked against Bellman-Ford), 81 tests pass
- NEW mini/pendulums: `simple_pendulum.py`, `double_pendulum.py`, `foucault.py` + README

## 2026-12-08 20:30 UTC — run 477
- Starhaven Phase 4 task 2 done: route preview — `src/ui/routepreview.js` (view-model + route panel with fuel/time/distance modes, strand warning, Jump button), dashed route line on the map (`setRoute`), click now selects a destination instead of teleporting; `tests/routepreview.test.js`, 83 tests pass
- mini/regex: +`nfa_epsilon_closure.py`, `literal_prefix.py`, `regex_fuzzer.py` (6 → 9)

## 2026-12-08 21:35 UTC — run 478
- Starhaven Phase 4 task 3 done: game clock — `src/world/clock.js` (`passDays` ticks markets + market events per day with a per-day seeded RNG, `travel`, date labels), Jump now uses it and a date readout was added; `tests/clock.test.js`, 91 tests pass
- mini/fractals: +`sierpinski_carpet.py`, `vicsek_fractal.py`, `levy_c_curve.py` (15 → 18)

## 2026-12-08 22:35 UTC — run 479
- Starhaven Phase 4 task 4 done: data-driven travel encounters — `src/world/encounters.js` (derelict, distress call, patrol checkpoint, anomaly as weighted data with choices, costs, outcomes and effects; roll/resolve interpreter); `tests/encounters.test.js`, 98 tests pass
- mini/geodesy: +`utm_zone.py`, `maidenhead.py`, `latlon_grid.py` (9 → 12)

## 2026-12-08 23:30 UTC — run 480
- Starhaven Phase 4 task 5 done: encounter resolution UI — `src/ui/encounter.js` (pending encounter stored in state so it survives reload, deterministic roll after each Jump, choice view-model with unaffordable choices disabled, accessible dialog panel wired into `index.html`/`main.js`); fixed two bugs found by tests (anomaly gave non-existent good `crystal`; contraband check read a wrong field so patrol seizures never fired); `tests/encounter_ui.test.js`, 104 tests pass
- NEW mini/railways: `curve_superelevation.py`, `braking_distance.py`, `timetable_headway.py` + README (0 → 3)

## 2026-12-09 00:30 UTC — run 481
- Starhaven Phase 4 task 6 done: `tests/routing_encounters.test.js` (route optimality vs Bellman-Ford, leg/fuel accounting, encounter chance and weight statistics); Phase 5 task 1 done: `src/combat/model.js` (shield/armour/hull layers, energy/kinetic/explosive damage types, hit chance, energy budget) + `tests/combat_model.test.js`, 119 tests pass
- mini/logic: +`ripple_subtractor.py`, `priority_encoder.py`, `seven_segment.py` (12 → 15)

## 2026-12-09 01:35 UTC — run 482
- Starhaven Phase 5 task 2 done: `src/combat/loop.js` (battle state, actions fire/boost/evade/flee/hail, flee-chance formula, truce via hail, 40-turn stalemate cap, `availableActions` for the UI) + `tests/combat_loop.test.js`, 129 tests pass
- mini/bridges: +`pier_scour.py`, `load_combinations.py`, `natural_frequency.py` (8 → 11)

## 2026-12-09 02:35 UTC — run 483
- Starhaven Phase 5 task 3 done: `src/combat/ai.js` (aggressive / cautious / opportunist policies, `behaviourFor` maps faction trait + hull size, `policyFor` plugs into `createBattle`) + `tests/combat_ai.test.js`, 136 tests pass
- mini/quizzes: +`bitcount_quiz.py`, `digitsum_quiz.py`, `sequence_quiz.py` (18 → 21)

## 2026-12-09 03:35 UTC — run 484
- Starhaven Phase 5 task 4 done: `src/combat/aftermath.js` (salvage scrap, bounties, loot rolls, hold-aware victory payout, insurance premium/payout, death handling for insured/uninsured) + `tests/combat_aftermath.test.js`, 144 tests pass
- NEW mini/barcodes: `ean13_check.py`, `code39.py`, `isbn.py` + README (3 files)

## 2026-12-09 04:35 UTC — run 485
- Starhaven Phase 5 task 5 done: `src/ui/combat.js` (status-bar view-model, 5 action buttons with flee-chance hint, log, hit/boom CSS animations respecting reduced motion, `startFight`/`settleFight`) + `#combat` panel in index.html/style.css + `tests/combat_ui.test.js`, 148 tests pass
- mini/knots: +`torus_knot.py`, `jones_from_bracket.py`, `dowker_code.py` (8 → 11)

## 2026-12-09 05:35 UTC — run 486
- Starhaven Phase 5 task 6 done (Phase 5 complete): `tests/combat_balance.test.js` (seeded template-ship fights: termination, mirror fairness, heavier-beats-lighter, turn length, behaviour comparison); fixed `fleeChance` to use max energy so the second mover no longer escapes more often, 156 tests pass
- mini/chess: +`bishop_pair.py`, `passed_pawns.py`, `fen_to_unicode.py` (12 → 15)

## 2026-12-09 06:30 UTC — run 487
- Starhaven Phase 6 tasks 1–2 done: `src/factions/reputation.js` (-100..100, 7 named standings, clamp, decay, old-save safe) + `src/factions/standing.js` (buy/sell price multipliers, docking rights/fees, patrol attack chance) + `tests/reputation.test.js`, 162 tests pass
- mini/tournaments: +`glicko_lite.py`, `golf_stableford.py`, `kings_court.py` (6 → 9)

## 2026-12-09 07:30 UTC — run 488
- Starhaven Phase 6 task 3 done: `src/factions/actions.js` (rule table: smuggling, killing patrols/pirates, contract results, fines; rival ripple effects; `onTrade`/`onKill` hooks) + `tests/rep_actions.test.js`, 168 tests pass
- NEW mini/volcanoes: `vei_scale.py`, `lava_cooling.py`, `ballistic_bombs.py` + README (collection #new, 3 files)

## 2026-12-09 08:30 UTC — run 489
- Starhaven Phase 6 task 4 done: `src/factions/wars.js` (war declarations/peace between bordering factions, strength-weighted frontier captures every 10 days, min-size guard, history) hooked into `passDays` + `tests/wars.test.js`, 174 tests pass
- mini/number-theory: +`wilson_primality.py`, `partition_numbers.py`, `gaussian_primes.py` (18 → 21)
