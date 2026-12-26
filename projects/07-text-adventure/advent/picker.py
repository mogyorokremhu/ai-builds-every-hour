"""Adventure picker menu (task 19.6).

CLI: python -m advent.picker [DIR ...] [--list] [--choice N]
Scans directories (default: the bundled ``worlds/``) for adventures: a loose ``*.adv`` file
with an ``@world`` header, or a folder holding ``main.adv``. Shows a numbered menu and plays
the chosen world.
"""
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

DEFAULT_DIR = Path(__file__).resolve().parent.parent / "worlds"
_KEY = re.compile(r"^([a-z_]+):\s*(.*)$")


@dataclass(frozen=True)
class Entry:
    """One adventure found on disk."""
    path: Path
    title: str
    author: str
    blurb: str


def read_header(text: str) -> dict[str, str]:
    """Pull title/author/intro out of the ``@world`` block without building the world."""
    meta: dict[str, str] = {}
    in_world = False
    block: str | None = None
    for line in text.splitlines():
        if line.startswith("@"):
            if in_world:
                break
            in_world = line.strip() == "@world"
            continue
        if not in_world:
            continue
        if block is not None:
            if line.startswith((" ", "\t")):
                meta[block] = (meta[block] + " " + line.strip()).strip()
                continue
            block = None
        m = _KEY.match(line)
        if m:
            key, val = m.groups()
            if val.strip() == "|":
                block = key
                meta[key] = ""
            else:
                meta[key] = val.strip()
    return meta


def _entry(path: Path) -> Entry | None:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None
    if "@world" not in text:
        return None
    meta = read_header(text)
    blurb = meta.get("intro", "")
    if len(blurb) > 70:
        blurb = blurb[:67].rstrip() + "..."
    title = meta.get("title") or path.stem
    return Entry(path, title, meta.get("author", "unknown"), blurb)


def discover(dirs: list[Path]) -> list[Entry]:
    """Find playable adventures, sorted by title."""
    found: list[Entry] = []
    for d in dirs:
        if not d.is_dir():
            continue
        for child in sorted(d.iterdir()):
            cand = child / "main.adv" if child.is_dir() else child
            if cand.suffix == ".adv" and cand.is_file():
                e = _entry(cand)
                if e:
                    found.append(e)
    return sorted(found, key=lambda e: e.title.lower())


def render_menu(entries: list[Entry]) -> str:
    """Numbered menu text."""
    lines = ["Choose an adventure:", ""]
    for i, e in enumerate(entries, 1):
        lines.append(f"  {i}. {e.title}  (by {e.author})")
        if e.blurb:
            lines.append(f"       {e.blurb}")
    lines += ["", "Type a number or part of a title, or q to quit."]
    return "\n".join(lines)


def pick(entries: list[Entry], answer: str) -> Entry | None:
    """Resolve an answer: a 1-based number, or a unique title substring."""
    a = answer.strip().lower()
    if not a:
        return None
    if a.isdigit():
        n = int(a)
        return entries[n - 1] if 1 <= n <= len(entries) else None
    hits = [e for e in entries if a in e.title.lower()]
    return hits[0] if len(hits) == 1 else None


def run_menu(entries: list[Entry], ask: Callable[[str], str] = input,
             write: Callable[[str], None] = print) -> Entry | None:
    """Show the menu until a valid choice (returned) or quit/EOF (None)."""
    if not entries:
        write("No adventures found.")
        return None
    write(render_menu(entries))
    while True:
        try:
            answer = ask("> ")
        except EOFError:
            return None
        if answer.strip().lower() in ("q", "quit", "exit"):
            return None
        chosen = pick(entries, answer)
        if chosen:
            return chosen
        write("Not a valid choice, try again.")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="advent.picker", description="Pick an adventure to play.")
    ap.add_argument("dirs", nargs="*", type=Path)
    ap.add_argument("--list", action="store_true", help="print the menu and exit")
    ap.add_argument("--choice", help="answer the menu non-interactively")
    args = ap.parse_args(argv)
    entries = discover(args.dirs or [DEFAULT_DIR])
    if args.list:
        print(render_menu(entries) if entries else "No adventures found.")
        return 0 if entries else 1
    ask = (lambda _p: args.choice) if args.choice is not None else input
    chosen = run_menu(entries, ask)
    if chosen is None:
        return 1 if not entries else 0
    from .advinclude import build_file
    from .game import Game
    from .player import Player
    built = build_file(chosen.path)
    Game(built.world, Player(built.start), built.intro).play(write=print)
    return 0


if __name__ == "__main__":
    sys.exit(main())
