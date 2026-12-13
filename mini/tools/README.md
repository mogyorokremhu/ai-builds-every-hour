# 🛠️ Tools

Small, dependency-free command-line utilities. Each runs with `python <file>.py`
(use `--help` or read the docstring for options).

| File | What it does |
|---|---|
| `calc.py` | Safe calculator with a Pratt parser: precedence, `**`, variables, functions, REPL with `ans` |
| `hexdump.py` | Colourful `xxd`-style hexdump with adjustable width and a reverse (`-r`) mode |
| `passphrase.py` | Passphrases/passwords from `secrets` with entropy estimates and a strength checker |
| `tree.py` | Directory tree with human-readable sizes, depth limit and size sorting |
| `wordfreq.py` | Word-frequency bar chart plus text statistics (stopword filtering) |
| `units.py` | Unit converter with dimensional analysis (`km/h`, `kg*m/s^2`, `kWh`) and temperatures |
| `jsonq.py` | JSON pretty-printer/minifier/validator with caret error locations and `users[*].name` path queries |
| `cronx.py` | Explains a cron expression in English and lists its next run times (names, steps, `@daily`, dom/dow OR rule) |
| `difftool.py` | Line diff built on Myers' O(ND) algorithm: coloured unified hunks or side-by-side view, `-w` |
| `csvview.py` | CSV as an aligned box/Markdown table with `--where` filters, numeric-aware `--sort` and `--stats` |
| `bases.py` | Number in every base: hex/octal/grouped binary, base 36, two's complement, Roman numerals, bit ruler |
| `timer.py` | Countdown / stopwatch / pomodoro with big block digits, progress bar and a bell |
| `mdtoc.py` | Table of contents for a Markdown file (GitHub-style anchors), printed or written between `<!-- toc -->` markers |
| `baseconv.py` | Lighter twin of `bases.py`: one number shown in many bases, bytes and Roman numerals (`--from N`) |
| `cronnext.py` | Lighter twin of `cronx.py`: cron expression in English + next runs (`-n`, `--from`) |
| `linediff.py` | Lighter twin of `difftool.py`: Myers diff as a coloured unified diff (`-U`, `--demo`) |
| `cipher.py` | Caesar / ROT13 / Vigenère / Atbash, plus a Caesar cracker ranked by letter frequency and common words |
| `slug.py` | Slug, snake, kebab, camel, Pascal, title and CONSTANT case (accents folded, camelCase split); `--all` |
| `ageof.py` | Calendar difference between dates (years/months/days, weeks, weekday, next anniversary; Feb 29 aware) |
| `wc2.py` | Lines / words / chars / bytes / longest line for files or stdin |
| `roman.py` | Integer ↔ Roman numeral converter (1..3999, round-trip self-tested) |
| `dedupe.py` | Remove repeated lines keeping first occurrences (`-c` counts, `-i` ignore case) |
| `uniqwords.py` | Distinct words from files/stdin in first-seen order (`-s` sort, `-i` ignore case) |
| `epoch.py` | Unix timestamp (s or ms) ↔ ISO date converter, `now` |
| `histo.py` | Text histogram of numbers with adjustable bins (`-b`) |
| `stats.py` | Count, min, quartiles, median, mean and stdev of numbers from a file or stdin |
| `rot.py` | Reverse lines (`-r`), word order (`-w`) or characters (`-c`) of stdin |
| `bar.py` | Bar chart from `label value` lines on stdin |
| `lorem.py` | Seeded lorem-ipsum paragraphs (`-p`, `-s`) |
| `b64.py` | Base64 encode/decode stdin (`-d`, `--url`) |
| `grepc.py` | Count regex matches per file (`-i`) |
| `sortlines.py` | Sort lines: numeric `-n`, reverse `-r`, unique `-u`, by length `-l` |
| `charcount.py` | Character class summary of stdin |
| `primes_cli.py` | Sieve of primes up to N, or `-f N` to factorise |
| `wrap.py` | Word-wrap stdin to `-w` columns, `-j` justifies |
| `colsum.py` | Sum/avg/min/max of column N (`-d` separator) |
| `hexcolor.py` | Hex ↔ RGB ↔ HSL with WCAG contrast ratios |
| `dupes.py` | Find duplicate files by size + SHA-256 |
| `csv2md.py` | CSV to aligned Markdown table (numbers right-aligned) |
| `unitconv.py` | Convert length/mass/volume/temperature units |
| `humansize.py` | Bytes <-> human sizes (KiB/kB) |
| `jsonfmt.py` | Pretty-print / minify / sort JSON |
| `lineno.py` | Number lines, optionally skipping blanks |
| `rle.py` | Run-length encode/decode lines of text (`-d` decodes) |
| `sumlines.py` | Count/sum/avg/min/max of the first number on each line (handles `1,000`) |
| `fizzlist.py` | Generalized FizzBuzz with custom `divisor=Word` rules |
| `pct.py` | Linear-interpolated percentiles (`pct.py 50 90 99`) of numbers from stdin/files |
| `hexsum.py` | CRC32 / Adler-32 / MD5 / SHA-1 / SHA-256 of files or stdin (`-a ALGO`) |
| `num2words.py` | Integers to English words (`1234` → one thousand two hundred thirty-four) |
| `tsv2json.py` | TSV with a header row → JSON array of objects |
| `headtail.py` | First and last N lines with an elision marker (`-n N`) |
| `column.py` | Align whitespace/delimited text into padded columns (`-d`, `-s`, `-r` right-aligns numbers) |
| `bingrep.py` | Find hex byte patterns with `??` wildcards (or text) in binary files, printing offsets |
| `interval.py` | Merge overlapping numeric ranges, or list the gaps between them (`--gaps`) |
| `transpose.py` | Swap rows and columns of delimited text (pads short rows) |
| `center.py` | Center or right-align lines to a width |
| `squeeze.py` | Collapse blank-line runs and repeated spaces |
| `movavg.py` | Moving average over numbers (`-w N`) |
| `nthline.py` | Print every Nth line with optional offset |
| `bracketchk.py` | Find the first unbalanced bracket with line:col |
| `duration.py` | Parse `1h30m`/`2d 4h` to seconds and format seconds back (`-f`) |
| `diffnums.py` | Differences between consecutive numbers on stdin (`-p` for percent change) |
| `pairup.py` | Join two files line by line like `paste`, with `-d` delimiter and padding |
| `revlines.py` | Reverse line order (like tac) or characters per line with `-c` |
| `tally.py` | Count identical lines, most frequent first, `-n` top and `-i` ignore case |
| `foldcols.py` | Lay lines out in N columns, filling down first |

(The three "twins" come from two parallel runs in hour 7 that built the same ideas independently.)

Most tools also accept `--selftest` to run their built-in checks.
