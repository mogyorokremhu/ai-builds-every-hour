"""Discover and load plugin modules from a directory."""
from __future__ import annotations

import importlib.util
import inspect
from pathlib import Path
from types import ModuleType

from .plugins import Plugin, PluginError, PluginManager


def import_file(path: Path) -> ModuleType:
    """Import a ``.py`` file as an isolated module (fresh each call, never cached)."""
    spec = importlib.util.spec_from_file_location(f"chatbot_plugin_{path.stem}", path)
    if spec is None or spec.loader is None:
        raise PluginError(f"cannot import {path}")
    module = importlib.util.module_from_spec(spec)
    try:
        # compile from source (no stale .pyc: same-size edits within one second must reload)
        code = compile(path.read_text(encoding="utf-8"), str(path), "exec")
        exec(code, module.__dict__)
    except Exception as exc:
        raise PluginError(f"{path.name}: import failed: {exc}") from exc
    return module


def plugin_classes(module: ModuleType) -> list[type[Plugin]]:
    """Plugin subclasses defined in (not merely imported into) ``module``."""
    return [c for _, c in inspect.getmembers(module, inspect.isclass)
            if issubclass(c, Plugin) and c is not Plugin and c.__module__ == module.__name__]


def discover(directory: str | Path) -> list[Path]:
    """Plugin files in ``directory``: ``*.py`` not starting with ``_``, sorted by name."""
    d = Path(directory)
    if not d.is_dir():
        raise PluginError(f"not a directory: {d}")
    return sorted(p for p in d.glob("*.py") if not p.name.startswith("_"))


def load_directory(manager: PluginManager, directory: str | Path) -> tuple[list[Plugin], dict[str, str]]:
    """Load every plugin in a directory. Returns (loaded, {filename: error}); one bad file never stops the rest."""
    loaded: list[Plugin] = []
    errors: dict[str, str] = {}
    for path in discover(directory):
        try:
            for cls in plugin_classes(import_file(path)):
                loaded.append(manager.load(cls))
        except PluginError as exc:
            errors[path.name] = str(exc)
    return loaded, errors
