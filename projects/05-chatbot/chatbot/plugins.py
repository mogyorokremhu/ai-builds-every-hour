"""Plugin base class with lifecycle hooks, plus the manager that loads/unloads plugins."""
from __future__ import annotations

from typing import Any, Callable, TYPE_CHECKING

from .registry import Command, RegistryError

if TYPE_CHECKING:  # pragma: no cover
    from .bot import Bot


class PluginError(Exception):
    """Raised for duplicate, unknown or failing plugins."""


def command(name: str | None = None, *, aliases: tuple[str, ...] = (), description: str = "",
            hidden: bool = False) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Mark a plugin method as a command; bound to the plugin instance on load."""
    def deco(fn: Callable[..., Any]) -> Callable[..., Any]:
        fn.__plugin_command__ = {"name": name or fn.__name__, "aliases": tuple(aliases),
                                 "description": description, "hidden": hidden}
        return fn
    return deco


def listener(event: str, *, priority: int = 0) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Mark a plugin method as an event listener for ``event``."""
    def deco(fn: Callable[..., Any]) -> Callable[..., Any]:
        fn.__plugin_listeners__ = [*getattr(fn, "__plugin_listeners__", []), (event, priority)]
        return fn
    return deco


class Plugin:
    """Base class. Subclass, set ``name`` and decorate methods with ``@command``/``@listener``.

    Lifecycle: ``on_load`` (after commands/listeners are registered), ``on_ready`` (when the
    bot emits ``ready``, or immediately if it already has), ``on_unload`` (before removal).
    """

    name: str = ""
    version: str = "1.0"
    description: str = ""
    requires: tuple[str, ...] = ()

    def __init__(self) -> None:
        self.bot: "Bot | None" = None
        self.commands: list[Command] = []
        self._listeners: list[tuple[str, Callable[..., Any]]] = []
        if not self.name:
            self.name = type(self).__name__.lower()

    # lifecycle hooks -- override as needed
    def on_load(self, bot: "Bot") -> None: ...
    def on_ready(self, bot: "Bot") -> None: ...
    def on_unload(self, bot: "Bot") -> None: ...

    def _collect(self) -> tuple[list[dict[str, Any]], list[tuple[str, int, Callable[..., Any]]]]:
        cmds, lsts = [], []
        for attr in dir(type(self)):
            raw = getattr(type(self), attr, None)
            if raw is None:
                continue
            bound = getattr(self, attr)
            meta = getattr(raw, "__plugin_command__", None)
            if meta:
                cmds.append({**meta, "fn": bound})
            for ev, prio in getattr(raw, "__plugin_listeners__", []):
                lsts.append((ev, prio, bound))
        return cmds, lsts


class PluginManager:
    """Loads plugin instances into a bot and tracks everything they registered."""

    def __init__(self, bot: "Bot") -> None:
        self.bot = bot
        self._plugins: dict[str, Plugin] = {}
        self._ready_seen = False
        bot.events.on("ready", self._on_bot_ready)

    def _on_bot_ready(self, *_: Any) -> None:
        self._ready_seen = True
        for p in list(self._plugins.values()):
            p.on_ready(self.bot)

    def load(self, plugin: Plugin | type[Plugin]) -> Plugin:
        if isinstance(plugin, type):
            plugin = plugin()
        if plugin.name in self._plugins:
            raise PluginError(f"plugin already loaded: {plugin.name!r}")
        missing = [r for r in plugin.requires if r not in self._plugins]
        if missing:
            raise PluginError(f"{plugin.name}: missing required plugins: {', '.join(missing)}")
        cmds, lsts = plugin._collect()
        added: list[Command] = []
        try:
            for meta in cmds:
                fn = meta["fn"]
                import inspect
                cmd = Command(name=meta["name"], callback=fn, aliases=meta["aliases"],
                              description=meta["description"] or (inspect.getdoc(fn) or "").split("\n")[0],
                              hidden=meta["hidden"], params=list(inspect.signature(fn).parameters.values()))
                self.bot.registry.add(cmd)
                added.append(cmd)
        except RegistryError as exc:
            for c in added:
                self.bot.registry.remove(c.name)
            raise PluginError(f"{plugin.name}: {exc}") from exc
        plugin.bot, plugin.commands = self.bot, added
        for ev, prio, fn in lsts:
            self.bot.events.on(ev, fn, priority=prio)
            plugin._listeners.append((ev, fn))
        self._plugins[plugin.name] = plugin
        try:
            plugin.on_load(self.bot)
        except Exception as exc:
            self.unload(plugin.name, _run_hook=False)
            raise PluginError(f"{plugin.name}: on_load failed: {exc}") from exc
        if self._ready_seen:
            plugin.on_ready(self.bot)
        return plugin

    def dependents(self, name: str) -> list[str]:
        """Names of loaded plugins that directly require ``name``."""
        return sorted(n for n, p in self._plugins.items() if name in p.requires)

    def unload(self, name: str, *, _run_hook: bool = True, force: bool = False) -> Plugin:
        plugin = self._plugins.get(name)
        if plugin is None:
            raise PluginError(f"plugin not loaded: {name!r}")
        deps = self.dependents(name)
        if deps and not force:
            raise PluginError(f"{name}: required by {', '.join(deps)}")
        if _run_hook:
            plugin.on_unload(self.bot)
        for c in plugin.commands:
            if c.name in self.bot.registry:
                self.bot.registry.remove(c.name)
        for ev, fn in plugin._listeners:
            self.bot.events.off(ev, fn)
        plugin._listeners.clear()
        plugin.commands = []
        plugin.bot = None
        del self._plugins[name]
        return plugin

    def get(self, name: str) -> Plugin | None:
        return self._plugins.get(name)

    def names(self) -> list[str]:
        return sorted(self._plugins)

    def __contains__(self, name: str) -> bool:
        return name in self._plugins

    def __len__(self) -> int:
        return len(self._plugins)
