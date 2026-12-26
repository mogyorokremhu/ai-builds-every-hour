"""Graphviz export (task 18.4): write a world's room graph as DOT source.

Usage::

    python -m advent.dotexport FILE.adv [--hidden] [--ids] [-o OUT.dot]

Two-way exits are merged into one edge with arrows at both ends; one-way exits get a single
arrow. Door exits are dashed, hidden exits (with --hidden) are dotted and grey, up/down exits
are blue. The start room is double-circled style (bold, filled). Render with
``dot -Tpng out.dot -o out.png``.
"""
from __future__ import annotations

import sys
from pathlib import Path

from .adverrors import load_report
from .advparser import BuiltWorld


def _q(text: str) -> str:
    """Quote a string for DOT."""
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def to_dot(built: BuiltWorld, hidden: bool = False, ids: bool = False) -> str:
    """Return the DOT source for the world's room graph."""
    rooms = built.world.rooms
    lines = ["digraph world {", "  rankdir=LR;", "  node [shape=box, style=rounded];"]
    if built.title:
        lines.append(f"  label={_q(built.title)}; labelloc=t;")
    for rid in sorted(rooms):
        text = rid if ids else rooms[rid].name
        attrs = [f"label={_q(text)}"]
        if rid == built.start:
            attrs.append('style="rounded,filled,bold"')
            attrs.append('fillcolor="#fff2b3"')
        lines.append(f"  {_q(rid)} [{', '.join(attrs)}];")
    seen: set[tuple[str, str, str]] = set()
    for rid in sorted(rooms):
        for d, ex in sorted(rooms[rid].exits.items(), key=lambda kv: kv[0].value):
            if ex.target not in rooms or (ex.hidden and not hidden):
                continue
            if (rid, ex.target, d.value) in seen:
                continue
            back = rooms[ex.target].exits.get(d.opposite)
            two_way = back is not None and back.target == rid and (hidden or not back.hidden)
            attrs = [f"label={_q(d.value)}"]
            if two_way:
                seen.add((ex.target, rid, d.opposite.value))
                attrs.append("dir=both")
            if ex.door:
                attrs.append("style=dashed")
            if ex.hidden:
                attrs += ["style=dotted", "color=grey50"]
            elif d.value in ("up", "down"):
                attrs.append("color=blue")
            lines.append(f"  {_q(rid)} -> {_q(ex.target)} [{', '.join(attrs)}];")
    lines.append("}")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    out = None
    if "-o" in args:
        i = args.index("-o")
        if i + 1 >= len(args):
            print("-o needs a file name")
            return 2
        out = args[i + 1]
        del args[i:i + 2]
    hidden, ids = "--hidden" in args, "--ids" in args
    paths = [a for a in args if not a.startswith("-")]
    if not paths:
        print("usage: python -m advent.dotexport FILE.adv [--hidden] [--ids] [-o OUT.dot]")
        return 2
    built, report = load_report(Path(paths[0]))
    if built is None:
        print(report)
        return 2
    dot = to_dot(built, hidden=hidden, ids=ids)
    if out:
        Path(out).write_text(dot, encoding="utf-8")
    else:
        sys.stdout.write(dot)
    return 0


if __name__ == "__main__":
    sys.exit(main())
