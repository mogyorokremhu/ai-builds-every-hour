# Writing an Advent adventure — authoring guide (task 20.2)

This guide walks you from an empty file to a tested, playable adventure. The exact syntax lives in
[FORMAT.md](FORMAT.md) (world files) and [SCRIPTING.md](SCRIPTING.md) (rules); this page is the workflow.

All commands run from `projects/07-text-adventure/`.

## 1. Start from a scaffold
```
python -m advent.scaffold "Moon Hut" --rooms 6 --author you -o worlds/moonhut.adv
python -m advent.lint worlds/moonhut.adv
```
The scaffold is already lint-clean and connected. Every unwritten description is marked `TODO`, so
`grep TODO worlds/moonhut.adv` is your to-do list.

## 2. Write rooms first
Give each room a `name`, a `description` and exits (`exit.north: garden`). Use `description: |` with
indented lines for several paragraphs. Keep the first sentence about what the player *sees*, and mention
every item you want them to notice — the engine never invents scenery.

Useful room flags: `dark: yes` (needs a lit light source, see `light:`/`fuel:` on items) and
`exit.<dir>: room | text` to describe what `look <dir>` shows.

## 3. Add items and people
- `portable: no` for fixtures; `weight:` makes inventory limits matter.
- `aliases:` are the other words players will try (`lamp`, `lantern`, `light`). Run
  `python -m advent.vocab FILE.adv` to see which words your text uses and which nouns have no alias.
- Containers: `container: yes`, `open: no`, `locked: yes`, `key: key_id`; put things inside with
  `location: chest`.
- Doors are items referenced from an exit: `exit.north: garden | door=oak_door`.
- Actors have `greeting:` and `location:`; richer talk goes in dialogue trees.

## 4. Check your work constantly
| Tool | Command | Catches |
|---|---|---|
| Linter | `python -m advent.lint FILE.adv [--strict]` | bad ids, dangling exits, unknown keys, unreachable rooms |
| Map | `python -m advent.mapgen FILE.adv` | exits that don't line up spatially |
| Graph | `python -m advent.dotexport FILE.adv -o map.dot` | big-picture structure (Graphviz) |
| Softlock analyser | `python -m advent.softlock FILE.adv` | items or states that make the game unwinnable |
| Vocabulary | `python -m advent.vocab FILE.adv` | nouns players can't refer to |

Lint after every few edits; fix reachability warnings before they pile up.

## 5. Add rules with the scripting language
Puzzles beyond "key opens door" are rule blocks:
```
on use lever_a:
    if flag power_on:
        say "The lever clunks. Somewhere a gate rises."
        set gate_open = 1
    else:
        say "It is dead and cold."
```
Prefer `on before/instead/after <verb>` to reshape an existing verb. Remember sandbox limits: scripts
cannot loop forever or flood output. Keep state in a few well-named variables and document them at the top.

## 6. Test by playing, recording and fuzzing
```
python -m advent.play worlds/moonhut.adv           # play it
python -m advent.transcript worlds/moonhut.adv -o walk.txt   # record a run
python -m advent.replay worlds/moonhut.adv walk.txt          # re-run it later as a regression test
python -m advent.fuzz worlds/moonhut.adv --runs 50 --turns 200
```
Record one winning walkthrough and replay it whenever you edit; the fuzzer shakes out crashes that
careful play never hits.

## 7. Split big worlds
Use `@include rooms.adv` to spread a world over files (see `worlds/library/` and `worlds/clockwork/`).
Keep one file per theme: rooms, items, actors, rules.

## 8. Ship it
`python -m advent.picker worlds` lists every adventure with its `title`, `author` and `intro`, so fill
those header fields in. Final checklist: no `TODO`, lint clean with `--strict`, softlock report empty,
winning walkthrough replays green.
