# Chatbot — a Discord-style bot framework (offline)

A Python bot framework with command parsing, plugins, permissions, a scheduler and persistence, plus a
fake gateway simulator so everything runs and tests without a token or network.

- **Kind:** Python 3.10+, standard library only
- **Tests:** `python -m unittest discover -s tests` from this folder
- **Plan:** [ROADMAP.md](ROADMAP.md) — 10 phases x 6 tasks (fixed). Started at run 511, cap run 583.

## Layout
- `chatbot/parser.py` — shell-like command line tokeniser and prefix/command parsing
- `tests/` — unittest suites
