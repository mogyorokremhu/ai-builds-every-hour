"""Plugin dependency declarations: ordering, cycle detection and ordered loading."""
from __future__ import annotations

from .plugins import Plugin, PluginError, PluginManager


def _name(cls: type[Plugin]) -> str:
    return cls.name or cls.__name__.lower()


def resolve_order(classes: list[type[Plugin]], loaded: set[str] | frozenset[str] = frozenset()) -> list[type[Plugin]]:
    """Order plugin classes so each comes after everything it ``requires``.

    ``loaded`` names count as already satisfied. Raises PluginError on a missing
    dependency or a cycle (the message shows the cycle path).
    """
    by_name = {_name(c): c for c in classes}
    order: list[type[Plugin]] = []
    state: dict[str, int] = {}  # 1 = visiting, 2 = done

    def visit(name: str, path: list[str]) -> None:
        if state.get(name) == 2:
            return
        if state.get(name) == 1:
            cycle = path[path.index(name):] + [name]
            raise PluginError("dependency cycle: " + " -> ".join(cycle))
        state[name] = 1
        for req in by_name[name].requires:
            if req in by_name:
                visit(req, path + [name])
            elif req not in loaded:
                raise PluginError(f"{name}: missing required plugin {req!r}")
        state[name] = 2
        order.append(by_name[name])

    for n in sorted(by_name):
        visit(n, [])
    return order


def load_ordered(manager: PluginManager, classes: list[type[Plugin]]) -> list[Plugin]:
    """Load classes in dependency order. If one fails, plugins loaded by this call are rolled back."""
    ordered = resolve_order(classes, frozenset(manager.names()))
    done: list[Plugin] = []
    try:
        for cls in ordered:
            done.append(manager.load(cls))
    except PluginError:
        for p in reversed(done):
            if p.name in manager:
                manager.unload(p.name, force=True)
        raise
    return done


def unload_tree(manager: PluginManager, name: str) -> list[str]:
    """Unload ``name`` and everything that (transitively) depends on it, dependents first."""
    if name not in manager:
        raise PluginError(f"plugin not loaded: {name!r}")
    seen: list[str] = []

    def walk(n: str) -> None:
        for d in manager.dependents(n):
            if d not in seen:
                walk(d)
        if n not in seen:
            seen.append(n)

    walk(name)
    for n in seen:
        manager.unload(n, force=True)
    return seen
