"""Example bot: config + SQLite store + every content plugin + metrics, driven offline.

Run from the project folder::

    python -m examples.example_bot            # scripted demo, prints transcript + metrics
    python -m examples.example_bot --repl     # chat with it interactively
"""
from __future__ import annotations

import sys
from typing import Mapping

from chatbot import Bot, DicePollPlugin, FakeGateway, ModerationPlugin, TriviaPlugin, WelcomePlugin
from chatbot import install_builtins
from chatbot.config import BotConfig, load
from chatbot.economy import EconomyPlugin
from chatbot.metrics import Metrics
from chatbot.repl import Repl
from chatbot.script import parse_script, run_script
from chatbot.sqlitestore import SqliteStore
from chatbot.store import NamespacedStore
from chatbot.transcript import render

DEMO = """\
@user alice 1
@user bob 2
@channel general 10 5

alice: !ping
~ pong
alice: !balance
~ points
bob: !roll 2d6
~ rolled
alice: !poll Pizza? | yes | no
~ Pizza?
bob: !vote 1 1
alice: !nonsense
! no reply
"""


def build_bot(config: BotConfig | None = None, env: Mapping[str, str] | None = None
              ) -> tuple[Bot, Metrics, SqliteStore]:
    """Assemble the bot. ``config.store_path`` empty means an in-memory SQLite database."""
    config = config or load(env=env or {})
    bot = Bot(FakeGateway(), prefix=config.prefix, reply_to_errors=config.reply_to_errors,
              reply_unknown=config.reply_unknown)
    bot.gateway.connect()
    bot.owner_ids = set(config.owner_ids)
    install_builtins(bot)
    store = SqliteStore(config.store_path or ":memory:")
    metrics = Metrics().attach(bot)
    for plugin in (DicePollPlugin(), EconomyPlugin(NamespacedStore(store, "eco:")),
                   ModerationPlugin(NamespacedStore(store, "mod:")), TriviaPlugin(),
                   WelcomePlugin(NamespacedStore(store, "welcome:"))):
        bot.plugins.load(plugin)
    return bot, metrics, store


def run_demo() -> str:
    """Run the scripted demo and return transcript plus metrics summary."""
    bot, metrics, store = build_bot()
    result = run_script(bot, parse_script(DEMO))
    return render(result) + "\n" + metrics.render() + "\n"


def main(argv: list[str]) -> int:
    if "--repl" in argv:
        bot, _, _ = build_bot()
        Repl(bot).loop()
        return 0
    print(run_demo(), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
