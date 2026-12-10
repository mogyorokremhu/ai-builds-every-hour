"""Command registry and the ``@command`` decorator."""
from __future__ import annotations

import inspect
from dataclasses import dataclass, field
from typing import Any, Callable


class RegistryError(Exception):
    """Raised for duplicate names or unknown commands."""


@dataclass
class Command:
    name: str
    callback: Callable[..., Any]
    aliases: tuple[str, ...] = ()
    description: str = ""
    hidden: bool = False
    params: list[inspect.Parameter] = field(default_factory=list)

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        return self.callback(*args, **kwargs)


class CommandRegistry:
    """Stores commands by name and alias (case-insensitive)."""

    def __init__(self) -> None:
        self._commands: dict[str, Command] = {}
        self._lookup: dict[str, Command] = {}

    def add(self, cmd: Command) -> Command:
        keys = [cmd.name.lower(), *(a.lower() for a in cmd.aliases)]
        for k in keys:
            if k in self._lookup:
                raise RegistryError(f"name or alias already registered: {k!r}")
        self._commands[cmd.name.lower()] = cmd
        for k in keys:
            self._lookup[k] = cmd
        return cmd

    def remove(self, name: str) -> Command:
        cmd = self.get(name)
        if cmd is None:
            raise RegistryError(f"unknown command: {name!r}")
        del self._commands[cmd.name.lower()]
        for k in [k for k, v in self._lookup.items() if v is cmd]:
            del self._lookup[k]
        return cmd

    def get(self, name: str) -> Command | None:
        return self._lookup.get(name.lower())

    def __contains__(self, name: str) -> bool:
        return name.lower() in self._lookup

    def __len__(self) -> int:
        return len(self._commands)

    def commands(self, include_hidden: bool = False) -> list[Command]:
        return sorted((c for c in self._commands.values() if include_hidden or not c.hidden),
                      key=lambda c: c.name)

    def command(self, name: str | None = None, *, aliases: tuple[str, ...] | list[str] = (),
                description: str = "", hidden: bool = False) -> Callable[[Callable[..., Any]], Command]:
        """Decorator: ``@registry.command("ping", aliases=["p"])``."""
        def deco(fn: Callable[..., Any]) -> Command:
            doc = inspect.getdoc(fn) or ""
            cmd = Command(
                name=name or fn.__name__,
                callback=fn,
                aliases=tuple(aliases),
                description=description or (doc.splitlines()[0] if doc else ""),
                hidden=hidden,
                params=list(inspect.signature(fn).parameters.values()),
            )
            return self.add(cmd)
        return deco


default_registry = CommandRegistry()
command = default_registry.command
