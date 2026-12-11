"""Scripted conversation files: a tiny text format that drives a bot and checks its replies.

Format (one directive per line, ``#`` starts a comment)::

    @user alice 1            declare a user (name, id)
    @channel general 10 5    declare a channel (name, id, optional guild id)
    @wait 30                 virtual seconds to pass before the next message
    alice: !ping             alice says something in the current channel
    alice#general: hi        ... in a named channel
    = Pong!                  expect the next bot reply to equal this text
    ~ pong                   expect the next bot reply to contain this text (case-insensitive)
    ! silent                 expect that the previous message produced no reply
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

from .bot import Bot
from .models import Channel, Message, User


class ScriptError(Exception):
    """Raised for malformed script lines."""

    def __init__(self, line_no: int, message: str) -> None:
        super().__init__(f"line {line_no}: {message}")
        self.line_no = line_no


@dataclass
class Step:
    kind: str            # say | wait | equals | contains | silent
    line_no: int
    user: str = ""
    channel: str = ""
    text: str = ""
    seconds: float = 0.0


@dataclass
class Script:
    users: dict[str, User] = field(default_factory=dict)
    channels: dict[str, Channel] = field(default_factory=dict)
    steps: list[Step] = field(default_factory=list)


@dataclass
class Result:
    """Outcome of running a script."""
    transcript: list[str] = field(default_factory=list)
    failures: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.failures


_SAY = re.compile(r"^(?P<user>[\w-]+)(?:#(?P<chan>[\w-]+))?:\s?(?P<text>.*)$")


def parse_script(source: str) -> Script:
    """Parse script text into a :class:`Script`."""
    script = Script()
    current_channel = ""
    for no, raw in enumerate(source.splitlines(), 1):
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("@"):
            parts = line[1:].split()
            cmd, args = parts[0], parts[1:]
            try:
                if cmd == "user":
                    script.users[args[0]] = User(int(args[1]), args[0])
                elif cmd == "channel":
                    guild = int(args[2]) if len(args) > 2 else None
                    script.channels[args[0]] = Channel(int(args[1]), args[0], guild)
                    current_channel = current_channel or args[0]
                elif cmd == "wait":
                    script.steps.append(Step("wait", no, seconds=float(args[0])))
                else:
                    raise ScriptError(no, f"unknown directive @{cmd}")
            except (IndexError, ValueError):
                raise ScriptError(no, f"bad arguments for @{cmd}") from None
            continue
        if line[0] in "=~!":
            kind = {"=": "equals", "~": "contains", "!": "silent"}[line[0]]
            script.steps.append(Step(kind, no, text=line[1:].strip()))
            continue
        m = _SAY.match(line)
        if not m:
            raise ScriptError(no, f"cannot understand {line!r}")
        user, chan = m["user"], m["chan"] or current_channel
        if user not in script.users:
            raise ScriptError(no, f"undeclared user {user!r}")
        if chan not in script.channels:
            raise ScriptError(no, f"undeclared channel {chan!r}")
        script.steps.append(Step("say", no, user=user, channel=chan, text=m["text"]))
    return script


def run_script(bot: Bot, script: Script) -> Result:
    """Feed the script to a bot (connecting its gateway if needed) and check expectations."""
    if not bot.gateway.connected:
        bot.gateway.connect()
    result = Result()
    pending: list[str] = []
    last_say = 0
    next_id = 50_000
    delay = 0.0
    for step in script.steps:
        if step.kind == "wait":
            delay += step.seconds
        elif step.kind == "say":
            if hasattr(bot.gateway, "clock"):
                bot.gateway.clock += delay
            delay = 0.0
            next_id += 1
            before = len(bot.gateway.sent)
            msg = Message(next_id, script.users[step.user], script.channels[step.channel], step.text)
            bot.handle_message(msg)
            pending = [m.content for m in bot.gateway.sent[before:]]
            last_say = step.line_no
            result.transcript.append(f"{step.user}#{step.channel}: {step.text}")
            result.transcript.extend(f"  bot: {t}" for t in pending)
        elif step.kind == "silent":
            if pending:
                result.failures.append(f"line {step.line_no}: expected no reply to line {last_say}, got {pending[0]!r}")
        else:
            if not pending:
                result.failures.append(f"line {step.line_no}: no reply left to check")
                continue
            got = pending.pop(0)
            if step.kind == "equals" and got != step.text:
                result.failures.append(f"line {step.line_no}: expected {step.text!r}, got {got!r}")
            elif step.kind == "contains" and step.text.lower() not in got.lower():
                result.failures.append(f"line {step.line_no}: {step.text!r} not in {got!r}")
    return result
