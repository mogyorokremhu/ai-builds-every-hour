"""Welcome plugin: greet members who join (and say goodbye to those who leave).

Reacts to the gateway events ``member_join`` and ``member_leave`` (payload: ``guild_id``,
``user``, optional ``member_count``). Per-guild config lives in a KeyValueStore. Templates
may use ``{user}`` (name), ``{mention}``, ``{server}`` and ``{count}``. Admin command:
``!welcome show|channel <id>|message <text>|goodbye <text>|on|off|test|reset`` (MANAGE_GUILD).
"""
from __future__ import annotations

from typing import Any

from .checks import guild_only, has_permission
from .gateway import OutgoingMessage
from .models import User
from .permissions import Permission
from .plugins import Plugin, command, listener
from .store import KeyValueStore, MemoryStore

DEFAULT_WELCOME = "👋 Welcome to {server}, {mention}! You are member #{count}."
DEFAULT_GOODBYE = "😢 {user} has left {server}."
MAX_TEMPLATE = 300


class WelcomeError(ValueError):
    """Raised for an invalid template or config value."""


class _Safe(dict):
    def __missing__(self, key: str) -> str:  # unknown placeholders stay visible
        return "{" + key + "}"


def render(template: str, user: User, server: str, count: int) -> str:
    """Fill a template; unknown ``{names}`` are left as written."""
    try:
        return template.format_map(_Safe(user=user.name, mention=user.mention,
                                         server=server, count=count))
    except (ValueError, IndexError, AttributeError) as exc:
        raise WelcomeError(f"bad template: {exc}") from None


def validate_template(text: str) -> str:
    text = text.strip()
    if not text:
        raise WelcomeError("template can't be empty")
    if len(text) > MAX_TEMPLATE:
        raise WelcomeError(f"template too long (max {MAX_TEMPLATE} characters)")
    render(text, User(0, "x"), "x", 0)  # syntax check
    return text


class WelcomeConfig:
    """Typed per-guild welcome settings on top of a store."""

    FIELDS = {"channel": None, "welcome": DEFAULT_WELCOME, "goodbye": None, "enabled": True}

    def __init__(self, store: KeyValueStore) -> None:
        self.store = store

    def _key(self, guild: int, name: str) -> str:
        return f"welcome:{guild}:{name}"

    def get(self, guild: int, name: str) -> Any:
        return self.store.get(self._key(guild, name), self.FIELDS[name])

    def set(self, guild: int, name: str, value: Any) -> None:
        if name not in self.FIELDS:
            raise WelcomeError(f"unknown field {name!r}")
        self.store.set(self._key(guild, name), value)

    def reset(self, guild: int) -> int:
        return self.store.clear(f"welcome:{guild}:")


class WelcomePlugin(Plugin):
    """Greets joiners in a configured channel; optional goodbye message."""

    name = "welcome"
    description = "Welcome and goodbye messages."

    def __init__(self, store: KeyValueStore | None = None,
                 server_names: dict[int, str] | None = None) -> None:
        super().__init__()
        self.config = WelcomeConfig(store if store is not None else MemoryStore())
        self.server_names = server_names or {}
        self.greeted: list[int] = []

    def _server(self, guild: int) -> str:
        g = self.bot.guilds.get(guild) if self.bot else None
        return getattr(g, "name", None) or self.server_names.get(guild, f"server {guild}")

    def _post(self, guild: int, template: str, user: User, count: int) -> bool:
        channel = self.config.get(guild, "channel")
        if channel is None or not self.config.get(guild, "enabled") or self.bot is None:
            return False
        text = render(template, user, self._server(guild), count)
        self.bot.gateway.send(OutgoingMessage(channel, text))
        return True

    @listener("member_join")
    def _joined(self, guild_id: int, user: User, member_count: int = 0) -> None:
        if user.bot:
            return
        if self._post(guild_id, self.config.get(guild_id, "welcome"), user, member_count):
            self.greeted.append(user.id)

    @listener("member_leave")
    def _left(self, guild_id: int, user: User, member_count: int = 0) -> None:
        bye = self.config.get(guild_id, "goodbye")
        if bye and not user.bot:
            self._post(guild_id, bye, user, member_count)

    @command("welcome", description="Configure welcome messages: !welcome show|channel|message|goodbye|on|off|test|reset.")
    @guild_only()
    @has_permission(Permission.MANAGE_GUILD)
    def welcome(self, ctx, action: str = "show", *rest: str) -> str:
        g = ctx.channel.guild_id or 0
        text = " ".join(rest)
        action = action.lower()
        try:
            if action == "show":
                ch = self.config.get(g, "channel")
                bye = self.config.get(g, "goodbye")
                return ("👋 Welcome settings\n"
                        f"enabled: {self.config.get(g, 'enabled')}\n"
                        f"channel: {ch if ch is not None else 'not set'}\n"
                        f"welcome: {self.config.get(g, 'welcome')}\n"
                        f"goodbye: {bye or 'off'}")
            if action == "channel":
                cid = int(text.strip("<#>"))
                self.config.set(g, "channel", cid)
                return f"✅ Welcome channel set to {cid}."
            if action == "message":
                self.config.set(g, "welcome", validate_template(text))
                return "✅ Welcome message updated."
            if action == "goodbye":
                if text.lower() in ("off", "none"):
                    self.config.set(g, "goodbye", None)
                    return "✅ Goodbye message disabled."
                self.config.set(g, "goodbye", validate_template(text))
                return "✅ Goodbye message updated."
            if action in ("on", "off"):
                self.config.set(g, "enabled", action == "on")
                return f"✅ Welcome messages {'enabled' if action == 'on' else 'disabled'}."
            if action == "test":
                return "🧪 Preview: " + render(self.config.get(g, "welcome"), ctx.author,
                                               self._server(g), 42)
            if action == "reset":
                return f"🧹 Reset {self.config.reset(g)} setting(s)."
        except ValueError as exc:  # WelcomeError and bad channel ids
            return f"❌ {exc}"
        return "❌ Usage: !welcome show|channel <id>|message <text>|goodbye <text|off>|on|off|test|reset"
