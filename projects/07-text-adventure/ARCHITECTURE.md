# Advent architecture

Advent is a zero-dependency Python 3.10+ interactive-fiction engine. This document explains how a typed
line travels through the code and where each layer lives. Module names refer to `advent/`.

## 1. Data flow at a glance

```
.adv file ──advlexer/advparser/advinclude──▶ World (model, items, actors, world)
                                               │
 typed line ─tokenizer─▶ parser ─▶ Command ─▶ verbs.Registry.dispatch ─▶ handler(ctx, cmd) ─▶ text
                         ▲  ▲                    │ errors first            │
                  synonyms/stopwords/typo      Context (world, player, flags, clock)
                  nounmatch/disambig/pronouns       │
                                                    ▼
                          per-turn hooks: events, daemons, timed, react, light/darkness, scoring
                                                    ▼
                                      Game buffers output ─▶ play / picker / replay front-ends
```

## 2. Layers

### World model (phase 1, 4-7)
- `model.py` — `Direction`, `Exit`, `Room`. `items.py` — `Item`. `world.py` — `World`, the registry of rooms
  and items and where each item lies (room, container, supporter, player, actor).
- `containers.py`, `supporters.py`, `doors.py`, `codelocks.py`, `wearables.py`, `weight.py`, `crafting.py`
  extend items with behaviour; each stores state in plain flags so saving stays simple.
- `actors.py`, `dialogue.py`, `dialogue_trees.py`, `react.py`, `gifts.py`, `combat.py` hold NPC logic.

### Parsing (phase 2, 17)
- `tokenizer.py` splits a line, `stopwords.py` drops filler, `synonyms.py` maps aliases to canonical verbs.
- `parser.py` produces a `Command` (verb, noun phrase, preposition, indirect). Failures raise `ParseError`.
- `nounmatch.py`, `disambig.py`, `pronouns.py`, `typo.py`, `shortcuts.py` resolve nouns, ask "which one?",
  remember "it/them" and forgive typos.

### Verbs and dispatch (phase 3)
- `verbs.py` has `Context` and `Registry`. A handler is `fn(ctx, cmd) -> str`, registered under a
  canonical verb. `Registry.dispatch` runs the error checks (`errors.py`, `allexcept.py`) before the handler.
- Handlers are grouped by theme: `verbs_look`, `verbs_go`, `verbs_take`, `verbs_containers`, `verbs_locks`,
  `verbs_supporters`, `verbs_meta`, `verbs_save`, `verbs_undo`.

### Time and atmosphere (phase 8)
- `clock.py` counts turns; `events.py` (one-shot), `daemons.py` (recurring), `timed.py` and `daynight.py`
  fire text and flag changes each turn. `light.py`, `darkness.py`, `grue.py` handle the dark.

### Persistence (phase 9)
- `savestate.py` serializes only the *dynamic* state (player, item locations, flags, visited rooms) to JSON.
  `savemigrate.py` upgrades older save versions. `transcript.py` and `replay.py` record and replay sessions.

### Format and scripting (phases 10-12)
- `advlexer.py`, `advparser.py`, `advinclude.py`, `advformat.py` read the `.adv` format (see `FORMAT.md`).
- The scripting language (see `SCRIPTING.md`) is split into `scriptlexer`, `scriptexpr`, `scriptstmt`,
  `scriptvm` (Interpreter, VarStore, Limits), `scripthost`, `scripthooks`, `scriptrules`, `scripterrors`.
  Scripts cannot touch Python: they reach the world only through the `Host` interface and run under limits.

### Tooling and polish (phases 13-19)
- Authoring: `lint.py`, `scaffold.py`, `mapgen.py`, `dotexport.py`, `softlock.py`, `fuzz.py`.
- Player aids: `hints.py`, `scoring.py`, `idle.py`, `colour.py`, `textwrap_utils.py`.
- Front-ends: `play.py` (terminal), `picker.py` (menu), `__main__.py` (`python -m advent --text`), `bench.py`.

## 3. Design rules

1. **One-way dependencies.** Model modules never import verbs; verbs never import front-ends.
2. **State is flags.** Anything that must survive a save lives in the world or in flags, never in closures.
3. **Handlers return text.** Only `Game` buffers output, which keeps every feature testable without a terminal.
4. **Errors are data.** Parse and script errors carry line/position info and are rendered by the front-end.
5. **Stdlib only**, so the engine also runs in the browser (Pyodide) with a plain text mode.

## 4. Testing

`python -m unittest discover -s tests` runs one suite per feature module (`test_<module>.py`). New features
add a `world`-building helper in the test rather than loading shared fixtures, so tests stay independent.
