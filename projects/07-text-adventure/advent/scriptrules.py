"""Rule-block parser for the Advent scripting language (task 11.5).

A script file is a sequence of rule blocks::

    on take lamp:
        say "You lift the lamp."

``parse_script`` returns a tuple of :class:`Rule` objects. The statement bodies come from
``scriptstmt.StmtParser.block``.
"""
from __future__ import annotations

from dataclasses import dataclass

from .script_spec import EVENTS, VERB_EVENTS
from .scriptexpr import ParseError
from .scriptlexer import tokenize
from .scriptstmt import Stmt, StmtParser, dump


@dataclass(frozen=True)
class Rule:
    event: str
    noun: str | None
    body: tuple[Stmt, ...]
    line: int = 0

    def matches(self, event: str, noun: str | None = None) -> bool:
        """True if this rule fires for ``event`` on ``noun`` (a rule without a noun fires on any)."""
        return self.event == event and (self.noun is None or self.noun == noun)


class RuleParser(StmtParser):
    def rule(self) -> Rule:
        t = self.cur
        if not (t.kind == "KW" and t.value == "on"):
            raise self._err(f"expected 'on' to start a rule, got {t.value!r}")
        self.pos += 1
        ev = self.cur
        if ev.kind not in ("KW", "IDENT") or str(ev.value) not in EVENTS:
            raise self._err(f"unknown event {ev.value!r} (expected one of {', '.join(EVENTS)})")
        self.pos += 1
        noun = None
        if str(ev.value) in VERB_EVENTS and self.cur.kind in ("KW", "IDENT"):
            noun = str(self.cur.value)  # the verb, e.g. 'instead take'; keywords like 'give' allowed
            self.pos += 1
            if self.cur.kind == "IDENT":
                noun += " " + str(self.cur.value)  # optional item: 'instead take lamp'
                self.pos += 1
        elif self.cur.kind == "IDENT":
            noun = str(self.cur.value)
            self.pos += 1
        if self.cur.kind != "COLON":
            raise self._err("expected ':' after rule header")
        self.pos += 1
        return Rule(str(ev.value), noun, self.block(), t.line)


def parse_script(source: str) -> tuple[Rule, ...]:
    """Parse a whole script into its rule blocks (blank/comment-only input gives no rules)."""
    p = RuleParser(tokenize(source))
    rules: list[Rule] = []
    while p.cur.kind == "NEWLINE":
        p.pos += 1
    while p.cur.kind != "EOF":
        rules.append(p.rule())
        while p.cur.kind == "NEWLINE":
            p.pos += 1
    return tuple(rules)


def rules_for(rules: tuple[Rule, ...], event: str, noun: str | None = None) -> list[Rule]:
    """All rules that fire for an event, in source order."""
    return [r for r in rules if r.matches(event, noun)]


def dump_rules(rules: tuple[Rule, ...]) -> str:
    out = []
    for r in rules:
        out.append(f"on {r.event}" + (f" {r.noun}" if r.noun else ""))
        out.append(dump(r.body, 1))
    return "\n".join(out)
