"""Subcommand groups: ``!mod ban @user`` dispatches to a ``ban`` subcommand of ``mod``."""
from __future__ import annotations

import inspect
from typing import Any, Callable

from .bot import _CtxView, _takes_ctx
from .context import Context
from .errors import UnknownCommand
from .parser import ParsedCommand
from .registry import Command, CommandRegistry
from .usage import bind, suggest


class Group:
    """A command that owns its own registry of subcommands (aliases work on both levels)."""

    def __init__(self, registry: CommandRegistry, name: str, *, aliases: tuple[str, ...] = (),
                 description: str = "", default: Callable[..., Any] | None = None) -> None:
        self.name = name
        self.subcommands = CommandRegistry()
        self.default = default
        self.description = description or f"Group of subcommands: use `{name} <sub>`."
        registry.add(Command(name, self._invoke, aliases=tuple(aliases),
                             description=self.description,
                             params=list(inspect.signature(self._invoke).parameters.values())))

    def command(self, name: str | None = None, *, aliases: tuple[str, ...] = (),
                description: str = "") -> Callable[[Callable[..., Any]], Command]:
        """Decorator registering a subcommand."""
        return self.subcommands.command(name, aliases=aliases, description=description)

    def listing(self) -> str:
        subs = self.subcommands.commands()
        lines = [f"**{self.name}** subcommands:"]
        lines += [f"• `{c.name}` — {c.description}" if c.description else f"• `{c.name}`"
                  for c in subs]
        return "\n".join(lines)

    def _invoke(self, ctx: Context, sub: str = "", *rest: str) -> Any:
        """Run a subcommand of this group."""
        if not sub:
            if self.default is not None:
                return self.default(ctx)
            return self.listing()
        parsed = ParsedCommand(sub, list(rest), dict(ctx.flags))
        view = _CtxView(self.subcommands)
        try:
            cmd, args = bind(view, parsed, f"{ctx.prefix}{self.name} ")  # type: ignore[arg-type]
        except UnknownCommand:
            hint = suggest(self.subcommands, sub)
            extra = f" Did you mean `{hint[0]}`?" if hint else ""
            return f"Unknown subcommand `{sub}` of `{self.name}`.{extra}\n{self.listing()}"
        real = self.subcommands.get(cmd.name)
        assert real is not None
        return real.callback(ctx, *args) if _takes_ctx(real) else real.callback(*args)
