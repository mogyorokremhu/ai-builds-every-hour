"""Parser for `.adv` world files (task 10.3).

`parse_world(text)` turns lexer tokens into typed spec records (`WorldSpec`) and
collects every problem as a `ParseIssue` with its line number. `build_world(spec)`
then creates the engine objects (`World`, `Room`, `Item`, `Actor`). Multi-line
`key: |` blocks are joined with newlines here; prose keys are reflowed by `advtext.reflow` (task 10.4).
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .actors import Actor, add_actor
from .advformat import (BOOL_KEYS, INT_KEYS, LIST_KEYS, SECTIONS, LineKind, key_allowed,
                        parse_bool, parse_list)
from .advlexer import Token, group_sections, lex_errors, tokenize
from .advtext import PROSE_KEYS, reflow
from .items import Item
from .model import Direction, Room
from .world import World


@dataclass(frozen=True)
class ParseIssue:
    line: int
    message: str
    source: str = ""      # file the issue came from (set when merging @include files)


@dataclass
class ExitSpec:
    direction: Direction
    target: str
    text: str = ""
    options: dict[str, str] = field(default_factory=dict)
    line: int = 0


@dataclass
class SectionSpec:
    kind: str                     # world / room / item / actor
    id: str
    line: int
    props: dict[str, object] = field(default_factory=dict)
    prop_lines: dict[str, int] = field(default_factory=dict)
    exits: list[ExitSpec] = field(default_factory=list)


@dataclass
class WorldSpec:
    world: SectionSpec | None = None
    rooms: list[SectionSpec] = field(default_factory=list)
    items: list[SectionSpec] = field(default_factory=list)
    actors: list[SectionSpec] = field(default_factory=list)
    issues: list[ParseIssue] = field(default_factory=list)
    #: (line, path) of each `@include`; resolved by `advinclude.load_file`
    includes: list[tuple[int, str]] = field(default_factory=list)

    def sections(self) -> list[SectionSpec]:
        return self.rooms + self.items + self.actors

    def ids(self) -> set[str]:
        return {s.id for s in self.sections()}


def parse_exit(value: str, direction: Direction, line: int) -> ExitSpec:
    """`target | text | door=x` -> ExitSpec (text is the first non-option field)."""
    parts = [p.strip() for p in value.split("|")]
    spec = ExitSpec(direction, parts[0], line=line)
    for extra in parts[1:]:
        key, eq, val = extra.partition("=")
        if eq and key.strip().isalpha() and " " not in key.strip():
            spec.options[key.strip()] = val.strip()
        elif extra:
            spec.text = extra
    return spec


def _block_text(toks: list[Token], start: int) -> tuple[str, int]:
    """Join continuation tokens after toks[start]; return (text, next index)."""
    i = start + 1
    lines: list[str] = []
    while i < len(toks) and toks[i].kind is LineKind.CONTINUATION:
        lines.append(toks[i].value)
        i += 1
    return "\n".join(lines).strip("\n"), i


def _convert(key: str, value: str) -> object:
    if key in BOOL_KEYS:
        return parse_bool(value)
    if key in INT_KEYS:
        return int(value)
    if key in LIST_KEYS:
        return parse_list(value)
    return value


def _parse_run(run: list[Token], spec: WorldSpec) -> None:
    head = run[0]
    if head.kind is LineKind.INCLUDE:
        spec.includes.append((head.line, head.key))
        return
    if head.kind is not LineKind.HEADER:
        spec.issues.append(ParseIssue(head.line, "property outside a section"))
        return
    sec = SectionSpec(head.key, head.value, head.line)
    i = 1
    while i < len(run):
        tok = run[i]
        if tok.kind is LineKind.INVALID:      # already reported by the lexer
            i += 1
            continue
        if tok.kind is LineKind.CONTINUATION:  # stray, reported by the lexer
            i += 1
            continue
        key, value, nxt = tok.key, tok.value, i + 1
        if value == "|":
            value, nxt = _block_text(run, i)
            if key in PROSE_KEYS:
                value = reflow(value)
        i = nxt
        if not key_allowed(sec.kind, key):
            spec.issues.append(ParseIssue(tok.line, f"unknown property '{key}' in @{sec.kind}"))
            continue
        if key.startswith("exit."):
            try:
                d = Direction.parse(key[5:])
            except ValueError:
                spec.issues.append(ParseIssue(tok.line, f"bad exit direction '{key[5:]}'"))
                continue
            sec.exits.append(parse_exit(value, d, tok.line))
            continue
        if key in sec.props:
            spec.issues.append(ParseIssue(tok.line, f"duplicate property '{key}'"))
            continue
        try:
            sec.props[key] = _convert(key, value)
        except ValueError:
            spec.issues.append(ParseIssue(tok.line, f"bad value for '{key}': {value!r}"))
            continue
        sec.prop_lines[key] = tok.line
    if sec.kind == "world":
        if spec.world is not None:
            spec.issues.append(ParseIssue(head.line, "second @world section"))
        else:
            spec.world = sec
        return
    if sec.id in spec.ids():
        spec.issues.append(ParseIssue(head.line, f"duplicate id '{sec.id}'"))
        return
    {"room": spec.rooms, "item": spec.items, "actor": spec.actors}[sec.kind].append(sec)


def parse_world(text: str) -> WorldSpec:
    """Parse `.adv` source into a WorldSpec; problems land in `spec.issues` (sorted by line)."""
    toks = tokenize(text)
    spec = WorldSpec()
    for line, msg in lex_errors(toks):
        spec.issues.append(ParseIssue(line, msg))
    for run in group_sections(toks):
        _parse_run(run, spec)
    spec.issues.sort(key=lambda p: p.line)
    return spec


@dataclass
class BuiltWorld:
    world: World
    title: str = ""
    start: str = ""
    author: str = ""
    intro: str = ""
    #: item/actor id -> id of an item (container) or actor (carrier) it starts inside
    pending_locations: dict[str, str] = field(default_factory=dict)


def build_world(spec: WorldSpec) -> BuiltWorld:
    """Create engine objects from a spec. Raises ValueError listing missing required data."""
    problems: list[str] = []
    world = World()
    meta = spec.world.props if spec.world else {}
    for sec in spec.rooms:
        if "name" not in sec.props:
            problems.append(f"{sec.line}: room '{sec.id}' has no name")
            continue
        room = Room(sec.id, str(sec.props["name"]), str(sec.props.get("description", "")))
        world.add_room(room)
    for sec in spec.rooms:
        room = world.rooms.get(sec.id)
        for ex in sec.exits if room else []:
            if ex.target not in world.rooms:
                problems.append(f"{ex.line}: exit to unknown room '{ex.target}'")
                continue
            room.add_exit(ex.direction, ex.target, ex.text, ex.options.get("door"))
    built = BuiltWorld(world, str(meta.get("title", "")), str(meta.get("start", "")),
                       str(meta.get("author", "")), str(meta.get("intro", "")))
    if built.start and built.start not in world.rooms:
        problems.append(f"start room '{built.start}' does not exist")
    ids = spec.ids()
    for sec in spec.items:
        p = sec.props
        if "name" not in p:
            problems.append(f"{sec.line}: item '{sec.id}' has no name")
            continue
        item = Item(sec.id, str(p["name"]), str(p.get("description", "")),
                    tuple(p.get("aliases", ())), bool(p.get("portable", True)),
                    int(p.get("weight", 1)))
        loc = p.get("location")
        if loc is not None and str(loc) not in ids:
            problems.append(f"{sec.prop_lines['location']}: unknown location '{loc}'")
            loc = None
        in_room = loc if loc in world.rooms else None
        world.add_item(item, in_room)
        if loc is not None and in_room is None:
            built.pending_locations[sec.id] = str(loc)
    for sec in spec.actors:
        p = sec.props
        if "name" not in p:
            problems.append(f"{sec.line}: actor '{sec.id}' has no name")
            continue
        loc = p.get("location")
        if loc is not None and loc not in world.rooms:
            problems.append(f"{sec.prop_lines['location']}: unknown room '{loc}'")
            loc = None
        add_actor(world, Actor(sec.id, str(p["name"]), str(p.get("description", "")),
                               tuple(p.get("aliases", ())), str(p.get("greeting", ""))),
                  str(loc) if loc else None)
    if problems:
        raise ValueError("; ".join(problems))
    return built


def load_text(text: str) -> BuiltWorld:
    """Parse and build in one go; raises ValueError with all issues if anything is wrong."""
    spec = parse_world(text)
    if spec.issues:
        raise ValueError("; ".join(f"{i.line}: {i.message}" for i in spec.issues))
    return build_world(spec)
