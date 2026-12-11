"""Economy/points plugin: ``!balance``, ``!daily``, ``!give``, ``!gamble``, ``!leaderboard``.

Balances live in any KeyValueStore under ``economy:<guild>:<user>`` so they survive restarts
when a JSON/SQLite backend is used. Time comes from an injectable clock for deterministic tests.
"""

import random
from typing import Callable

from .converters import CONVERTERS, to_user_id
from .plugins import Plugin, command
from .store import KeyValueStore, MemoryStore

CONVERTERS.setdefault(to_user_id, to_user_id)  # lets commands annotate a parameter as `to_user_id`

DAILY_AMOUNT = 100
DAILY_COOLDOWN = 24 * 3600
STARTING_BALANCE = 50
MAX_GAMBLE = 1000


class EconomyError(ValueError):
    """Raised for invalid transfers (negative amounts, insufficient funds)."""


class Ledger:
    """Balance bookkeeping on top of a key-value store."""

    def __init__(self, store: KeyValueStore) -> None:
        self.store = store

    @staticmethod
    def _key(guild: int, user: int, field: str = "bal") -> str:
        return f"economy:{guild}:{user}:{field}"

    def balance(self, guild: int, user: int) -> int:
        return self.store.get(self._key(guild, user), STARTING_BALANCE)

    def _set(self, guild: int, user: int, amount: int) -> None:
        self.store.set(self._key(guild, user), amount)

    def add(self, guild: int, user: int, amount: int) -> int:
        new = self.balance(guild, user) + amount
        if new < 0:
            raise EconomyError("insufficient funds")
        self._set(guild, user, new)
        return new

    def transfer(self, guild: int, src: int, dst: int, amount: int) -> None:
        if amount <= 0:
            raise EconomyError("amount must be positive")
        if src == dst:
            raise EconomyError("you can't pay yourself")
        if self.balance(guild, src) < amount:
            raise EconomyError("insufficient funds")
        self.add(guild, src, -amount)
        self.add(guild, dst, amount)

    def last_daily(self, guild: int, user: int) -> float | None:
        return self.store.get(self._key(guild, user, "daily"))

    def set_daily(self, guild: int, user: int, when: float) -> None:
        self.store.set(self._key(guild, user, "daily"), when)

    def top(self, guild: int, n: int = 5) -> list[tuple[int, int]]:
        prefix = f"economy:{guild}:"
        rows = [(int(k.split(":")[2]), self.store.get(k))
                for k in self.store.keys(prefix) if k.endswith(":bal")]
        rows.sort(key=lambda r: (-r[1], r[0]))
        return rows[:n]


def _fmt_wait(seconds: float) -> str:
    h, rem = divmod(int(seconds), 3600)
    return f"{h}h {rem // 60}m"


class EconomyPlugin(Plugin):
    """Points: daily bonus, payments, coin-flip gambling and a leaderboard."""

    name = "economy"
    description = "Earn, give and gamble points."

    def __init__(self, store: KeyValueStore | None = None, clock: Callable[[], float] | None = None,
                 seed: int | None = None) -> None:
        super().__init__()
        self.ledger = Ledger(store if store is not None else MemoryStore())
        self.clock = clock or (lambda: 0.0)
        self.rng = random.Random(seed)

    @staticmethod
    def _guild(ctx) -> int:
        return ctx.channel.guild_id or 0

    @command("balance", aliases=("bal",), description="Show your points.")
    def balance(self, ctx) -> str:
        return f"💰 {ctx.author.mention} has **{self.ledger.balance(self._guild(ctx), ctx.author.id)}** points."

    @command("daily", description="Claim your daily bonus.")
    def daily(self, ctx) -> str:
        g, u, now = self._guild(ctx), ctx.author.id, self.clock()
        last = self.ledger.last_daily(g, u)
        if last is not None and now - last < DAILY_COOLDOWN:
            return f"⏳ Come back in {_fmt_wait(DAILY_COOLDOWN - (now - last))}."
        self.ledger.set_daily(g, u, now)
        return f"🎁 +{DAILY_AMOUNT} points! Balance: {self.ledger.add(g, u, DAILY_AMOUNT)}"

    @command("give", aliases=("pay",), description="Give points: !give <@user> <amount>.")
    def give(self, ctx, target: to_user_id, amount: int) -> str:
        try:
            self.ledger.transfer(self._guild(ctx), ctx.author.id, target, amount)
        except EconomyError as e:
            return f"❌ {e}"
        return f"✅ Sent {amount} points to <@{target}>."

    @command("gamble", description="Coin flip: double or lose your stake.")
    def gamble(self, ctx, amount: int) -> str:
        g, u = self._guild(ctx), ctx.author.id
        if not 1 <= amount <= MAX_GAMBLE:
            return f"❌ Stake between 1 and {MAX_GAMBLE}."
        if self.ledger.balance(g, u) < amount:
            return "❌ insufficient funds"
        win = self.rng.random() < 0.5
        new = self.ledger.add(g, u, amount if win else -amount)
        return f"{'🎉 Won' if win else '💸 Lost'} {amount}! Balance: {new}"

    @command("leaderboard", aliases=("top",), description="Richest members.")
    def leaderboard(self, ctx) -> str:
        rows = self.ledger.top(self._guild(ctx))
        if not rows:
            return "Nobody has points yet."
        return "🏆 Leaderboard\n" + "\n".join(
            f"{i}. <@{uid}> — {bal}" for i, (uid, bal) in enumerate(rows, 1))
