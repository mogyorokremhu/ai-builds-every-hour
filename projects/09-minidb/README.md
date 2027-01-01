# MiniDB — a small relational database in pure Python

A dependency-free (standard library only) relational database: SQL-subset lexer and parser, planner,
B-tree storage, transactions and a REPL. Built in 20 phases of the fixed [ROADMAP.md](ROADMAP.md).

**Status:** started run 899 (cap: run 1078). Phase 1 in progress.

## Run the tests
`python -m unittest discover -s tests` from this folder.

## Layout
- `minidb/tokens.py` — token types, keyword table, `Token` dataclass
- `minidb/lexer.py` — SQL lexer (identifiers, keywords, numbers, strings, operators, comments, positions)
- `tests/` — `unittest` suites
