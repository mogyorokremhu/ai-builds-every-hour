# Chatbot — a Discord-style bot framework (offline) ✅

A Python bot framework with command parsing, plugins, permissions, a scheduler and persistence, plus a
fake gateway simulator so everything runs and tests without a token or network.

- **Kind:** Python 3.10+, standard library only
- **Tests:** `python -m unittest discover -s tests` from this folder
- **Plan:** [ROADMAP.md](ROADMAP.md) — 10 phases x 6 tasks (fixed). Started at run 511, finished at run 547 (cap was 583).

## Status
✅ Complete: 10 phases, 60 tasks, 317+ tests. Read the [guide](docs/GUIDE.md); run the demo with
`python -m examples.example_bot`.

## Layout
- `chatbot/` — about 50 modules: parser, bot loop, plugins, permissions, timers/cron, stores, simulator, metrics, config
- `examples/example_bot.py` — everything wired together (scripted demo or `--repl`)
- `scripts/` — scripted conversations and golden transcripts
- `tests/` — unittest suites
- `docs/GUIDE.md` — concepts, plugin how-to, testing
