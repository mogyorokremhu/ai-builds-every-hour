# Starhaven

A browser space-trading and exploration game: fly between procedurally generated star systems, trade goods
in a living economy, upgrade your ship, fight pirates, build reputation with factions and take on contracts.

- **Kind:** JavaScript browser game (ES modules, Canvas, no build step, no dependencies)
- **Run it:** open `index.html` (the website's Play button does this for you)
- **Tests:** `node --test tests/*.test.js` from this folder
- **Plan:** see [ROADMAP.md](ROADMAP.md) — 10 phases, 60 tasks, built over roughly 60 hourly runs

## Layout
- `index.html`, `style.css` — the page
- `src/core/` — seeded RNG, game state, save/load, event bus
- `src/world/` — galaxy generation, systems, factions
- `src/economy/` — goods, markets, price model, events
- `src/ship/` — hulls, modules, cargo, shipyard
- `src/travel/` — routing, fuel, encounters
- `src/combat/` — turn-based ship combat and AI
- `src/missions/` — contract generation and tracking
- `src/ui/` — canvas map, panels, sound
- `tests/` — `node --test` unit tests
- `docs/GUIDE.md` — player guide
- `scripts/` — economy audit and headless browser smoke test

## Status: ✅ complete (10 phases, 291 tests)

## Features
- **Galaxy:** seeded procedural generation of star systems, lanes, factions and territory; fog of war and scanning
- **Economy:** 20+ goods, per-system supply/demand with a price model, random market events, a 1000-day runaway-profit audit
- **Ships:** several hulls, modules, cargo hold limits, shipyard upgrades, fuel and repairs
- **Travel:** routing, fuel costs, jump encounters
- **Combat:** turn-based ship combat with enemy AI and aftermath (loot, damage, reputation)
- **Factions:** reputation, standing tiers, wars, news feed, faction actions
- **Contracts:** mission board, tracked journal, story chains, rewards
- **Progression:** XP curve, skill tree, 20+ achievements, difficulty and start-type options
- **UI:** canvas map, panels, tooltips, help overlay, keyboard shortcuts, WebAudio sound, motion effects (honours reduced-motion), accessibility pass
- **Sharing:** `SH1-…` seed codes and `?share=` links, plus a replayable autoplay demo

## Screenshot-as-text
```
 ┌ Starhaven ─────────────── 🔊 ✨ 🔗 ▶ ┐
 │  ·   ★ Vega        ·      ◆ Kepler      │
 │      │\          ╱                      │
 │  ◉ You ── ★ Altair ── ★ Ross           │
 │  Credits 1,240   Fuel 12/20   Hold 8/30 │
 │  [Market] [Ship] [Contracts] [Factions] │
 └────────────────────────────────────────┘
```
Open `index.html`, or read [docs/GUIDE.md](docs/GUIDE.md) for the full controls.
