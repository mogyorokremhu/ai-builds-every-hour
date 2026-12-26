# Advent — Release notes (v1.0)

Advent is a zero-dependency Python 3.10+ interactive-fiction engine with a world-file format,
a small scripting language, authoring tools and three complete adventures.
839 unit tests pass (`python -m unittest discover -s tests`).

## Engine
- **World model (phase 1):** directions, exits, rooms, items, a validated `World` registry, player state, text wrapping.
- **Parser (2, 13):** tokenizer, article stripping, verb synonyms, direction shortcuts, adjectives in nouns,
  disambiguation questions, pronouns (`it`, `them`), `take all` / `drop all except`, command chaining
  (`take lamp then go north`), and "did you mean…" typo suggestions.
- **Verbs and objects (3-6):** look/examine, take/drop, containers and supporters, weight limits, worn items,
  doors, locks and keys, hidden and one-way exits, light sources with fuel, darkness, senses.
- **People and time (7-8):** actors, topic-based dialogue, give/show, idle routes, reactions, turn clock,
  scheduled events, daemons, day/night text, timed-puzzle helper.
- **Save and load (9):** JSON snapshots, multiple slots, version stamp and migration check, one-step undo.

## Content pipeline
- **`.adv` format (10):** sections for rooms, items and actors, property blocks, includes, loader errors with line numbers.
- **Scripting (11-12):** lexer, expression and statement parsers, `on ...:` rule blocks, before/after/instead rules,
  built-ins such as `move`, `give`, `say`, `score`, step limits for sandboxing.
- **Game systems (14):** scoring and ranks, combination locks, lever networks, crafting recipes,
  hazards, progressive hints.

## Adventures
1. **The Lighthouse Keeper** (`worlds/lighthouse`)
2. **Clockwork Manor** (`worlds/clockwork`): gear and lever chain, timed event sequence.
3. **The Sunken Library** (`worlds/library`): light and darkness puzzles, a ghost to talk to.

Each has a design doc, several endings and a walkthrough test.

## Tools
- World linter, ASCII map generator, reachability / softlock analyser, Graphviz export, vocabulary report, scaffold generator.
- Transcript recorder and replay tests, random-command fuzzer, performance check, colour option, adventure picker menu.

## Docs
`ARCHITECTURE.md`, `AUTHORING.md`, `SCRIPTING.md`, `FORMAT.md`, `PLAYER_GUIDE.md`.

## Known limits
- Undo is one step deep.
- Scripts are sandboxed with a step limit, so very long loops are cut off by design.
- Text mode only; the colour option needs an ANSI terminal.
