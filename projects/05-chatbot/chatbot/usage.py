"""Usage strings, help text and argument binding built from command signatures."""
from __future__ import annotations

import difflib
import inspect
from typing import Any

from .converters import ConversionError, convert
from .errors import BadArgument, MissingArgument, TooManyArguments, UnknownCommand
from .parser import ParsedCommand
from .registry import Command, CommandRegistry

_TYPE_NAMES = {int: "number", float: "number", bool: "yes/no", str: "text"}


def _hint(p: inspect.Parameter) -> str:
    ann = p.annotation
    return _TYPE_NAMES.get(ann, "") if ann is not inspect.Parameter.empty else ""


def usage(cmd: Command, prefix: str = "!") -> str:
    """``!remind <duration> [note...]`` style one-liner. ``<x>`` required, ``[x]`` optional."""
    parts = [f"{prefix}{cmd.name}"]
    for p in cmd.params:
        if p.kind is p.VAR_POSITIONAL:
            parts.append(f"[{p.name}...]")
        elif p.kind in (p.VAR_KEYWORD, p.KEYWORD_ONLY):
            continue
        elif p.default is p.empty:
            parts.append(f"<{p.name}>")
        else:
            parts.append(f"[{p.name}={p.default!r}]")
    return " ".join(parts)


def command_help(cmd: Command, prefix: str = "!") -> str:
    lines = [f"**{prefix}{cmd.name}** — {cmd.description or 'no description'}",
             f"Usage: `{usage(cmd, prefix)}`"]
    if cmd.aliases:
        lines.append("Aliases: " + ", ".join(f"{prefix}{a}" for a in cmd.aliases))
    typed = [f"  {p.name}: {_hint(p)}" for p in cmd.params if _hint(p)]
    if typed:
        lines.append("Arguments:")
        lines.extend(typed)
    return "\n".join(lines)


def help_index(registry: CommandRegistry, prefix: str = "!") -> str:
    cmds = registry.commands()
    if not cmds:
        return "No commands available."
    width = max(len(c.name) for c in cmds)
    rows = [f"{prefix}{c.name.ljust(width)}  {c.description}".rstrip() for c in cmds]
    return "Commands:\n" + "\n".join(rows)


def suggest(registry: CommandRegistry, name: str) -> list[str]:
    names = [c.name for c in registry.commands()]
    return difflib.get_close_matches(name.lower(), names, n=3, cutoff=0.6)


def bind(registry: CommandRegistry, parsed: ParsedCommand, prefix: str = "!") -> tuple[Command, list[Any]]:
    """Resolve the command and convert positional args by annotation, raising UserInputError."""
    cmd = registry.get(parsed.name)
    if cmd is None:
        raise UnknownCommand(parsed.name, suggest(registry, parsed.name))
    u = usage(cmd, prefix)
    args = list(parsed.args)
    out: list[Any] = []
    for p in cmd.params:
        if p.kind is p.VAR_POSITIONAL:
            out.extend(_conv(a, p, cmd, u) for a in args)
            args = []
            break
        if p.kind in (p.VAR_KEYWORD, p.KEYWORD_ONLY):
            continue
        if args:
            out.append(_conv(args.pop(0), p, cmd, u))
        elif p.default is p.empty:
            raise MissingArgument(p.name, command=cmd.name, usage=u)
        else:
            out.append(p.default)
    if args:
        raise TooManyArguments(args, command=cmd.name, usage=u)
    return cmd, out


def _conv(value: str, p: inspect.Parameter, cmd: Command, u: str) -> Any:
    ann = p.annotation if p.annotation is not p.empty else None
    try:
        return convert(value, ann)
    except ConversionError as e:
        raise BadArgument(p.name, str(e), command=cmd.name, usage=u) from None
