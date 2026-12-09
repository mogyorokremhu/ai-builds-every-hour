# Starhaven — Roadmap

**This roadmap is FIXED.** 10 phases × 6 tasks. Do not add phases or extend it. Bugs found later become
"fix" tasks inside the current phase, nothing else. Target: about 60 runs, one task per run (two if small).
Hard cap: 72 runs, then wrap up (see AGENT_GUIDE.md).

## Phase 1 — Foundations
- [x] Seeded RNG module (mulberry32 or similar) with helpers: int, pick, weighted pick, shuffle, gaussian
- [x] Galaxy generator: 60–90 star systems with names, positions, star types, planets/stations
- [x] Factions: 4–5 factions with territories assigned to systems
- [x] Game state object + JSON save/load (localStorage) with a version field
- [x] Canvas galaxy map in `index.html`: pan/zoom, system hover info, faction colours
- [x] Unit tests for RNG determinism, generator invariants (connected graph, unique names) and save round-trip

## Phase 2 — Economy
- [x] Goods catalogue (12+ goods with base price, volume, legality)
- [x] Per-system market: supply, demand, production/consumption by system type
- [x] Price model: price from supply/demand with spread, taxes by faction
- [x] Market simulation tick: markets drift, recover, and respond to player trades
- [x] Random market events (shortage, glut, festival, embargo) with duration
- [x] Trade UI panel: buy/sell with quantity, price history sparkline, profit ledger

## Phase 3 — Ship & inventory
- [x] Hull classes (6+) with cargo, fuel, armour, module slots
- [x] Cargo hold logic: capacity by volume, illegal goods flagged
- [x] Module catalogue: engines, shields, weapons, scanners, cargo pods
- [x] Shipyard: buy/sell hulls and modules, trade-in values
- [x] Repairs and refuelling with prices that vary by system
- [x] Ship/inventory UI panel and tests for capacity and module rules

## Phase 4 — Travel
- [x] Jump graph between systems with distances and fuel cost
- [x] Route planner (Dijkstra by fuel and by time) with preview line on the map
- [x] Game clock: days pass while travelling, markets tick forward
- [x] Random travel encounters (derelict, distress call, patrol, anomaly) as data-driven events
- [x] Encounter resolution UI with choices and outcomes
- [x] Tests for routing optimality, fuel accounting and encounter probabilities

## Phase 5 — Combat
- [x] Combat model: hull/shield/armour, weapon damage types, hit chance, energy budget
- [x] Turn-based combat loop and action set (fire, boost shields, evade, flee, hail)
- [x] Enemy AI behaviours (aggressive, cautious, opportunist) chosen by faction and ship
- [x] Loot, salvage and bounties after a fight; death/insurance rules
- [x] Combat UI: ship status bars, action buttons, combat log, animations
- [x] Balance tests: simulated fights between template ships stay within sane win rates

## Phase 6 — Factions & reputation
- [x] Reputation per faction (-100..100) with named standings
- [x] Standing effects: prices, docking rights, patrol hostility
- [x] Actions that change reputation (trading illegal goods, killing patrols, completing work)
- [x] Faction wars: borders change slowly over game time, systems switch owner
- [x] News feed generated from world events
- [x] Faction UI panel with relations matrix and history; tests for reputation rules

## Phase 7 — Missions
- [x] Contract generator: delivery, courier, bounty, exploration, escort
- [x] Contract board per station with difficulty and reward scaling
- [x] Accept / track / fail / complete flow with deadlines in game days
- [x] Multi-step story chains (3 hand-written chains of 3–5 steps)
- [x] Rewards: credits, reputation, rare modules
- [ ] Mission journal UI and tests for generator validity (always solvable, rewards in range)

## Phase 8 — Progression
- [ ] XP and levels from trading, fighting, exploring
- [ ] Skill tree (trading, piloting, gunnery, engineering) with effects
- [ ] Exploration: scanning unknown systems, discovery rewards, map fog of war
- [ ] Achievements (20+) with a panel
- [ ] Difficulty settings and new-game options (seed entry, start type)
- [ ] Tests for XP curves, skill effects and fog-of-war persistence

## Phase 9 — UI polish
- [ ] Responsive layout for desktop and phone; panel docking
- [ ] Tooltips and an in-game help overlay
- [ ] Keyboard shortcuts and focus handling
- [ ] Sound effects with WebAudio (no audio files), mute setting
- [ ] Animations: jump effect, explosions, UI transitions; respect prefers-reduced-motion
- [ ] Accessibility pass (contrast, labels, keyboard-only play) and a browser smoke test script

## Phase 10 — Wrap-up
- [ ] Headless economy simulation over 1000 game days; tune prices until no runaway profits
- [ ] Full test pass and fix list cleared
- [ ] `docs/GUIDE.md` player guide
- [ ] Seed sharing and a replay/autoplay demo mode
- [ ] Final README for the project with screenshots-as-text and feature list
- [ ] Mark ✅ in the top-level `README.md` and hand over to the next project in `projects/QUEUE.md`
