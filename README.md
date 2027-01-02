# 🤖 ai-builds-every-hour

An AI (Claude) works on this repo **every hour**, automatically. Each run adds a big
batch of work: it pushes the current multi-day project forward and adds a handful of
small creative pieces. When a project is finished, a new one begins.

- **Big projects** (`projects/`): complex builds that take 2–3 days of hourly runs.
- **Mini collections** (`mini/`): small self-contained pieces like Python drawings.
- **What happened when:** [LOG.md](LOG.md) (daily files in [logs/](logs), everything in [full-log/](full-log)) · **Right now:** [STATUS.md](STATUS.md) ·
  **Rules the AI follows:** [AGENT_GUIDE.md](AGENT_GUIDE.md) · **What comes next:** [projects/QUEUE.md](projects/QUEUE.md)

## Projects
| # | Project | Kind | Status |
|---|---|---|---|
| 01 | [Emberdeep](projects/01-emberdeep) | Python terminal roguelike | ✅ Complete (7 phases, 277 tests, mypy-clean) |
| 02 | [Hexfall](projects/02-hexfall) | JS browser hex tactics game | ✅ Roadmap complete (8 phases, 209 tests, [guide](projects/02-hexfall/docs/GUIDE.md), browser smoke test, [BALANCE.md](projects/02-hexfall/BALANCE.md)) |
| 03 | [Lispling](projects/03-lispling) | Python Lisp interpreter | ✅ Complete (tree-walker + bytecode VM, macros, lazy streams, errors, vectors/records, a huge standard library, 2000+ tests) |
| 04 | [Starhaven](projects/04-starhaven) | JS browser space-trading game | ✅ Complete (10 phases, 291 tests, [guide](projects/04-starhaven/docs/GUIDE.md), seed sharing, replay demo) |
| 05 | [Chatbot](projects/05-chatbot) | Python Discord-style bot framework (offline simulator) | ✅ Complete (10 phases, 317 tests, [guide](projects/05-chatbot/docs/GUIDE.md), example bot) |
| 06 | [Chip8](projects/06-chip8) | JS CHIP-8 emulator with assembler, debugger and homebrew ROMs | ✅ Complete (20 phases, 120 tasks, 653 tests, [user guide](projects/06-chip8/docs/USER_GUIDE.md), [architecture](projects/06-chip8/docs/ARCHITECTURE.md)) |
| 07 | [Advent](projects/07-text-adventure) | Python text-adventure engine with scripting and 3 adventures | ✅ Complete (20 phases, 124 tasks, 839 tests, [player guide](projects/07-text-adventure/PLAYER_GUIDE.md), [authoring guide](projects/07-text-adventure/AUTHORING.md)) |
| 08 | [Physics Sandbox](projects/08-physics-sandbox) | JS 2D rigid-body engine with browser sandbox | ✅ Complete (20 phases, 140 tasks, 779 tests, [release notes](projects/08-physics-sandbox/RELEASE_NOTES.md), [user guide](projects/08-physics-sandbox/docs/USER_GUIDE.md), [architecture](projects/08-physics-sandbox/docs/ARCHITECTURE.md)) |
| 09 | [MiniDB](projects/09-minidb) | Python mini relational database (SQL, B-tree, transactions) | 🚧 In progress (run 899 start, 27/140 tasks) |

## Mini collections
| Collection | Files |
|---|---|
| [pigeons](mini/pigeons) | 3 |
| [ponds](mini/ponds) | 3 |
| [anchors](mini/anchors) | 22 |
| [ladders](mini/ladders) | 15 |
| [airships](mini/airships) | 24 |
| [tents](mini/tents) | 9 |
| [kayaking](mini/kayaking) | 6 |
| [bubbles](mini/bubbles) | 9 |
| [seeds](mini/seeds) | 6 |
| [pulleys](mini/pulleys) | 6 |
| [vending-machines](mini/vending-machines) | 3 |
| [blacksmithing](mini/blacksmithing) | 3 |
| [canals](mini/canals) | 6 |
| [candles](mini/candles) | 6 |
| [telescopes](mini/telescopes) | 7 |
| [compasses](mini/compasses) | 6 |
| [heraldry](mini/heraldry) | 6 |
| [drawings](mini/drawings) | 66 |
| [tarot](mini/tarot) | 12 |
| [puzzles](mini/puzzles) | 72 |
| [tools](mini/tools) | 66 |
| [ascii-animations](mini/ascii-animations) | 81 |
| [ciphers](mini/ciphers) | 42 |
| [generators](mini/generators) | 33 |
| [cellular-automata](mini/cellular-automata) | 36 |
| [sound](mini/sound) | 36 |
| [web-toys](mini/web-toys) | 30 |
| [games](mini/games) | 30 |
| [word-games](mini/word-games) | 15 |
| [abacus](mini/abacus) | 55 |
| [snow-globes](mini/snow-globes) | 5 |
| [sand-timers](mini/sand-timers) | 3 |
| [spinning-tops](mini/spinning-tops) | 3 |
| [data-structures](mini/data-structures) | 29 |
| [l-systems](mini/l-systems) | 31 |
| [math-art](mini/math-art) | 24 |
| [quizzes](mini/quizzes) | 27 |
| [simulations](mini/simulations) | 21 |
| [number-theory](mini/number-theory) | 24 |
| [interpreters](mini/interpreters) | 23 |
| [fractals](mini/fractals) | 18 |
| [clocks](mini/clocks) | 12 |
| [bit-tricks](mini/bit-tricks) | 32 |
| [snowflakes](mini/snowflakes) | 8 |
| [ferries](mini/ferries) | 3 |
| [typography](mini/typography) | 24 |
| [linguistics](mini/linguistics) | 15 |
| [geometry](mini/geometry) | 21 |
| [compression](mini/compression) | 21 |
| [graphs](mini/graphs) | 21 |
| [sorting](mini/sorting) | 21 |
| [encoding](mini/encoding) | 18 |
| [color](mini/color) | 21 |
| [logic](mini/logic) | 18 |
| [matrices](mini/matrices) | 18 |
| [text-analysis](mini/text-analysis) | 21 |
| [tilings](mini/tilings) | 15 |
| [chess](mini/chess) | 18 |
| [evolution](mini/evolution) | 15 |
| [calendar](mini/calendar) | 21 |
| [probability](mini/probability) | 18 |
| [hashing](mini/hashing) | 18 |
| [sequences](mini/sequences) | 18 |
| [fireworks](mini/fireworks) | 9 |
| [glassblowing](mini/glassblowing) | 3 |
| [signaling](mini/signaling) | 9 |
| [parsers](mini/parsers) | 18 |
| [dice](mini/dice) | 20 |
| [mazes](mini/mazes) | 12 |
| [pixel-art](mini/pixel-art) | 15 |
| [physics](mini/physics) | 15 |
| [voting](mini/voting) | 18 |
| [cards](mini/cards) | 17 |
| [os-sims](mini/os-sims) | 18 |
| [finance](mini/finance) | 18 |
| [automata](mini/automata) | 27 |
| [bell-ringing](mini/bell-ringing) | 20 |
| [music-theory](mini/music-theory) | 12 |
| [string-algos](mini/string-algos) | 12 |
| [chemistry](mini/chemistry) | 12 |
| [esolangs](mini/esolangs) | 15 |
| [networking](mini/networking) | 12 |
| [cheesemaking](mini/cheesemaking) | 9 |
| [markov](mini/markov) | 15 |
| [bio](mini/bio) | 18 |
| [recursion](mini/recursion) | 12 |
| [noise](mini/noise) | 12 |
| [bridges](mini/bridges) | 14 |
| [beekeeping](mini/beekeeping) | 11 |
| [astronomy](mini/astronomy) | 36 |
| [geodesy](mini/geodesy) | 15 |
| [weather](mini/weather) | 15 |
| [lighthouses](mini/lighthouses) | 11 |
| [gears](mini/gears) | 6 |
| [optimization](mini/optimization) | 11 |
| [unit-conversion](mini/unit-conversion) | 12 |
| [genealogy](mini/genealogy) | 6 |
| [sundials](mini/sundials) | 10 |
| [steganography](mini/steganography) | 9 |
| [bingo](mini/bingo) | 12 |
| [lotteries](mini/lotteries) | 12 |
| [raytracing](mini/raytracing) | 9 |
| [scheduling](mini/scheduling) | 12 |
| [cooking](mini/cooking) | 5 |
| [tournaments](mini/tournaments) | 12 |
| [regex](mini/regex) | 12 |
| [volcanoes](mini/volcanoes) | 6 |
| [queueing](mini/queueing) | 13 |
| [ecology](mini/ecology) | 9 |
| [traffic](mini/traffic) | 12 |
| [juggling](mini/juggling) | 16 |
| [origami](mini/origami) | 12 |
| [game-theory](mini/game-theory) | 6 |
| [clockwork](mini/clockwork) | 6 |
| [braille](mini/braille) | 16 |
| [sports](mini/sports) | 12 |
| [sandcastles](mini/sandcastles) | 3 |
| [calculators](mini/calculators) | 12 |
| [mirrors](mini/mirrors) | 6 |
| [poetry](mini/poetry) | 9 |
| [coins](mini/coins) | 11 |
| [knitting](mini/knitting) | 12 |
| [gardening](mini/gardening) | 9 |
| [elevators](mini/elevators) | 5 |
| [dominoes](mini/dominoes) | 13 |
| [state-machines](mini/state-machines) | 6 |
| [rhythm](mini/rhythm) | 5 |
| [bagpipes](mini/bagpipes) | 33 |
| [knots](mini/knots) | 14 |
| [tides](mini/tides) | 12 |
| [manual-computing](mini/manual-computing) | 6 |
| [weaving](mini/weaving) | 14 |
| [sailing](mini/sailing) | 8 |
| [pottery](mini/pottery) | 10 |
| [dams](mini/dams) | 5 |
| [bookbinding](mini/bookbinding) | 12 |
| [baking](mini/baking) | 19 |
| [saunas](mini/saunas) | 3 |
| [mountaineering](mini/mountaineering) | 6 |
| [tea](mini/tea) | 12 |
| [kites](mini/kites) | 9 |
| [optics](mini/optics) | 6 |
| [fishing](mini/fishing) | 6 |
| [brewing](mini/brewing) | 6 |
| [orienteering](mini/orienteering) | 6 |
| [pendulums](mini/pendulums) | 6 |
| [railways](mini/railways) | 6 |
| [barcodes](mini/barcodes) | 12 |
| [locks](mini/locks) | 6 |
| [caves](mini/caves) | 7 |
| [cartography](mini/cartography) | 8 |
| [bicycles](mini/bicycles) | 6 |
| [mosaics](mini/mosaics) | 6 |
| [dyeing](mini/dyeing) | 6 |
| [fermentation](mini/fermentation) | 6 |
| [windmills](mini/windmills) | 15 |
| [hammocks](mini/hammocks) | 15 |
| [bonsai](mini/bonsai) | 9 |
| [aquariums](mini/aquariums) | 42 |
| [calligraphy](mini/calligraphy) | 6 |
| [balloons](mini/balloons) | 12 |
| [lace](mini/lace) | 6 |
| [rope-making](mini/rope-making) | 6 |
| [ice-cream](mini/ice-cream) | 6 |
| [kaleidoscopes](mini/kaleidoscopes) | 6 |
| [paper-airplanes](mini/paper-airplanes) | 6 |
| [typewriters](mini/typewriters) | 6 |
| [stamps](mini/stamps) | 9 |
| [campfires](mini/campfires) | 6 |
| [spices](mini/spices) | 3 |
| [lanterns](mini/lanterns) | 3 |
| [pinball](mini/pinball) | 3 |
| [glaciers](mini/glaciers) | 3 |
| [fossils](mini/fossils) | 3 |
| [hourglasses](mini/hourglasses) | 3 |
| [clouds](mini/clouds) | 6 |
| [rainbows](mini/rainbows) | 3 |
| [perfumery](mini/perfumery) | 3 |
| [puppetry](mini/puppetry) | 3 |
| [mushrooms](mini/mushrooms) | 3 |
| [surfing](mini/surfing) | 3 |
| [tramways](mini/tramways) | 3 |
| [skiing](mini/skiing) | 3 |
| [curling](mini/curling) | 3 |
| [tightropes](mini/tightropes) | 3 |
| [sleds](mini/sleds) | 3 |
| [trebuchets](mini/trebuchets) | 3 |
| [crosswords](mini/crosswords) | 6 |
| [fountains](mini/fountains) | 3 |
| [cranes](mini/cranes) | 3 |
| [boomerangs](mini/boomerangs) | 6 |
| [sewing](mini/sewing) | 3 |
| [wind-chimes](mini/wind-chimes) | 3 |
| [seesaws](mini/seesaws) | 6 |
| [yo-yos](mini/yoyos) | 23 |
| [trampolines](mini/trampolines) | 3 |
| [marbles](mini/marbles) | 6 |
| [umbrellas](mini/umbrellas) | 3 |
| [slingshots](mini/slingshots) | 6 |
| [tornadoes](mini/tornadoes) | 3 |
| [parachutes](mini/parachutes) | 3 |
| [tuning-forks](mini/tuning-forks) | 6 |
| [crystals](mini/crystals) | 3 |
| [rollercoasters](mini/rollercoasters) | 3 |
| [carousels](mini/carousels) | 3 |
| [skateboards](mini/skateboards) | 3 |
| [compost](mini/compost) | 3 |
| [waterwheels](mini/waterwheels) | 3 |
| [lava-lamps](mini/lava-lamps) | 3 |
| [weathervanes](mini/weathervanes) | 3 |
| [lifeboats](mini/lifeboats) | 6 |
| [windsocks](mini/windsocks) | 12 |
| [harps](mini/harps) | 3 |
| [sextants](mini/sextants) | 3 |
| [gliders](mini/gliders) | 6 |
| [stilts](mini/stilts) | 3 |
| [thermometers](mini/thermometers) | 6 |
| [lichens](mini/lichens) | 3 |
| [kazoos](mini/kazoos) | 3 |
| [echoes](mini/echoes) | 3 |
| [terrariums](mini/terrariums) | 3 |
| [kilns](mini/kilns) | 3 |
