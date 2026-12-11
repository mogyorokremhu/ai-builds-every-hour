"""Interactive REPL simulator: type as a fake user and see what the bot answers.

Meta commands start with ``/``: ``/as NAME`` switch speaker, ``/in CHANNEL`` switch channel,
``/who`` list users, ``/quit`` leave. Everything else is sent as a message.
"""
from __future__ import annotations

import sys
from typing import Callable, TextIO

from .bot import Bot
from .fake_gateway import FakeGateway
from .models import Channel, Message, User


class Repl:
    """Drives a bot from lines of text; testable because input/output are injectable."""

    def __init__(self, bot: Bot | None = None, user: str = "you", channel: str = "general") -> None:
        self.bot = bot or Bot(FakeGateway())
        if not self.bot.gateway.connected:
            self.bot.gateway.connect()
        self.users: dict[str, User] = {}
        self.channels: dict[str, Channel] = {}
        self.user = self._user(user)
        self.channel = self._channel(channel)
        self._next_id = 80_000
        self.running = True

    def _user(self, name: str) -> User:
        if name not in self.users:
            self.users[name] = User(len(self.users) + 1, name)
        return self.users[name]

    def _channel(self, name: str) -> Channel:
        if name not in self.channels:
            self.channels[name] = Channel(100 + len(self.channels), name, guild_id=1)
        return self.channels[name]

    def feed(self, line: str) -> list[str]:
        """Process one input line and return the lines to display."""
        line = line.strip()
        if not line:
            return []
        if line.startswith("/"):
            return self._meta(line[1:].split())
        self._next_id += 1
        before = len(self.bot.gateway.sent)
        self.bot.handle_message(Message(self._next_id, self.user, self.channel, line))
        return [f"bot> {m.content}" for m in self.bot.gateway.sent[before:]]

    def _meta(self, parts: list[str]) -> list[str]:
        cmd, args = (parts[0] if parts else ""), parts[1:]
        if cmd == "as" and args:
            self.user = self._user(args[0])
            return [f"* now speaking as {args[0]}"]
        if cmd == "in" and args:
            self.channel = self._channel(args[0].lstrip("#"))
            return [f"* now in #{self.channel.name}"]
        if cmd == "who":
            return ["* " + ", ".join(self.users)]
        if cmd in ("quit", "exit"):
            self.running = False
            return ["* bye"]
        return ["* unknown meta command (try /as, /in, /who, /quit)"]

    def prompt(self) -> str:
        return f"{self.user.name}#{self.channel.name}> "

    def loop(self, read: Callable[[str], str] = input, out: TextIO = sys.stdout) -> None:
        while self.running:
            try:
                line = read(self.prompt())
            except EOFError:
                break
            for text in self.feed(line):
                print(text, file=out)
