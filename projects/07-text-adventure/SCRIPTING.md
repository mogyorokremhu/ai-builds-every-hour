# Advent scripting language — specification (task 11.1)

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
