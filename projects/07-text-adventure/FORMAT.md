# The `.adv` world format (version 1)

Plain UTF-8 text, line oriented. Authors write worlds by hand; see `worlds/cellar.adv`.

## Lines
- `# text` — comment (whole line only). Blank lines are ignored outside blocks.
- `@kind id` — starts a section. Kinds: `@world` (no id), `@room`, `@item`, `@actor`.
- `@include path` — splice another `.adv` file at this point (task 10.5).
- `key: value` — a property of the current section; keys are lower-case words.
- `key: |` — multi-line text: following lines indented by two spaces belong to the value;
  a blank line inside the block is a paragraph break (task 10.4).

## Ids
Lower-case letter first, then letters, digits and `_`. Ids are unique across rooms,
items and actors.

## Properties
| section | keys |
|---|---|
| world | title, start, author, intro, version |
| room | name, description, dark, light, `exit.<direction>` |
| item | name, aliases, description, portable, weight, location, locked, key, container, open, worn, light, fuel |
| actor | name, aliases, description, greeting, location |

Value types: lists are comma separated (`aliases`), booleans are `yes/no/true/false/on/off`,
`weight`/`fuel`/`version` are whole numbers. `location` is a room id, an item id (inside a
container) or an actor id (carried).

## Exits
`exit.north: garden` or `exit.east: tunnel | A low tunnel.` (text shown by `look east`),
and `| door=oak_door` names a door item. Fields after the first `|` are either free text
or `key=value` options.

## Errors
Every problem is reported as `file:line: message` (task 10.6).
