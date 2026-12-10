"""Bot: wires a gateway, the parser and a command registry together."""
from __future__ import annotations

import dataclasses
import inspect
from typing import Any

from .checks import CheckFailure, run_checks
from .context import Context
from .cooldowns import CooldownManager
from .errors import UnknownCommand, UserInputError
from .events import EventBus
from .gateway import Gateway, OutgoingMessage
from .hooks import ErrorHooks
from .models import Guild, Message
from .parser import parse_command
from .audit import AuditLog
from .permissions import PermissionManager
from .plugins import PluginManager
from .prefixes import PrefixConfig, PrefixError
from .registry import Command, CommandRegistry
from .usage import bind


class _CtxView:
    """Registry view whose commands hide the leading ``ctx`` parameter from the binder."""

    def __init__(self, registry: CommandRegistry) -> None:
        self._r = registry

    def get(self, name: str) -> Command | None:
        cmd = self._r.get(name)
        if cmd is not None and _takes_ctx(cmd):
            return dataclasses.replace(cmd, params=cmd.params[1:])
        return cmd

    def commands(self, include_hidden: bool = False) -> list[Command]:
        return self._r.commands(include_hidden)


def _takes_ctx(cmd: Command) -> bool:
    if not cmd.params:
        return False
    first = cmd.params[0]
    return first.name in ("ctx", "context") or first.annotation in (Context, "Context")


class Bot:
    """Receives gateway events, runs matching commands and emits lifecycle events.

    Events emitted on ``bot.events``: ``ready``, ``message``, ``command``,
    ``command_error`` (ctx, exc), ``command_unknown`` (ctx, name).
    """

    def __init__(self, gateway: Gateway, registry: CommandRegistry | None = None,
                 prefix: str = "!", *, reply_to_errors: bool = True,
                 reply_unknown: bool = False) -> None:
        self.gateway = gateway
        self.registry = registry if registry is not None else CommandRegistry()
        self.prefixes = PrefixConfig(prefix)
        self.events = EventBus()
        self.cooldowns = CooldownManager()
        self.errors = ErrorHooks()
        self.permissions = PermissionManager()
        self.audit = AuditLog()
        self.owner_ids: set[int] = set()
        self.plugins = PluginManager(self)
        self.guilds: dict[int, Guild] = {}
        self.reply_to_errors = reply_to_errors
        self.reply_unknown = reply_unknown
        self.commands_run = 0
        gateway.set_callback(self._on_event)
        self._install_builtins()

    # -- lifecycle -----------------------------------------------------------
    def add_guild(self, guild: Guild) -> Guild:
        self.guilds[guild.id] = guild
        return guild

    def start(self) -> None:
        self.gateway.connect()
        self.events.emit("ready", self)

    def run(self, limit: int = 10_000) -> int:
        """Connect, process every scripted event, disconnect; return events handled."""
        self.start()
        try:
            return self.gateway.run_until_empty(limit)
        finally:
            self.gateway.close()

    # -- event handling ------------------------------------------------------
    def _on_event(self, name: str, data: dict[str, Any]) -> None:
        self.events.emit(name, **data)
        if name == "message_create" and isinstance(data.get("message"), Message):
            self.handle_message(data["message"])

    def prefix_for(self, message: Message) -> str:
        return self.prefixes.get(message.channel.guild_id)

    def handle_message(self, message: Message) -> bool:
        """Process one message. Returns True if a command ran successfully."""
        self.events.emit("message", message)
        if message.author.bot:
            return False
        prefix = self.prefix_for(message)
        parsed = parse_command(message.content, prefix)
        if parsed is None:
            return False
        ctx = Context(message, self.gateway, self.guilds.get(message.channel.guild_id or -1),
                      prefix, parsed.name, list(parsed.args), dict(parsed.flags), self)
        try:
            cmd, args = bind(_CtxView(self.registry), parsed, prefix)  # type: ignore[arg-type]
        except UnknownCommand as exc:
            self.events.emit("command_unknown", ctx, parsed.name)
            if self.reply_unknown:
                ctx.reply(exc.render())
            return False
        except UserInputError as exc:
            self._report(ctx, exc, parsed.name)
            return False
        real = self.registry.get(cmd.name)
        assert real is not None
        try:
            run_checks(real.callback, ctx, real.name)
        except UserInputError as exc:
            if isinstance(exc, CheckFailure):
                entry = self.audit.record(ctx, real.name, exc)
                self.events.emit("command_denied", ctx, entry)
            self._report(ctx, exc, real.name)
            return False
        spec = self.cooldowns.spec_for(real.name, real.callback)
        if spec is not None:
            try:
                self.cooldowns.acquire(real.name, spec, message)
            except UserInputError as exc:
                self._report(ctx, exc, real.name)
                return False
        call_args = [ctx, *args] if _takes_ctx(real) else args
        try:
            result = real.callback(*call_args)
        except UserInputError as exc:
            self._report(ctx, exc, real.name)
            return False
        except Exception as exc:  # noqa: BLE001 - a bad handler must not kill the bot
            self.events.emit("command_error", ctx, exc)
            if self.errors.dispatch(ctx, exc, real.name):
                return False
            if self.reply_to_errors:
                ctx.reply(f"💥 `{real.name}` failed: {type(exc).__name__}")
            return False
        self.commands_run += 1
        if isinstance(result, str) and result:
            ctx.send(result)
        self.events.emit("command", ctx, real)
        return True

    def _report(self, ctx: Context, exc: UserInputError, command: str | None = None) -> None:
        self.events.emit("command_error", ctx, exc)
        if self.errors.dispatch(ctx, exc, command):
            return
        if self.reply_to_errors:
            ctx.reply(exc.render())

    # -- built-ins -----------------------------------------------------------
    def _install_builtins(self) -> None:
        bot = self

        def prefix(ctx: Context, new: str = "") -> str:
            """Show or change this server's command prefix (owner only)."""
            gid = ctx.channel.guild_id
            if gid is None:
                return f"Prefix in DMs is always `{bot.prefixes.default}`."
            if not new:
                return f"Prefix here is `{bot.prefixes.get(gid)}`."
            guild = bot.guilds.get(gid)
            if guild is not None and ctx.author.id != guild.owner_id:
                return "Only the server owner can change the prefix."
            if new == "reset":
                bot.prefixes.reset(gid)
                return f"Prefix reset to `{bot.prefixes.default}`."
            try:
                bot.prefixes.set(gid, new)
            except PrefixError as exc:
                return f"❌ {exc}"
            return f"Prefix is now `{new}`."

        if "prefix" not in self.registry:
            self.registry.add(Command("prefix", prefix, description=prefix.__doc__ or "",
                                      params=list(inspect.signature(prefix).parameters.values())))
