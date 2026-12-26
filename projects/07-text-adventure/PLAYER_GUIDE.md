# Advent — Player guide

How to play any Advent adventure. Start one with:

```
python -m advent.play worlds/cellar.adv --colour auto --width 80
```

(`--colour auto|always|never`, `--width 0` turns wrapping off.) The multi-file worlds
(`lighthouse`, `library`, `clockwork`, `split`) are started from their `main.adv`.

## Typing commands
Write short sentences: `take lamp`, `put key in box`, `give coin to guard`, `unlock door with key`.
Articles (`the`, `a`) are ignored. Words can be abbreviated to their usual aliases (`x` = examine,
`i` = inventory, `l` = look, `z` = wait, `g` = again, `q` = quit).

Directions: `north south east west up down` and the usual one-letter forms; `go` is optional.

## Core verbs
| Verb | Aliases | What it does |
|---|---|---|
| look | l | Describe the room again |
| examine | x, inspect, read | Look closely at something |
| take / drop | get, grab / discard | Pick up or put down items |
| inventory | i | List what you carry |
| open / close | shut | Doors and containers |
| lock / unlock | bolt / unbolt | Needs the right key (or a code: `dial`) |
| put | place, insert | Into a container or onto a supporter |
| wear / remove | don / doff | Clothing and gear |
| give, show | offer, hand | To a character |
| talk, ask, choose | speak, say | Conversation; pick numbered replies with `choose` |
| listen, smell, touch | hear, sniff, feel | Other senses |
| search | | Look inside or under things |
| light / extinguish | douse, snuff | Lamps and candles; many rooms are dark |
| wait | z, rest | Let time pass (timed events keep running) |

## Information commands
`score`, `turns`, `time`, `people` (who you have met), `recipes` (known crafting combinations),
`health`, `sky`, `levers` — only the ones that exist in the current world respond meaningfully.

## Hints
`hint` lists topics you can get help with; `hint lamp` (or its number) reveals the next step, one
at a time, from nudge to full answer. `hints off` disables the system.

## Saving and undoing
- `save` / `restore` — write and load a saved game; `saves` lists them.
- `undo` takes back your last turn. Meta commands (`save`, `help`, `quit`, `again`) are not undoable.
- `again` repeats your last command.

## Tips
1. Examine everything twice — descriptions change after events.
2. Dark rooms: carry a light source before going down stairs.
3. If a word isn't understood, try a synonym; typos are corrected when the guess is unambiguous.
4. When two items match, the game asks which; answer with one more word (`brass`).
5. Stuck? Use `hint`, then check the world's `DESIGN.md` only as a last resort — it contains spoilers.

## Where the endings are
Lighthouse has 3 endings, max 100 points; the other worlds track their own scores. `score` anytime.
