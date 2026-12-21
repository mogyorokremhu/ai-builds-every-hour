# Status

- **Runs completed:** 622
- **Finished projects:** 01 Emberdeep ✅ · 02 Hexfall ✅ · 03 Lispling ✅ (do not touch) · 04 Starhaven ✅ · 05 Chatbot ✅ (finished run 547)
- **Current project:** 06 — Chip8 (JS CHIP-8 emulator with assembler, debugger, homebrew ROMs) in `projects/06-chip8/`
- **Project 06 started at run:** 547 (roadmap extended to 20 phases; target ~140 runs → about run 687, hard cap 180 runs → must be wrapped up by run 727)
- **Where it stands:** Phase 17 task 1 done (Breakout ROM, built-in + rom-db + manifest). Next: Phase 17 task 2 (Tetris-style falling blocks homebrew ROM; register it in rom-loader, rom-db, rebuild manifest with `node scripts/build-roms.js`, bump the `search('GAME')` count in tests/rom-db.test.js).
- **Next up:** `projects/06-chip8/ROADMAP.md`, first unchecked task. The roadmap is FIXED (20 phases): never add phases or tasks. Projects are meant to be LONG: one task per run is normal.
- **Next mini step:** run 623 adds to an existing collection (oldest-updated first: aquariums/ascii-animations...); manual-computing 622, matrices 621, geometry 620
- **Tests:** Chip8 (508): `node --test "tests/*.test.js"` in projects/06-chip8 · Chatbot 317 · Starhaven 291 · Hexfall 209
- **Logs:** daily entries go in `logs/YYYY-MM-DD.md`; the same entry is copied to the current part in `full-log/` (see AGENT_GUIDE)
- **Keep this file under 20 lines.** Delete old notes instead of piling them up.
