# 07 — Advent (Python text-adventure engine + 3 adventures)

A zero-dependency Python 3.10+ interactive-fiction engine: world model, parser, verbs, containers,
doors, light, NPCs, timed events, save/load, a small scripting language, authoring tools and three
complete adventures.

**Status:** ✅ complete at run 762 (started run 646; all 20 phases / 124 tasks done, 839 tests passing). See [ROADMAP.md](ROADMAP.md).

## Run
```
python -m advent --text        # from this folder
python -m unittest discover -s tests
```

## Layout
- `advent/model.py` — Direction, Exit, Room (phase 1)
- `advent/items.py` — Item (phase 1)
- `advent/world.py` — World registry of rooms and items (phase 1)
- `advent/tokenizer.py`, `advent/stopwords.py`, `advent/parser.py` — tokenizing and verb-noun parsing (phase 2)
- `RELEASE_NOTES.md` — what v1.0 contains (task 20.5)
- `ARCHITECTURE.md` — layers, data flow, design rules (task 20.1)
- `AUTHORING.md` — step-by-step guide to writing an adventure (task 20.2)
- `PLAYER_GUIDE.md` — how to play: commands, hints, saves (task 20.4)
- `tests/` — unittest suites (stdlib only)
- `advent/transcript.py` — transcript recorder (task 19.1)

## Final audit (task 20.6)
- Roadmap: every task in all 20 phases is ticked; no phases were added.
- Tests: `python -m unittest discover -s tests` -> 839 tests, OK.
- Content: four adventures in `worlds/` (cellar, clockwork, library, lighthouse) plus the multi-file `split` demo.
- Docs: ARCHITECTURE, AUTHORING, SCRIPTING, FORMAT, PLAYER_GUIDE and RELEASE_NOTES are all linked from this README.
- Known limits are listed in RELEASE_NOTES.md.
