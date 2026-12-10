"""Hot reload: re-import a plugin file and swap its plugins in place, rolling back on failure."""
from __future__ import annotations

from pathlib import Path

from .loader import import_file, plugin_classes
from .plugins import Plugin, PluginError, PluginManager


class HotReloader:
    """Tracks plugin files loaded through it so they can be reloaded when edited."""

    def __init__(self, manager: PluginManager) -> None:
        self.manager = manager
        self._files: dict[Path, list[type[Plugin]]] = {}
        self._mtimes: dict[Path, int] = {}

    @property
    def paths(self) -> list[Path]:
        return sorted(self._files)

    def load_file(self, path: str | Path) -> list[Plugin]:
        """Import and load every plugin in ``path``, remembering it for later reloads."""
        p = Path(path).resolve()
        classes = plugin_classes(import_file(p))
        loaded = [self.manager.load(c) for c in classes]
        self._files[p] = classes
        self._mtimes[p] = p.stat().st_mtime_ns
        return loaded

    def reload(self, path: str | Path) -> list[Plugin]:
        """Reload one tracked file. On any failure the previous plugins are restored and PluginError raised."""
        p = Path(path).resolve()
        if p not in self._files:
            raise PluginError(f"not tracked: {p.name}")
        old = self._files[p]
        new_classes = plugin_classes(import_file(p))  # import errors leave everything untouched
        for cls in old:
            if (cls.name or cls.__name__.lower()) in self.manager:
                self.manager.unload(cls.name or cls.__name__.lower(), force=True)
        loaded: list[Plugin] = []
        try:
            for cls in new_classes:
                loaded.append(self.manager.load(cls))
        except PluginError as exc:
            for plug in loaded:
                if plug.name in self.manager:
                    self.manager.unload(plug.name, force=True)
            for cls in old:
                self.manager.load(cls)
            raise PluginError(f"reload of {p.name} failed, rolled back: {exc}") from exc
        self._files[p] = new_classes
        self._mtimes[p] = p.stat().st_mtime_ns
        return loaded

    def changed(self) -> list[Path]:
        """Tracked files whose mtime differs from when they were last (re)loaded."""
        out = []
        for p, mt in self._mtimes.items():
            try:
                if p.stat().st_mtime_ns != mt:
                    out.append(p)
            except FileNotFoundError:
                out.append(p)
        return sorted(out)

    def reload_changed(self) -> tuple[list[Path], dict[str, str]]:
        """Reload every changed file. Returns (reloaded paths, {filename: error})."""
        done: list[Path] = []
        errors: dict[str, str] = {}
        for p in self.changed():
            try:
                self.reload(p)
                done.append(p)
            except (PluginError, OSError) as exc:
                errors[p.name] = str(exc)
                if p.exists():
                    self._mtimes[p] = p.stat().st_mtime_ns  # don't retry a broken file until edited again
        return done, errors
