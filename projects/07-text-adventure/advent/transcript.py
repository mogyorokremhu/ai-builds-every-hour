"""Transcript recorder (task 19.1).

`Recorder` wraps a `Game`, remembers every command with the reply it produced, and can save
the session as a plain-text transcript (`> command` / reply blocks) or as JSON. A saved
transcript can be read back with `load_transcript` / `parse_text` for replay tests (19.2).

CLI: python -m advent.transcript FILE.adv [-o OUT.txt] [--json] < commands
     (reads commands from stdin, one per line, plays them and prints the transcript)
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path

from .game import Game

HEADER = "# Advent transcript"


def _esc(text: str) -> str:
    """Protect reply lines that start with '>' or a backslash so they never look like commands."""
    return "\n".join("\\" + ln if ln[:1] in (">", "\\") else ln for ln in text.split("\n"))


def _unesc(line: str) -> str:
    return line[1:] if line[:1] == "\\" else line


@dataclass
class Entry:
    """One turn: what the player typed and what the game answered."""

    command: str
    reply: str


@dataclass
class Transcript:
    """An ordered list of entries plus the opening text and optional metadata."""

    opening: str = ""
    entries: list[Entry] = field(default_factory=list)
    meta: dict[str, str] = field(default_factory=dict)

    def commands(self) -> list[str]:
        return [e.command for e in self.entries]

    def to_text(self) -> str:
        lines = [HEADER]
        for key in sorted(self.meta):
            lines.append(f"# {key}: {self.meta[key]}")
        lines.append("")
        lines.append(_esc(self.opening))
        for e in self.entries:
            lines.append("")
            lines.append(f"> {e.command}")
            lines.append(_esc(e.reply))
        return "\n".join(lines).rstrip("\n") + "\n"

    def to_json(self) -> str:
        return json.dumps({"meta": self.meta, "opening": self.opening,
                           "entries": [{"command": e.command, "reply": e.reply}
                                       for e in self.entries]}, indent=2)


class Recorder:
    """Plays commands on a game while keeping a transcript of everything."""

    def __init__(self, game: Game, **meta: str) -> None:
        self.game = game
        self.transcript = Transcript(meta={k: str(v) for k, v in meta.items()})
        self._started = False

    def start(self) -> str:
        """Start the game (once) and record the opening text."""
        if not self._started:
            self._started = True
            self.game.start()
            self.transcript.opening = self.game.flush()
        return self.transcript.opening

    def send(self, line: str) -> str:
        """Run one command, record it and return the reply. Quit stops the recording."""
        self.start()
        if self.game.finished:
            return ""
        self.game.submit(line)
        reply = self.game.flush()
        self.transcript.entries.append(Entry(line.strip(), reply))
        return reply

    def run(self, lines: list[str]) -> Transcript:
        for line in lines:
            if self.game.finished:
                break
            self.send(line)
        self.start()
        return self.transcript

    def save(self, path: str | Path, as_json: bool = False) -> None:
        text = self.transcript.to_json() if as_json else self.transcript.to_text()
        Path(path).write_text(text, encoding="utf-8")


def parse_text(text: str) -> Transcript:
    """Parse the plain-text format produced by `Transcript.to_text`."""
    lines = text.split("\n")
    if not lines or lines[0] != HEADER:
        raise ValueError("not an Advent transcript (missing header)")
    tr = Transcript()
    i = 1
    while i < len(lines) and lines[i].startswith("# "):
        key, _, value = lines[i][2:].partition(": ")
        tr.meta[key] = value
        i += 1
    body = lines[i + 1:] if i < len(lines) else []
    chunk: list[str] = []
    command: str | None = None

    def close() -> None:
        reply = "\n".join(chunk).strip("\n")
        if command is None:
            tr.opening = reply
        else:
            tr.entries.append(Entry(command, reply))

    for ln in body:
        if ln.startswith("> "):
            close()
            command, chunk = ln[2:], []
            continue
        chunk.append(_unesc(ln))
    close()
    return tr


def load_transcript(path: str | Path) -> Transcript:
    """Load a transcript saved as text or JSON (detected from the first character)."""
    raw = Path(path).read_text(encoding="utf-8")
    if raw.lstrip().startswith("{"):
        data = json.loads(raw)
        return Transcript(data.get("opening", ""),
                          [Entry(e["command"], e["reply"]) for e in data.get("entries", [])],
                          dict(data.get("meta", {})))
    return parse_text(raw)


def main(argv: list[str] | None = None) -> int:
    from .advparser import load_text
    from .player import Player
    ap = argparse.ArgumentParser(prog="advent.transcript", description=__doc__.split("\n")[0])
    ap.add_argument("file", help=".adv world file")
    ap.add_argument("-o", "--output", help="write the transcript here instead of stdout")
    ap.add_argument("--json", action="store_true", help="JSON instead of plain text")
    args = ap.parse_args(argv)
    built = load_text(Path(args.file).read_text(encoding="utf-8"))
    game = Game(built.world, Player(built.start), built.intro)
    rec = Recorder(game, world=built.title or Path(args.file).stem)
    rec.run([ln.rstrip("\n") for ln in sys.stdin if ln.strip()])
    if args.output:
        rec.save(args.output, args.json)
    else:
        sys.stdout.write(rec.transcript.to_json() if args.json else rec.transcript.to_text())
    return 0


if __name__ == "__main__":
    sys.exit(main())
