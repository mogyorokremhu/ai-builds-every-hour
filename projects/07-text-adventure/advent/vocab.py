"""Vocabulary report (task 18.5).

Usage::

    python -m advent.vocab FILE.adv [--top N] [--quiet]

Reads the parsed `.adv` spec and prints what a player can type about the world: the noun table
(every word that names an item or actor, with the thing it points at), words that name more than
one thing (the parser will have to ask "which one?"), things with no alias at all, multi-word
names ending in a very generic noun (key, door, box...), and the most frequent descriptive words
in room and item text. Exit status: 0 clean, 1 notes found, 2 load failure.
"""
from __future__ import annotations

import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

from .advinclude import load_file
from .adverrors import format_issues
from .advparser import WorldSpec
from .stopwords import ARTICLES, FILLER, PROTECTED
from .synonyms import CANONICAL, SYNONYMS

_WORD = re.compile(r"[a-z][a-z'-]*")
_COMMON = ARTICLES | FILLER | PROTECTED | frozenset(
    "and or but is are was were be it its this that these those there here you he she they "
    "for by as not no so if has have had will can into out up down over too very".split())


# Head nouns so generic that many things share them; an alias is advisable.
_GENERIC_HEADS = frozenset({"key", "door", "box", "book", "stone", "thing", "object", "chest"})


@dataclass
class Report:
    nouns: dict[str, list[str]]          # word -> ids of things it names
    ambiguous: dict[str, list[str]]
    no_alias: list[str]
    missing_head: list[tuple[str, str]]  # (id, generic head noun)
    top_words: list[tuple[str, int]]
    verb_count: int
    synonym_count: int

    def notes(self) -> int:
        return len(self.ambiguous) + len(self.no_alias) + len(self.missing_head)


def analyse(spec: WorldSpec, top: int = 10) -> Report:
    """Build the vocabulary report for a parsed world spec."""
    nouns: dict[str, set[str]] = defaultdict(set)
    no_alias: list[str] = []
    missing_head: list[tuple[str, str]] = []
    counts: Counter[str] = Counter()
    for sec in list(spec.items) + list(spec.actors):
        name = str(sec.props.get("name", sec.id)).lower()
        aliases = [str(a).lower() for a in sec.props.get("aliases", ()) or ()]
        words = {name, *aliases}
        head = name.split()[-1]
        words.add(head)
        for w in words:
            nouns[w].add(sec.id)
        if not aliases:
            no_alias.append(sec.id)
        if len(name.split()) > 1 and head in _GENERIC_HEADS:
            missing_head.append((sec.id, head))
    for sec in list(spec.rooms) + list(spec.items) + list(spec.actors):
        text = str(sec.props.get("description", ""))
        counts.update(w for w in _WORD.findall(text.lower()) if w not in _COMMON and len(w) > 2)
    table = {w: sorted(ids) for w, ids in sorted(nouns.items())}
    amb = {w: ids for w, ids in table.items() if len(ids) > 1}
    return Report(table, amb, sorted(no_alias), sorted(missing_head),
                  counts.most_common(top), len(CANONICAL), len(SYNONYMS))


def format_report(rep: Report, quiet: bool = False) -> str:
    """Render the report as text."""
    out: list[str] = []
    if not quiet:
        out.append(f"Verbs understood: {rep.verb_count} canonical, {rep.synonym_count} synonyms")
        out.append(f"Noun words: {len(rep.nouns)}")
        for w, ids in rep.nouns.items():
            out.append(f"  {w:<16} -> {', '.join(ids)}")
        if rep.top_words:
            out.append("Frequent description words: "
                       + ", ".join(f"{w} ({n})" for w, n in rep.top_words))
    for w, ids in rep.ambiguous.items():
        out.append(f"ambiguous: '{w}' names {', '.join(ids)}")
    for iid in rep.no_alias:
        out.append(f"no-alias: '{iid}' has no aliases")
    for iid, head in rep.missing_head:
        out.append(f"generic-head: '{iid}' answers to the very generic '{head}'")
    out.append(f"{rep.notes()} note(s)")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    top = 10
    if "--top" in args:
        i = args.index("--top")
        try:
            top = int(args[i + 1])
        except (IndexError, ValueError):
            print("--top needs a number")
            return 2
        del args[i:i + 2]
    quiet = "--quiet" in args
    paths = [a for a in args if not a.startswith("-")]
    if not paths:
        print("usage: python -m advent.vocab FILE.adv [--top N] [--quiet]")
        return 2
    path = Path(paths[0])
    spec = load_file(path)
    if spec.issues:
        print(format_issues(spec.issues, path.name, {}, 0))
        return 2
    rep = analyse(spec, top)
    print(format_report(rep, quiet))
    return 1 if rep.notes() else 0


if __name__ == "__main__":
    sys.exit(main())
