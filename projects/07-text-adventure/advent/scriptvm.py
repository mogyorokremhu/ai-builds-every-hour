"""Interpreter core and variable store for the Advent scripting language (task 12.1).

``Interpreter`` evaluates the AST from ``scriptexpr``/``scriptstmt`` against a ``VarStore``.
World access (``has``, ``at``, ``flag``, ``random``, ``move``) goes through a ``Host`` object so the
core stays independent of the game; ``Host`` here is a simple in-memory stand-in (task 12.2 wires
the real game in).
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .scriptexpr import Binary, Bool, Call, Expr, Num, Str, Unary, Var
from .scriptstmt import End, Give, If, Inc, Move, Say, Score, Set, Stmt

Value = int | str | bool


class ScriptRuntimeError(Exception):
    """Raised for run-time faults such as dividing by zero or comparing a string to a number."""


class ScriptLimitError(ScriptRuntimeError):
    """Raised when a script exceeds a sandbox limit (steps, output, string size, nesting)."""


@dataclass(frozen=True)
class Limits:
    """Sandbox limits applied to every ``Interpreter.run`` call (task 12.5)."""
    max_steps: int = 10_000
    max_output_lines: int = 200
    max_string_len: int = 2_000
    max_depth: int = 32
    max_vars: int = 500


class VarStore:
    """Global script variables; unset names read as 0 (see SCRIPTING.md)."""

    def __init__(self, initial: dict[str, Value] | None = None) -> None:
        self._vars: dict[str, Value] = dict(initial or {})

    def get(self, name: str) -> Value:
        return self._vars.get(name, 0)

    def set(self, name: str, value: Value) -> None:
        self._vars[name] = value

    def snapshot(self) -> dict[str, Value]:
        return dict(self._vars)

    def restore(self, data: dict[str, Value]) -> None:
        self._vars = dict(data)

    def __contains__(self, name: str) -> bool:
        return name in self._vars


@dataclass
class Host:
    """Minimal in-memory world used for tests and as the default; the game supplies its own."""
    inventory: set[str] = field(default_factory=set)
    room: str = ""
    items_at: dict[str, str] = field(default_factory=dict)
    flags: set[str] = field(default_factory=set)
    score: int = 0

    def has(self, item: str) -> bool:
        return item in self.inventory

    def at(self, room: str) -> bool:
        return self.room == room

    def flag(self, name: str) -> bool:
        return name in self.flags

    def random(self, n: int) -> int:
        return 0 if n <= 1 else 1  # deterministic stand-in

    def move(self, item: str, room: str) -> None:
        self.inventory.discard(item)
        self.items_at[item] = room

    def give(self, item: str) -> None:
        self.inventory.add(item)
        self.items_at.pop(item, None)

    def add_score(self, points: int) -> None:
        self.score += points


@dataclass
class Outcome:
    """What running a block produced."""
    output: list[str] = field(default_factory=list)
    ended: str | None = None  # "win", "lose" or None


class _Stop(Exception):
    pass


class Interpreter:
    def __init__(self, store: VarStore | None = None, host: Host | None = None,
                 limits: Limits | None = None) -> None:
        self.store = store if store is not None else VarStore()
        self.host = host if host is not None else Host()
        self.limits = limits if limits is not None else Limits()
        self.steps = 0
        self._depth = 0

    def _tick(self) -> None:
        self.steps += 1
        if self.steps > self.limits.max_steps:
            raise ScriptLimitError(f"script exceeded {self.limits.max_steps} steps")

    def _check_value(self, v: Value) -> Value:
        if isinstance(v, str) and len(v) > self.limits.max_string_len:
            raise ScriptLimitError(f"string longer than {self.limits.max_string_len} characters")
        return v

    def _assign(self, name: str, value: Value) -> None:
        if name not in self.store and len(self.store.snapshot()) >= self.limits.max_vars:
            raise ScriptLimitError(f"more than {self.limits.max_vars} variables")
        self.store.set(name, self._check_value(value))

    # ---- expressions ----
    def eval(self, e: Expr) -> Value:
        self._tick()
        return self._check_value(self._eval(e))

    def _eval(self, e: Expr) -> Value:
        if isinstance(e, (Num, Str, Bool)):
            return e.value
        if isinstance(e, Var):
            return self.store.get(e.name)
        if isinstance(e, Unary):
            v = self.eval(e.operand)
            if e.op == "not":
                return not self._truth(v)
            if e.op == "-":
                return -self._num(v, "-")
            raise ScriptRuntimeError(f"unknown unary operator {e.op!r}")
        if isinstance(e, Binary):
            return self._binary(e)
        if isinstance(e, Call):
            return self._call(e)
        raise ScriptRuntimeError(f"cannot evaluate {e!r}")

    @staticmethod
    def _truth(v: Value) -> bool:
        return bool(v)

    @staticmethod
    def _num(v: Value, op: str) -> int:
        if isinstance(v, str):
            raise ScriptRuntimeError(f"operator {op!r} needs numbers, got a string")
        return int(v)

    def _binary(self, e: Binary) -> Value:
        op = e.op
        if op == "and":
            return self._truth(self.eval(e.left)) and self._truth(self.eval(e.right))
        if op == "or":
            return self._truth(self.eval(e.left)) or self._truth(self.eval(e.right))
        a, b = self.eval(e.left), self.eval(e.right)
        if op == "+" and (isinstance(a, str) or isinstance(b, str)):
            return f"{self._text(a)}{self._text(b)}"
        if op in ("==", "!="):
            same = (isinstance(a, str) == isinstance(b, str)) and a == b
            return same if op == "==" else not same
        if op in ("<", "<=", ">", ">="):
            if isinstance(a, str) != isinstance(b, str):
                raise ScriptRuntimeError(f"cannot compare a string with a number using {op!r}")
            return {"<": a < b, "<=": a <= b, ">": a > b, ">=": a >= b}[op]  # type: ignore[operator]
        x, y = self._num(a, op), self._num(b, op)
        if op == "+":
            return x + y
        if op == "-":
            return x - y
        if op == "*":
            return x * y
        if op in ("/", "%"):
            if y == 0:
                raise ScriptRuntimeError("division by zero")
            return x // y if op == "/" else x % y
        raise ScriptRuntimeError(f"unknown operator {op!r}")

    @staticmethod
    def _text(v: Value) -> str:
        if isinstance(v, bool):
            return "true" if v else "false"
        return str(v)

    def _call(self, e: Call) -> Value:
        name = e.name
        # Item/room/flag names are bare identifiers, not variables.
        if name in ("has", "at", "flag") and isinstance(e.arg, Var):
            arg: Value = e.arg.name
        else:
            arg = self.eval(e.arg)
        if name == "random":
            return self.host.random(self._num(arg, "random"))
        fn = {"has": self.host.has, "at": self.host.at, "flag": self.host.flag}.get(name)
        if fn is None:
            raise ScriptRuntimeError(f"unknown builtin {name!r}")
        return fn(str(arg))

    # ---- statements ----
    def run(self, body: tuple[Stmt, ...]) -> Outcome:
        out = Outcome()
        self.steps = 0
        self._depth = 0
        try:
            self._block(body, out)
        except _Stop:
            pass
        return out

    def _block(self, body: tuple[Stmt, ...], out: Outcome) -> None:
        self._depth += 1
        if self._depth > self.limits.max_depth:
            raise ScriptLimitError(f"blocks nested deeper than {self.limits.max_depth}")
        try:
            for s in body:
                self._tick()
                self._stmt(s, out)
        finally:
            self._depth -= 1

    def _stmt(self, s: Stmt, out: Outcome) -> None:
        if isinstance(s, Say):
            if len(out.output) >= self.limits.max_output_lines:
                raise ScriptLimitError(f"more than {self.limits.max_output_lines} output lines")
            out.output.append(self._text(self.eval(s.expr)))
        elif isinstance(s, Set):
            self._assign(s.name, self.eval(s.expr))
        elif isinstance(s, Inc):
            self._assign(s.name, self._num(self.store.get(s.name), "inc") + s.delta)
        elif isinstance(s, Move):
            self.host.move(s.item, s.room)
        elif isinstance(s, Give):
            self.host.give(s.item)
        elif isinstance(s, Score):
            self.host.add_score(self._num(self.eval(s.expr), "score"))
        elif isinstance(s, End):
            out.ended = s.outcome
            raise _Stop
        elif isinstance(s, If):
            branch = s.then if self._truth(self.eval(s.cond)) else s.orelse
            self._block(branch, out)
        else:
            raise ScriptRuntimeError(f"unknown statement {s!r}")


def run_source(source: str, interp: Interpreter | None = None) -> Outcome:
    """Parse and run a flat statement sequence (handy for tests and a future console)."""
    from .scriptstmt import parse_statements
    return (interp or Interpreter()).run(parse_statements(source))
