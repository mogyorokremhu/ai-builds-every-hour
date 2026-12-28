# parsers

Small hand-written parsers, each with a built-in self-check.

- `shunting_yard.py` — infix to RPN with precedence/associativity, then evaluation.
- `json_parser.py` — recursive-descent JSON parser verified against `json.loads`.
- `csv_parser.py` — CSV state machine with quotes and embedded newlines.
- `ini_parser.py` — INI sections/keys/comments with bool, int and float coercion.
- `arg_parser.py` — getopt-style parser for `--long`, `--k=v`, `-abc`, `-o value` and `--`.
- `s_expr_parser.py` — s-expression tokenizer/reader to nested lists, plus a printer.
- `url_parser.py` — regex-free URL splitter (scheme, userinfo, host, port, path, query, fragment) checked against urllib.
- `toml_lite_parser.py` — TOML subset (tables, nested tables, scalars, arrays) checked against tomllib.
- `markdown_inline.py` — recursive Markdown inline parser (bold, italic, code, links) to escaped HTML.
- `pratt_parser.py` — Pratt precedence-climbing parser (unary minus, right-assoc `^`, function calls) to AST and value.
- `duration_parser.py` — '1h30m', '2 days', '1:02:03' and ISO `PT1H5M` durations to seconds and back.
- `cron_parser.py` — 5-field cron parser (ranges, steps, names) with next-run computation.
- `semver_parser.py` — semver 2.0.0 parse, precedence ordering, bumping and ^ ~ range matching.
- `ebnf_checker.py` — tiny EBNF-style grammar interpreter that recognises strings by backtracking.
- `indent_tree_parser.py` — indentation outline to nested tree, dump and leaf paths.
- `roman_parser.py` — strict Roman numeral parse/format (1..3999) with canonical-form validation.
- `query_string_parser.py` — URL query strings with percent-decoding, repeated keys and a[b][c] / a[] nesting.
- `bencode_parser.py` — BitTorrent bencode encoder/decoder for ints, strings, lists and dicts.
