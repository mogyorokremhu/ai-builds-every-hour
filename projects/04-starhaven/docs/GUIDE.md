# Starhaven — Player Guide

Starhaven is a space-trading game: buy low, sell high, stay alive, and grow from a battered Skiff into a
fleet-class hauler or warship. Open `index.html` to play. Progress is saved automatically in your browser.

## Starting a game
Use URL parameters to choose your start:

- `?seed=anything` — the galaxy is generated from the seed, so the same seed gives the same map.
- `?difficulty=easy|normal|hard|ironman` — Easy starts with 1500 credits and gentler pirates; Ironman starts
  with 500, harsher prices and **permadeath**.
- `?start=trader|explorer|fugitive` — Merchant (+25% credits), Explorer (bigger fuel tanks, +1 skill point),
  Fugitive (poor, wanted by the law, +2 skill points).

## The basics
1. **Pick a destination** on the galaxy map. The Route panel previews fuel, travel days and encounter risk.
2. **Jump.** Time passes in game days; markets, wars and news keep moving while you travel.
3. **Trade** in the Trade panel. Each station sells and buys 15 goods at prices that react to supply, demand,
   events and your reputation.
4. **Refuel and repair** at stations (Engineering skills make repairs cheaper).

## Trading tips
- Cheap staples (Foodstuffs, Ice & Water, Raw Ore) are low-risk; Relics, Luxury Goods and Electronics pay best.
- Goods that need more room (Machinery, Alloys) fill the hold quickly, so compare profit per cargo unit.
- **Restricted** goods (Small Arms, Stimulants) are banned by some factions; **contraband** (Indentured Crew,
  Rogue Nanites) is illegal almost everywhere. Smuggling is lucrative and gets you fined or attacked if caught.
- Prices swing after events (famines, strikes, wars). The News ticker tells you where.
- A long-run audit of the market model shows steady trading earns modest profit — there is no infinite money loop.

## Ships
| Hull | Cargo | Fuel | Armour | Slots | Price | Role |
|---|---|---|---|---|---|---|
| Skiff | 20 | 30 | 20 | 1 | 6,000 | starter |
| Courier | 35 | 60 | 30 | 2 | 18,000 | fast hauler |
| Freighter | 120 | 50 | 60 | 3 | 52,000 | bulk hauler |
| Corvette | 40 | 55 | 90 | 4 | 70,000 | light warship |
| Explorer | 50 | 140 | 50 | 4 | 85,000 | long range |
| Frigate | 70 | 70 | 160 | 5 | 190,000 | warship |
| Leviathan Hauler | 400 | 90 | 140 | 6 | 420,000 | capital hauler |

Fill module slots with weapons, shields and cargo/fuel upgrades at a shipyard. Trade-in value of your old
ship is credited when you buy a new hull.

## Factions
Five powers share the galaxy: **Terran Concord** (diplomatic), **Kharn Dominion** (militaristic),
**Free Traders Guild** (mercantile), **Sylvari Collective** (scientific) and **Void Syndicate** (criminal).
Your standing with each affects prices, access to contracts and whether patrols leave you alone. Helping one
faction can anger its enemies, and factions go to war with each other — watch the Factions panel.

## Combat
Meeting pirates or hostile patrols starts a turn-based fight. Choose to fire, evade or flee. Weapons have
cooldowns, shields recharge, and armour damage is repaired at a station. Losing a fight costs cargo and credits;
on Ironman it ends the run.

## Contracts and stories
Each station has a contract board: delivery, courier, bounty, exploration and escort jobs scaled by difficulty.
Contracts have deadlines in game days. Three multi-step story chains reward credits, reputation and rare
modules. Track everything in the Journal.

## Progression
You earn XP from trading, fighting and exploring. Each level grants a skill point for four branches:
- **Trading** — Haggler, Bulk Buyer, Cargo Tetris
- **Piloting** — Fuel Sipper, Evasive Manoeuvres, Slipstream
- **Gunnery** — Marksman, Quick Loader, Critical Eye
- **Engineering** — Tinkerer, Reinforced Hull, Overclock

Skills go up to rank 5; some require another skill first. Scanning unknown systems lifts the map's fog of war and
pays discovery rewards. Over 20 achievements are tracked in their own panel.

## Controls
| Key | Action |
|---|---|
| 1–6 | Route, Trade, Ship, Factions, Journal, Achievements panels |
| M | Focus the galaxy map (arrow keys move between systems, Enter selects) |
| U | Toggle sound |
| R | Reset panel layout |
| Alt+. / Alt+, | Focus next / previous panel |

Shortcuts are ignored while you type in a text field. The help overlay lists them in game. The game respects
`prefers-reduced-motion`, and has an animation toggle (✨) and a sound toggle (🔊) in the header.

## Running the tests
```
cd projects/04-starhaven
node --test tests/*.test.js
node scripts/economy-audit.mjs
```
