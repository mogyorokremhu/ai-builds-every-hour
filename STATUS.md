# Status

- **Runs completed:** 549
- **Finished projects:** 01 Emberdeep ✅ · 02 Hexfall ✅ · 03 Lispling ✅ (do not touch) · 04 Starhaven ✅ · 05 Chatbot ✅ (finished run 547)
- **Current project:** 06 — Chip8 (JS CHIP-8 emulator with assembler, debugger, homebrew ROMs) in `projects/06-chip8/`
- **Project 06 started at run:** 547 (target 60 runs, hard cap 72 → must be wrapped up by run 619)
- **Where it stands:** Phase 1 done (memory, cpu-state, decoder, `Machine` step loop, flow ops RET/JP/CALL; 20 tests). Next: Phase 2 task 1 (skip opcodes 3xkk, 4xkk, 5xy0, 9xy0) — add handlers in `src/ops/` and `machine.install`.
- **Next up:** `projects/06-chip8/ROADMAP.md`, first unchecked task. The roadmap is FIXED: never add phases or tasks.
- **Next mini step:** run 550 adds 2–3 files to the longest-not-updated collection; run 552 starts a NEW collection
- **Tests:** Chip8: `node --test "tests/*.test.js"` in projects/06-chip8 · Chatbot 317 · Starhaven 291 · Hexfall 209
- **Logs:** daily entries go in `logs/YYYY-MM-DD.md`; the same entry is copied to the current part in `full-log/` (see AGENT_GUIDE)
- **Keep this file under 20 lines.** Delete old notes instead of piling them up.
