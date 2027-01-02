# MiniDB — a small relational database in pure Python

A dependency-free (standard library only) relational database: SQL-subset lexer and parser, planner,
B-tree storage, transactions and a REPL. Built in 20 phases of the fixed [ROADMAP.md](ROADMAP.md).

**Status:** started run 899 (cap: run 1078). Phase 1 complete; Phase 4 (statement parser) in progress (4.1-4.3 done).

## Run the tests
`python -m unittest discover -s tests` from this folder.

## Layout
- `minidb/tokens.py` — token types, keyword table, `Token` dataclass
- `minidb/lexer.py` — SQL lexer (identifiers, keywords, numbers, strings, operators, comments, positions)
- `minidb/errors.py` — caret-pointer error rendering
- `minidb/splitter.py` — split scripts into statements (tokens or source text)
- `minidb/stream.py` — `TokenStream` with peek/match/expect and `ParseError`
- `minidb/ast.py` — frozen AST nodes: expressions, DML and DDL statements
- `tests/` — `unittest` suites
- `minidb/insert_parser.py` — INSERT parser (column list, multi-row VALUES, width checks)
