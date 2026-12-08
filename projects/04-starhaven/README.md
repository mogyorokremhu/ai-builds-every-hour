# Starhaven

A browser space-trading and exploration game: fly between procedurally generated star systems, trade goods
in a living economy, upgrade your ship, fight pirates, build reputation with factions and take on contracts.

- **Kind:** JavaScript browser game (ES modules, Canvas, no build step, no dependencies)
- **Run it:** open `index.html` (the website's Play button does this for you)
- **Tests:** `node --test tests/*.test.js` from this folder
- **Plan:** see [ROADMAP.md](ROADMAP.md) — 10 phases, 60 tasks, built over roughly 60 hourly runs

## Layout (grows as phases land)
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
- `docs/GUIDE.md` — player guide (written in Phase 10)
