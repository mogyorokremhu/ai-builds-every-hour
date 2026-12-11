"""Load test: many fake users hammer a bot through the fake gateway.

``run_load(bot, users=..., messages_per_user=..., commands=[...])`` builds a deterministic
(seeded) stream of messages from N synthetic users, feeds it through ``bot.handle_message``
on a virtual clock and returns a ``LoadReport`` with counts, per-command tallies and latency.
"""
from __future__ import annotations

import random
import time
from collections import Counter
from dataclasses import dataclass, field

from .bot import Bot
from .models import Channel, Message, User


@dataclass
class LoadReport:
    """Summary of a load run."""
    users: int
    messages: int = 0
    handled: int = 0          # messages where a command ran successfully
    replies: int = 0          # outgoing messages the bot produced
    per_command: Counter = field(default_factory=Counter)
    per_user: Counter = field(default_factory=Counter)  # replies per user name
    latencies: list[float] = field(default_factory=list)  # seconds per message (wall clock)
    virtual_seconds: float = 0.0

    def percentile(self, p: float) -> float:
        """Latency percentile (0-100) in seconds; 0.0 when nothing was measured."""
        if not self.latencies:
            return 0.0
        data = sorted(self.latencies)
        idx = min(len(data) - 1, max(0, round(p / 100 * (len(data) - 1))))
        return data[idx]

    def summary(self) -> str:
        return (f"{self.users} users, {self.messages} messages -> {self.handled} handled, "
                f"{self.replies} replies, p50={self.percentile(50) * 1000:.2f}ms "
                f"p99={self.percentile(99) * 1000:.2f}ms over {self.virtual_seconds:.1f}s virtual")


def make_users(n: int, first_id: int = 10_000) -> list[User]:
    """Create ``n`` synthetic users named ``user0001`` ..."""
    return [User(first_id + i, f"user{i + 1:04d}") for i in range(n)]


def run_load(bot: Bot, users: int = 100, messages_per_user: int = 10,
             commands: list[str] | None = None, seed: int = 1,
             channels: int = 3, gap: float = 0.05, prefix: str | None = None) -> LoadReport:
    """Drive ``bot`` with a seeded random message stream and report the outcome.

    ``commands`` are full message bodies without prefix (e.g. ``"ping"``); a few plain
    chatter lines are mixed in. ``gap`` is the virtual time between consecutive messages.
    """
    if users < 1 or messages_per_user < 1 or channels < 1:
        raise ValueError("users, messages_per_user and channels must be >= 1")
    commands = commands or ["ping", "help"]
    rng = random.Random(seed)
    if not bot.gateway.connected:
        bot.gateway.connect()
    pool = make_users(users)
    chans = [Channel(500 + i, f"chan{i}", guild_id=1) for i in range(channels)]
    pre = prefix if prefix is not None else bot.prefixes.get(1)
    bodies = [pre + c for c in commands] + ["just chatting", "hello everyone"]
    schedule = [u for u in pool for _ in range(messages_per_user)]
    rng.shuffle(schedule)
    report = LoadReport(users=users)
    next_id = 900_000
    for user in schedule:
        if hasattr(bot.gateway, "clock"):
            bot.gateway.clock += gap
        report.virtual_seconds += gap
        text = rng.choice(bodies)
        next_id += 1
        msg = Message(next_id, user, rng.choice(chans), text,
                      timestamp=getattr(bot.gateway, "clock", 0.0))
        before = len(bot.gateway.sent)
        t0 = time.perf_counter()
        ok = bot.handle_message(msg)
        report.latencies.append(time.perf_counter() - t0)
        report.messages += 1
        made = len(bot.gateway.sent) - before
        report.replies += made
        report.per_user[user.name] += made
        if ok:
            report.handled += 1
            report.per_command[text[len(pre):].split()[0]] += 1
    return report
