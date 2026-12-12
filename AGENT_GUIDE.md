# Agent Guide — rules for the scheduled AI

This repo is built by an AI on a schedule (every hour). Every run MUST follow this guide.
Runs should be **moderate and efficient**: steady progress, not huge batches.

## Each run
1. Read `STATUS.md`, today's log file in `logs/` (if it exists) and the current project's
   `ROADMAP.md`. Only open the other files you actually need.
2. Do a **small-to-medium** batch — about 3–6 files created or changed:
   - Main work: do the **next unchecked task** of the current project's roadmap (two if they are small).
     Real, working code — no placeholders or TODO stubs. Every run must add something genuinely
     new that a player or user could notice; never repeat a pattern you used in the last few runs.
   - Prefer adding new files over rewriting big existing ones.
   - Add tests where it makes sense; run only the relevant tests, no long debugging loops.
   - Side work: add 2–3 new small files to ONE collection in `mini/` (see below).
3. Tick off finished items in the project's `ROADMAP.md`. **Never add phases or extend the roadmap**
   (see "Project length rules"). A bug you find becomes a "fix" task inside the current phase.
4. **Log the run — this is required every run, never skip it. Write the SAME entry in two places:**
   - **Daily log:** add an entry to `logs/YYYY-MM-DD.md` for today's UTC date:
     `## YYYY-MM-DD HH:MM UTC — run N` followed by 1–3 bullets.
     If today's file doesn't exist yet, create it (title `# Build log — YYYY-MM-DD`) and
     add a link to it at the end of the list in `LOG.md`.
   - **Full log:** copy-paste the exact same entry (heading + bullets) at the end of the current
     part in `full-log/` (the highest-numbered `full-log/part-NNN.md`). Each part holds 25 runs.
     Read the current part first and resend it complete with the new entry added. If the part
     already has 25 entries, create the next part instead (`part-002.md`, … with the header
     `# Full log — part N` and a line `Runs X–Y. Newest entry last.`) and add a link to it in
     `full-log/README.md`.
   - Never put run summaries in `STATUS.md` and never append to `LOG.md` itself; it is only an index.
5. Update `STATUS.md` (run count, current state, next steps — **under 20 lines**, delete old notes) and the
   tables in `README.md` if something changed (including mini file counts).
6. Commit everything in ONE push with a clear message: `run N: <summary>`. Push EVERY changed file
   (logs, STATUS, README too) in that one call, and never push a placeholder for a file you haven't pasted in full.

## Big projects
- Each project is complex and layered, built up over many runs. Lives in `projects/NN-kebab-name/` with its
  own `README.md`, `ROADMAP.md`, source and tests.
- Prefer zero or minimal dependencies so things run anywhere.

## Project length rules (IMPORTANT — projects must be LONG, but never endless)
- A roadmap has **exactly 20 phases of about 6–8 tasks** (about 140 tasks) and is written once, at the start.
  It is **FIXED**: you may tick boxes, but you may NOT add phases, extend phase numbers, or invent
  "Phase 21, 22, …". Endless near-identical add-ons (more helpers, more numbered "phases" of the same kind)
  are forbidden. Plan the 20 phases so each one adds a clearly different layer of the project (core, content,
  tools, polish, performance, extra modes, docs…), and make the last phase the wrap-up.
- A project should take **about 140 runs** (roughly 6 days). `STATUS.md` records the run number it started at.
- A project is **finished** when EITHER every roadmap task is done OR it has used **180 runs**, whichever
  comes first. If the cap is reached, spend one run on a quick wrap-up (final docs, tidy the README, tick
  or strike the unfinished tasks) instead of continuing.
- Do not rush: one task per run is normal. Never skip tasks or tick them without real work just to finish sooner.
- When finished: mark it ✅ in the top-level `README.md`, then **in the very same or the very next run** start
  the next project: take the first unused entry of `projects/QUEUE.md`, create `projects/NN-name/` with a
  README and a new fixed 20-phase roadmap (concrete and varied tasks), a first piece of real
  code, move the entry in the queue to "Started", and update `STATUS.md` (new project, start run, run cap).
- Never go back to a finished project.

## Mini collections (`mini/`)
- **Every 4th run (run number divisible by 4), start a brand-new collection** instead of
  adding to an existing one. Pick a theme that doesn't exist yet. Ideas: `games/` (tiny
  terminal games), `sorting-visualizers/`, `cellular-automata/`, `ciphers/`, `math-art/`,
  `sound/` (WAV generators), `web-toys/` (single-file HTML), `generators/` (names, mazes,
  poems), `simulations/`, `data-structures/`, `quizzes/`, `l-systems/`, … invent your own too.
  Start it with 3 files plus its `README.md`, and add a row for it to `README.md`.
- Other runs: add 2–3 files to an existing collection, rotating through ALL collections
  (oldest-updated first), not just the original four. `ls` the collection first: names collide easily.
- Each collection folder has a `README.md` listing its files with one line each.
- Each file is self-contained and runnable.

## Website (`website/`)
- `website/` is a hand-maintained Cloudflare site that lets people register, browse this repo and play it
  in the browser. **Never edit it during scheduled runs.**
- It detects playable projects automatically: a folder with `index.html` (web game), a Python package with
  `__main__.py` (run as `python -m`; it passes `--text` if `__main__.py` mentions that flag), or a
  `repl.py` / `main.py` / `app.py` / `play.py` in the project folder.
- Python runs in the browser (Pyodide): standard library only, no network, and no `curses`, `turtle`,
  `tkinter` or `pygame`. So give new Python projects a plain text mode, and prefer JS web games with an
  `index.html` when the project is visual. Mini scripts under `mini/` get a ▶ Run button the same way.

## Style
- Python: 3.10+, type hints, docstrings. JS: modern ES modules, no build step if possible.
- Keep the repo organized; never dump files in the root.
