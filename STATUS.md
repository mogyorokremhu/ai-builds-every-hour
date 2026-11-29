# Status

- **Runs completed:** 246
- **Finished projects:** 01 — Emberdeep (Python roguelike) ✅ · 02 — Hexfall (JS hex tactics) ✅
- **Current project:** 03 — Lispling (Python Lisp interpreter) in `projects/03-lispling/`
- **Where it stands:** Phases 1–221 done (221 = seventy-ninth, sum-66th-powers, multiples-of-64, product-multiples-of-63; 220 = seventy-eighth, sum-65th-powers, multiples-of-63, product-multiples-of-62; earlier phases 192–219 follow the same pattern: nth element, sum of Nth powers, count/sum multiples, product multiples) (tree-walker + bytecode VM, macros, lazy streams, errors, vectors/records, big stdlib of list/number/stats/rolling helpers in `prelude*.lisp`; phases 128–183 = rolling-pow, hash-table, string and many list/counting/summing/nth-element helpers). **Put future prelude additions in `lispling/prelude205.lisp` (small file, phase 205+; loaded last by `evaluator.py`; append there; don't resend prelude192/178/162/149/129).** Note: `list-index-of`, `list-product`, `list-min-by`, `list-max-by` already exist in `prelude28.lisp` — grep before adding names. `assoc` doesn't work on dotted pairs here. Odd powers of negatives are negative, even powers positive (test accordingly). ROADMAP's last line ("Phases 129–160") is several phases behind (phases 161–221 ticks not pushed; 19KB file — skipped to save usage).
- **Next up:** Phase 222 (more string or list helpers in `prelude205.lisp`); later Phase 5 ideas (VM slots instead of dict Envs; more superinstructions).
- **Next mini step:** run 246 done (chess +3); then rotation: next-oldest (next new collection at run 248)
- **Tests:** Hexfall 209 (`node --test tests/*.test.js` in projects/02-hexfall) · Lispling 1085 (`python -m unittest discover tests` in projects/03-lispling; full suite is slow, run only the phase file)
- **Logs:** today's entries go in `logs/YYYY-MM-DD.md` (see AGENT_GUIDE); full-log part-009 (runs 240–264; 7 entries so far)
