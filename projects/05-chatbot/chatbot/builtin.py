"""Built-in plugins: ``help`` (index, per-command pages, search) and ``ping`` (latency/uptime)."""
from __future__ import annotations

from .plugins import Plugin, command
from .usage import command_help, help_index, suggest


class HelpPlugin(Plugin):
    """``!help``, ``!help <command>`` and ``!help search <word>``."""

    name = "help"
    description = "Lists commands and shows usage for each."

    @command("help", aliases=("?", "commands"), description="Show commands or help for one command.")
    def help(self, ctx, *topic: str) -> str:
        reg = self.bot.registry
        if not topic:
            return help_index(reg, ctx.prefix)
        if topic[0] == "search" and len(topic) > 1:
            return self._search(ctx, " ".join(topic[1:]).lower())
        cmd = reg.get(topic[0].lstrip(ctx.prefix).lower())
        if cmd is None:
            close = suggest(reg, topic[0])
            tip = f" Did you mean: {', '.join(ctx.prefix + c for c in close)}?" if close else ""
            return f"❌ No command named `{topic[0]}`.{tip}"
        return command_help(cmd, ctx.prefix)

    def _search(self, ctx, word: str) -> str:
        hits = [c for c in self.bot.registry.commands()
                if word in c.name.lower() or word in c.description.lower()
                or any(word in a.lower() for a in c.aliases)]
        if not hits:
            return f"No commands match `{word}`."
        return "Matches:\n" + "\n".join(f"{ctx.prefix}{c.name} — {c.description}".rstrip(" —") for c in hits)


class PingPlugin(Plugin):
    """``!ping`` replies with the message-to-handler latency; ``!uptime`` how long the bot ran."""

    name = "ping"
    description = "Liveness checks."

    def __init__(self) -> None:
        super().__init__()
        self.started_at: float | None = None

    def on_ready(self, bot) -> None:
        self.started_at = self._now(bot)

    @staticmethod
    def _now(bot) -> float:
        return float(getattr(bot.gateway, "clock", 0.0))

    @command("ping", description="Check that the bot is alive and show latency.")
    def ping(self, ctx) -> str:
        ms = max(0.0, (self._now(self.bot) - ctx.message.timestamp) * 1000)
        return f"🏓 Pong! {ms:.0f} ms"

    @command("uptime", description="Show how long the bot has been ready.")
    def uptime(self, ctx) -> str:
        if self.started_at is None:
            return "Not ready yet."
        secs = int(max(0.0, self._now(self.bot) - self.started_at))
        h, rem = divmod(secs, 3600)
        m, s = divmod(rem, 60)
        return f"Up for {h}h {m}m {s}s"


def install_builtins(bot) -> list[Plugin]:
    """Load help and ping on ``bot`` (skipping any already loaded)."""
    out = []
    for cls in (HelpPlugin, PingPlugin):
        if cls.name not in bot.plugins:
            out.append(bot.plugins.load(cls))
    return out
