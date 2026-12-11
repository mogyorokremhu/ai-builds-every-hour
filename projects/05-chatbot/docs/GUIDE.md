# Chatbot guide

A Discord-style bot framework that runs entirely offline. Python 3.10+, standard library only.

## Quick start
```python
from chatbot import Bot, FakeGateway, install_builtins

bot = Bot(FakeGateway(), prefix="!")
bot.gateway.connect()
install_builtins(bot)          # !help and !ping
```
Run the full demo (config + SQLite + every plugin + metrics) from this folder:

    python -m examples.example_bot            # scripted transcript + metrics summary
    python -m examples.example_bot --repl     # chat with it interactively
    python -m unittest discover -s tests      # 317+ tests

## Concepts
- **Parsing** (`parser`, `converters`, `usage`): shell-like tokeniser with quotes, escapes and flags;
  typed converters (`to_int`, `to_bool`, `to_user_id`, `to_duration`); generated usage/help text.
- **Events and models** (`models`, `events`, `gateway`, `fake_gateway`, `context`): `User`, `Channel`,
  `Guild`, `Message`, a synchronous `EventBus`, an abstract `Gateway` and a `FakeGateway` that replays
  scripted events and records outgoing messages. `Context` carries reply helpers.
- **Core loop** (`bot`, `prefixes`, `cooldowns`, `groups`, `hooks`): the `Bot` ties gateway, parser and
  registry together. Per-guild prefixes, per-user cooldowns, aliases, subcommand groups, error hooks.
- **Plugins** (`plugins`, `loader`, `reload`, `deps`, `builtin`): a `Plugin` bundles commands and
  listeners; load/unload at runtime, discover from a directory, hot reload, dependency ordering.
- **Permissions** (`permissions`, `checks`, `audit`, `permconfig`): roles, permission nodes, channel
  overrides, check decorators (`has_role`, `is_owner`, `guild_only`) and an audit log.
- **Time** (`clock`, `timers`, `cron`, `reminders`): `VirtualClock` makes every timer deterministic;
  `TimerWheel`, a cron-expression parser and a reminders plugin build on it.
- **Persistence** (`store`, `jsonstore`, `sqlitestore`, `settings`, `migrations`): one key-value
  interface with memory, JSON-file and SQLite backends, per-guild settings and schema migrations.
- **Content plugins** (`dicepolls`, `economy`, `moderation`, `trivia`, `welcome`).
- **Simulator** (`script`, `repl`, `transcript`, `loadtest`, `ratelimit_sim`): scripted conversations
  (`alice: !ping` / `~ pong` expectations), an interactive REPL, golden-file transcripts, load tests
  with many fake users and rate-limit simulations.
- **Operations** (`metrics`, `config`): structured `Logger`, a `Metrics` listener, and `BotConfig`
  loading with precedence defaults < file < `CHATBOT_*` env < explicit overrides.

## Writing a plugin
```python
from chatbot.plugins import Plugin, command

class Hello(Plugin):
    name = "hello"

    @command("hello", description="Greet someone")
    def hello(self, ctx, who: str = "world"):
        return ctx.reply(f"Hello, {who}!")
```
Load it with `bot.plugins.load(Hello())`; unload with `bot.plugins.unload("hello")`. Look at
`chatbot/dicepolls.py` or `chatbot/trivia.py` for complete examples.

## Testing a bot
Write a script file (see `scripts/hello.chat` and `scripts/hello.golden`), run it with
`chatbot.script.run_script`, and compare the rendered transcript with a golden file. Time-dependent
behaviour should use `VirtualClock` so tests never sleep.
