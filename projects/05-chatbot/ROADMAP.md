# Roadmap (FIXED: 10 phases x 6 tasks)

## Phase 1 — Parsing
- [x] Tokeniser with quotes, escapes and flags
- [x] Command registry and decorator
- [x] Typed argument converters (int, user mention, duration)
- [x] Usage strings and help text generation
- [x] Error types for bad input
- [x] Tests for the parser and registry

## Phase 2 — Events and models
- [x] Message, User, Channel, Guild dataclasses
- [x] Event bus with async-free dispatch
- [x] Gateway interface (abstract)
- [x] Fake gateway that replays scripted events
- [x] Context object with reply helpers
- [x] Tests for dispatch order

## Phase 3 — Core bot loop
- [x] Bot class wiring gateway, parser and registry
- [x] Prefix configuration per guild
- [x] Cooldowns per command and user
- [x] Aliases and subcommand groups
- [x] Error handler hooks
- [x] Tests for a full message round trip

## Phase 4 — Plugins
- [x] Plugin base class with lifecycle hooks
- [x] Loader from a directory
- [x] Hot reload
- [x] Dependency declarations between plugins
- [x] Built-in help and ping plugins
- [x] Tests for load/unload

## Phase 5 — Permissions
- [x] Role and permission model
- [x] Command checks (has_role, is_owner)
- [x] Per-channel overrides
- [x] Permission config file
- [ ] Audit trail of denied commands
- [ ] Tests for permission resolution

## Phase 6 — Scheduler
- [ ] Virtual clock
- [ ] One-shot timers
- [ ] Cron-like recurring jobs
- [ ] Reminder command plugin
- [ ] Persistence of pending jobs
- [ ] Tests with a fake clock

## Phase 7 — Persistence
- [ ] Key-value store interface
- [ ] JSON file backend
- [ ] SQLite backend
- [ ] Per-guild settings
- [ ] Migrations
- [ ] Tests for both backends

## Phase 8 — Content plugins
- [ ] Dice and polls plugin
- [ ] Economy/points plugin
- [ ] Moderation plugin (warn, mute)
- [ ] Trivia plugin
- [ ] Welcome messages
- [ ] Tests for each plugin

## Phase 9 — Simulator
- [ ] Scripted conversation files
- [ ] Interactive REPL simulator
- [ ] Transcript recorder and golden-file tests
- [ ] Load test with many fake users
- [ ] Rate-limit simulation
- [ ] Tests for the simulator

## Phase 10 — Wrap-up
- [ ] Logging and metrics
- [ ] Configuration loading
- [ ] Full test pass
- [ ] Example bot
- [ ] Docs
- [ ] Final README
