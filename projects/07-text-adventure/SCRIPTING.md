# Advent scripting language — specification and reference (tasks 11.1, 20.3)

Rules in `.adv` worlds (and `.advs` script files) are written in a tiny line-oriented language.

## Rule blocks
```
on take lamp:
    if flag cellar_open and not has lamp:
        say "You lift the lamp."
        set lamp_taken = 1
    else:
        say "Nothing happens."
```
A block header is `on <event> [<noun>]:`; the body is indented by 4 spaces.
Events: `take`, `drop`, `enter`, `exit`, `use`, `look`, `tick`, `say`.
Verb rules: `on before <verb> [item]:` runs first, `on instead <verb> [item]:` replaces the verb (it never runs),
`on after <verb> [item]:` appends text once the verb finished. Item-specific rules also fire alongside verb-wide ones.

## Values and variables
- Types: integer (`42`), string (`"text"`), boolean (`true`/`false`).
- Variables are global, named `[a-z_][a-z0-9_]*`, default 0. `set x = expr`, `inc x`, `dec x`.

## Expressions (low to high precedence)
`or` < `and` < `not` < comparison (`== != < <= > >=`) < `+ -` < `* / %`.
Builtins: `has <item>`, `at <room>`, `flag <name>`, `random <n>`.

## Statements
`say <expr>`, `set`, `inc`, `dec`, `if/else`, `move <item> to <room>`, `end win|lose`.

## Comments
`#` to end of line outside strings.

## Sandbox limits

Every `Interpreter.run` is bounded by a `Limits` object (defaults: 10,000 steps, 200 output lines,
2,000-character strings, 32 nested blocks, 500 variables). Exceeding one raises `ScriptLimitError`
(a `ScriptRuntimeError`), so a broken script can never hang or flood the game.

## Reference (task 20.3)

### Statement summary
| Statement | Form | Effect |
|---|---|---|
| `say` | `say <expr>` | append text (any value is converted to text) to the reply |
| `set` | `set x = <expr>` | assign a global variable |
| `inc` / `dec` | `inc x` | add / subtract 1 |
| `if` / `else` | `if <expr>:` + indented body, optional `else:` | branch; any non-zero / non-empty value is true |
| `move` | `move <item> to <room>` | put an item in a room (also removes it from the player) |
| `give` | `give <item>` | put an item in the player's inventory (no-op if already carried) |
| `score` | `score <expr>` | add points to the player's score (negative allowed) |
| `end` | `end win` / `end lose` | stop the game; prints the win/lose banner |

### Builtins
| Builtin | Meaning |
|---|---|
| `has <item>` | true if the player carries the item |
| `at <room>` | true if the player is in the room |
| `flag <name>` | true if a world flag or dialogue flag with that name is set |
| `random <n>` | integer in `0..n-1` (always 0 when `n <= 1`) |

### Events and when they fire
- `take <item>` / `drop <item>`: after the verb moved the item in or out of the inventory.
- `exit <room>` then `enter <room>`: after a successful move; `look`: when the player looked at the room.
- `tick`: once per turn. `say`: when a script/dialogue emits text.
- `before` / `instead` / `after` + `<verb> [item]`: wrap any verb; `instead` suppresses the verb.
- Output from every matching rule is appended to the verb's reply, in file order.

### Errors
Parse problems raise `ScriptSyntaxError` with a line and column. Runtime problems (type mismatch, unknown item
or room, division by zero) raise `ScriptRuntimeError`; exceeding a sandbox limit raises `ScriptLimitError`.
`python -m advent.lint FILE.adv` reports syntax errors before you play.

### Worked example
```
on enter vault:
    if not flag vault_seen:
        say "Gold glitters everywhere."
        score 10
    inc visits
    if visits >= 3 and random 2 == 0:
        say "The walls seem to breathe."

on instead take idol:
    if has torch:
        give idol
        say "You lift the idol; the floor trembles."
        end win
    else:
        say "It is too dark to see what you are grabbing."
```
