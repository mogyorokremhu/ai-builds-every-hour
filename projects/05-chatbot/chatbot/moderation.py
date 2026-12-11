"""Moderation plugin: ``!warn``, ``!warnings``, ``!clearwarns``, ``!mute``, ``!unmute``, ``!mutes``.

Warnings and mutes live in a KeyValueStore. Mutes expire by an injectable clock; reaching
``AUTOMUTE_AT`` warnings mutes a member automatically. A muted member's chat messages are
counted (``muted_attempts``) so a gateway layer could delete them. All mod commands need KICK_MEMBERS.
"""
from typing import Callable

from .checks import guild_only, has_permission
from .converters import CONVERTERS, to_duration, to_user_id
from .permissions import Permission
from .plugins import Plugin, command, listener
from .store import KeyValueStore, MemoryStore

CONVERTERS.setdefault(to_user_id, to_user_id)
CONVERTERS.setdefault(to_duration, to_duration)

AUTOMUTE_AT = 3
AUTOMUTE_SECONDS = 600
MAX_MUTE = 28 * 24 * 3600


class ModerationError(ValueError):
    """Raised for invalid moderation actions."""


def fmt_secs(s: float) -> str:
    s = int(s)
    d, s = divmod(s, 86400)
    h, s = divmod(s, 3600)
    m, s = divmod(s, 60)
    parts = [f"{v}{u}" for v, u in ((d, "d"), (h, "h"), (m, "m"), (s, "s")) if v]
    return "".join(parts) or "0s"


class ModStore:
    """Warning and mute bookkeeping."""

    def __init__(self, store: KeyValueStore) -> None:
        self.store = store

    def warnings(self, guild: int, user: int) -> list[dict]:
        return list(self.store.get(f"mod:{guild}:{user}:warns", []))

    def warn(self, guild: int, user: int, by: int, reason: str, when: float) -> int:
        ws = self.warnings(guild, user)
        ws.append({"by": by, "reason": reason, "at": when})
        self.store.set(f"mod:{guild}:{user}:warns", ws)
        return len(ws)

    def clear_warnings(self, guild: int, user: int) -> int:
        n = len(self.warnings(guild, user))
        self.store.delete(f"mod:{guild}:{user}:warns")
        return n

    def mute(self, guild: int, user: int, until: float) -> None:
        self.store.set(f"mod:{guild}:{user}:mute", until)

    def unmute(self, guild: int, user: int) -> bool:
        return self.store.delete(f"mod:{guild}:{user}:mute")

    def mute_until(self, guild: int, user: int) -> float | None:
        return self.store.get(f"mod:{guild}:{user}:mute")

    def active_mutes(self, guild: int, now: float) -> list[tuple[int, float]]:
        out = []
        for k in self.store.keys(f"mod:{guild}:"):
            if k.endswith(":mute"):
                until = self.store.get(k)
                if until is not None and until > now:
                    out.append((int(k.split(":")[2]), until))
        return sorted(out, key=lambda r: (r[1], r[0]))


class ModerationPlugin(Plugin):
    """Warn and mute members; three warnings trigger an automatic mute."""

    name = "moderation"
    description = "Warnings and timed mutes."

    def __init__(self, store: KeyValueStore | None = None,
                 clock: Callable[[], float] | None = None) -> None:
        super().__init__()
        self.mods = ModStore(store if store is not None else MemoryStore())
        self.clock = clock or (lambda: 0.0)
        self.muted_attempts: dict[int, int] = {}

    @staticmethod
    def _guild(ctx) -> int:
        return ctx.channel.guild_id or 0

    def is_muted(self, guild: int, user: int) -> bool:
        until = self.mods.mute_until(guild, user)
        if until is None:
            return False
        if until <= self.clock():
            self.mods.unmute(guild, user)  # lazily expire
            return False
        return True

    @listener("message")
    def _watch(self, message) -> None:
        g = message.channel.guild_id or 0
        if not message.author.bot and self.is_muted(g, message.author.id):
            self.muted_attempts[message.author.id] = self.muted_attempts.get(message.author.id, 0) + 1

    @command("warn", description="Warn a member: !warn <@user> [reason].")
    @guild_only()
    @has_permission(Permission.KICK_MEMBERS)
    def warn(self, ctx, target: to_user_id, *reason: str) -> str:
        g, now = self._guild(ctx), self.clock()
        if target == ctx.author.id:
            return "❌ You can't warn yourself."
        text = " ".join(reason) or "no reason given"
        n = self.mods.warn(g, target, ctx.author.id, text, now)
        msg = f"⚠️ <@{target}> warned ({n}/{AUTOMUTE_AT}): {text}"
        if n >= AUTOMUTE_AT:
            self.mods.mute(g, target, now + AUTOMUTE_SECONDS)
            msg += f"\n🔇 Auto-muted for {fmt_secs(AUTOMUTE_SECONDS)}."
        return msg

    @command("warnings", description="List a member's warnings.")
    def warnings(self, ctx, target: to_user_id = 0) -> str:
        uid = target or ctx.author.id
        ws = self.mods.warnings(self._guild(ctx), uid)
        if not ws:
            return f"✅ <@{uid}> has no warnings."
        lines = [f"{i}. {w['reason']} (by <@{w['by']}>)" for i, w in enumerate(ws, 1)]
        return f"📋 Warnings for <@{uid}>:\n" + "\n".join(lines)

    @command("clearwarns", description="Remove all warnings of a member.")
    @guild_only()
    @has_permission(Permission.KICK_MEMBERS)
    def clearwarns(self, ctx, target: to_user_id) -> str:
        n = self.mods.clear_warnings(self._guild(ctx), target)
        return f"🧹 Cleared {n} warning(s) for <@{target}>."

    @command("mute", description="Mute a member: !mute <@user> <duration, e.g. 10m>.")
    @guild_only()
    @has_permission(Permission.KICK_MEMBERS)
    def mute(self, ctx, target: to_user_id, duration: to_duration) -> str:
        if not 0 < duration <= MAX_MUTE:
            return f"❌ Duration must be between 1s and {fmt_secs(MAX_MUTE)}."
        if target == ctx.author.id:
            return "❌ You can't mute yourself."
        self.mods.mute(self._guild(ctx), target, self.clock() + duration)
        return f"🔇 <@{target}> muted for {fmt_secs(duration)}."

    @command("unmute", description="Lift a mute.")
    @guild_only()
    @has_permission(Permission.KICK_MEMBERS)
    def unmute(self, ctx, target: to_user_id) -> str:
        if self.mods.unmute(self._guild(ctx), target):
            return f"🔊 <@{target}> unmuted."
        return f"ℹ️ <@{target}> wasn't muted."

    @command("mutes", description="Show active mutes.")
    def mutes(self, ctx) -> str:
        now = self.clock()
        rows = self.mods.active_mutes(self._guild(ctx), now)
        if not rows:
            return "Nobody is muted."
        return "🔇 Active mutes:\n" + "\n".join(
            f"<@{u}> — {fmt_secs(until - now)} left" for u, until in rows)
