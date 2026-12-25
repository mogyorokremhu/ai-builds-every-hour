# Roadmap — Advent (FIXED: 20 phases, never add phases)

## Phase 1 — World model
- [x] 1.1 Direction enum with short names, opposites and parsing
- [x] 1.2 Exit and Room dataclasses, `connect()`, room description rendering
- [x] 1.3 Item dataclass (name, aliases, description, portable, weight)
- [x] 1.4 World container: rooms/items registries, lookups by id
- [x] 1.5 `World.validate()` — dangling exits, duplicate ids, unreachable rooms
- [x] 1.6 Player state: location, inventory list, score, moves
- [x] 1.7 Pretty text wrapping for room/item output

## Phase 2 — Tokenizer and basic parser
- [x] 2.1 Tokenizer (lowercase, punctuation, quoted strings)
- [x] 2.2 Stop-word / article stripping
- [x] 2.3 Verb–noun parse into a Command object
- [x] 2.4 Verb synonym table (take/get/grab…)
- [x] 2.5 Direction shortcuts ("n", "go north")
- [x] 2.6 Error messages for unknown verbs and nouns
- [x] 2.7 Parser tests with a table of phrases

## Phase 3 — Verb system and core commands
- [x] 3.1 Verb handler registry and dispatch
- [x] 3.2 look / examine
- [x] 3.3 take / drop
- [x] 3.4 inventory
- [x] 3.5 go / movement with blocked-exit messages
- [x] 3.6 wait / again / quit / help
- [x] 3.7 Game loop class with output buffering

## Phase 4 — Containers, inventory and weight
- [x] 4.1 Container items (open/closed, capacity)
- [x] 4.2 put X in Y / take X from Y
- [x] 4.3 Supporters (put X on Y)
- [x] 4.4 Weight limit and "too heavy" rules
- [x] 4.5 Nested containment descriptions
- [x] 4.6 Worn items (wear/remove)

## Phase 5 — Doors, locks and keys
- [x] 5.1 Door items attached to exits
- [x] 5.2 open / close
- [x] 5.3 lock / unlock with keys
- [x] 5.4 Auto-open on movement option
- [x] 5.5 Hidden and one-way exits
- [x] 5.6 Door/lock tests

## Phase 6 — Light, darkness and senses
- [x] 6.1 Light sources (lamp, torch with fuel)
- [x] 6.2 Dark rooms hide descriptions
- [x] 6.3 listen / smell / touch verbs
- [x] 6.4 Room sound and smell properties
- [x] 6.5 Grue-style darkness danger rule
- [x] 6.6 Fuel burn-down events

## Phase 7 — NPCs and dialogue
- [x] 7.1 Actor model and placement
- [x] 7.2 talk to / ask about
- [x] 7.3 Topic-based dialogue trees
- [x] 7.4 Give / show items to NPCs
- [x] 7.5 NPC idle movement along routes
- [x] 7.6 NPC reactions to player actions
- [x] 7.7 Dialogue tests

## Phase 8 — Time, turns and events
- [x] 8.1 Turn counter and clock
- [x] 8.2 Scheduled events (fire at turn N)
- [x] 8.3 Recurring daemons
- [x] 8.4 Day/night cycle text
- [x] 8.5 Event queue ordering rules
- [x] 8.6 Timed-puzzle helper

## Phase 9 — Save and load
- [x] 9.1 Serialize world state to JSON
- [x] 9.2 save / restore commands
- [x] 9.3 Multiple save slots
- [x] 9.4 Version stamp and migration check
- [x] 9.5 undo (one-step snapshot)
- [x] 9.6 Round-trip tests

## Phase 10 — World file format
- [x] 10.1 Design the `.adv` text format
- [x] 10.2 Section lexer (rooms, items, actors)
- [x] 10.3 Parser into model objects
- [x] 10.4 Property blocks and multi-line descriptions
- [x] 10.5 Include files
- [x] 10.6 Loader error messages with line numbers
- [x] 10.7 Format tests

## Phase 11 — Scripting language: front end
- [x] 11.1 Language spec (conditions, actions, variables)
- [x] 11.2 Lexer
- [x] 11.3 Expression parser
- [x] 11.4 Statement parser (if/else, set, say)
- [x] 11.5 Rule blocks (`on take lamp: …`)
- [x] 11.6 Syntax error reporting

## Phase 12 — Scripting language: runtime
- [x] 12.1 Interpreter core and variable store
- [x] 12.2 Built-ins (move, give, say, score)
- [x] 12.3 Hook triggers into verbs
- [x] 12.4 Before/after/instead rules
- [x] 12.5 Sandboxing and step limits
- [x] 12.6 Script tests

## Phase 13 — Advanced parser
- [x] 13.1 Multi-word noun matching with adjectives
- [x] 13.2 Disambiguation questions
- [x] 13.3 Pronouns (it, them)
- [x] 13.4 "take all" / "drop all except"
- [x] 13.5 Command chaining ("take lamp then go north")
- [x] 13.6 Typo suggestions ("did you mean…")

## Phase 14 — Puzzles and game systems
- [ ] 14.1 Scoring and ranks
- [ ] 14.2 Combination locks and codes
- [ ] 14.3 Levers and switch networks
- [ ] 14.4 Mixing/crafting recipes
- [ ] 14.5 Simple combat/hazard model
- [ ] 14.6 Hint system (progressive hints)

## Phase 15 — Adventure 1: The Lighthouse Keeper
- [ ] 15.1 Design doc and map
- [ ] 15.2 Rooms and items file
- [ ] 15.3 Puzzles and scripts
- [ ] 15.4 NPC dialogue
- [ ] 15.5 Endings
- [ ] 15.6 Walkthrough test

## Phase 16 — Adventure 2: Clockwork Manor
- [ ] 16.1 Design doc and map
- [ ] 16.2 Rooms and items file
- [ ] 16.3 Gear/lever puzzle chain
- [ ] 16.4 Timed event sequence
- [ ] 16.5 Endings
- [ ] 16.6 Walkthrough test

## Phase 17 — Adventure 3: The Sunken Library
- [ ] 17.1 Design doc and map
- [ ] 17.2 Rooms and items file
- [ ] 17.3 Light and darkness puzzles
- [ ] 17.4 Ghost NPC dialogue
- [ ] 17.5 Endings
- [ ] 17.6 Walkthrough test

## Phase 18 — Authoring tools
- [ ] 18.1 World linter CLI
- [ ] 18.2 ASCII map generator
- [ ] 18.3 Reachability / softlock analyser
- [ ] 18.4 Graphviz export
- [ ] 18.5 Vocabulary report
- [ ] 18.6 Scaffold generator for new adventures

## Phase 19 — Testing and polish
- [ ] 19.1 Transcript recorder
- [ ] 19.2 Transcript replay tests
- [ ] 19.3 Random-command fuzzer
- [ ] 19.4 Performance check on big worlds
- [ ] 19.5 Output formatting and colour option
- [ ] 19.6 Adventure picker menu

## Phase 20 — Docs and wrap-up
- [ ] 20.1 Architecture doc
- [ ] 20.2 Authoring guide
- [ ] 20.3 Scripting reference
- [ ] 20.4 Player guide
- [ ] 20.5 Release notes
- [ ] 20.6 Final README and roadmap audit
