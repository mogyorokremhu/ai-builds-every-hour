"""Command checks: decorators that gate a handler on roles, permissions or ownership."""
from __future__ import annotations

from typing import Any, Callable

from .errors import UserInputError
from .permissions import Permission


class CheckFailure(UserInputError):
    """A command check refused the caller; the message is safe to show in chat."""

    def __init__(self, message: str, command: str | None = None, check: str = "") -> None:
        super().__init__(message, command=command)
        self.check = check


def _add(fn: Any, check: Callable[[Any], None]) -> Any:
    existing = list(getattr(fn, "__checks__", ()))
    existing.append(check)
    fn.__checks__ = existing
    return fn


def run_checks(fn: Any, ctx: Any, command: str) -> None:
    """Run every check attached to ``fn``; the first failure raises CheckFailure."""
    for check in getattr(fn, "__checks__", ()):
        try:
            check(ctx)
        except CheckFailure as exc:
            exc.command = command
            raise


def _guild_id(ctx: Any, name: str) -> int:
    gid = ctx.channel.guild_id
    if gid is None:
        raise CheckFailure("This command only works in a server.", check=name)
    return gid


def _owner_id(ctx: Any) -> int | None:
    return ctx.guild.owner_id if ctx.guild is not None else None


def guild_only() -> Callable[[Any], Any]:
    def deco(fn: Any) -> Any:
        return _add(fn, lambda ctx: _guild_id(ctx, "guild_only"))
    return deco


def is_owner() -> Callable[[Any], Any]:
    """Only the guild owner (or the bot's ``owner_ids``) may run the command."""
    def check(ctx: Any) -> None:
        if ctx.author.id in getattr(ctx.bot, "owner_ids", ()):
            return
        if ctx.guild is None or ctx.author.id != ctx.guild.owner_id:
            raise CheckFailure("Only the server owner can use this.", check="is_owner")
    return lambda fn: _add(fn, check)


def has_role(*names: str) -> Callable[[Any], Any]:
    """Caller needs at least one of the named roles."""
    def check(ctx: Any) -> None:
        gid = _guild_id(ctx, "has_role")
        if ctx.author.id == _owner_id(ctx):
            return
        pm = ctx.bot.permissions
        if not any(pm.has_role(gid, ctx.author.id, n) for n in names):
            raise CheckFailure("You need the role " + " or ".join(f"`{n}`" for n in names) + ".",
                               check="has_role")
    return lambda fn: _add(fn, check)


def has_permission(perm: Permission) -> Callable[[Any], Any]:
    """Caller needs every flag in ``perm`` (administrators and the owner always pass).

    Per-channel overrides for the channel the command ran in are taken into account."""
    def check(ctx: Any) -> None:
        gid = _guild_id(ctx, "has_permission")
        cid = getattr(ctx.channel, "id", None)
        if not ctx.bot.permissions.can(gid, ctx.author.id, perm, _owner_id(ctx), cid):
            missing = Permission(perm & ~ctx.bot.permissions.permissions_for(
                gid, ctx.author.id, _owner_id(ctx), cid))
            names = ", ".join(f"`{p.name}`" for p in Permission if p and p in missing)
            raise CheckFailure(f"You are missing permission: {names}.", check="has_permission")
    return lambda fn: _add(fn, check)
