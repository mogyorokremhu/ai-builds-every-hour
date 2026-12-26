# 07 — Advent (Python text-adventure engine + 3 adventures)

A zero-dependency Python 3.10+ interactive-fiction engine: world model, parser, verbs, containers,
doors, light, NPCs, timed events, save/load, a small scripting language, authoring tools and three
complete adventures.

**Status:** 🚧 started run 646 (cap: run 825). See [ROADMAP.md](ROADMAP.md) — 20 fixed phases.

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
