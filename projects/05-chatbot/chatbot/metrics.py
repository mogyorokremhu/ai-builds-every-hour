"""Logging and metrics: an event-bus listener that counts commands and writes a structured log."""
from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass
from typing import Any, Callable

LEVELS = {"DEBUG": 10, "INFO": 20, "WARNING": 30, "ERROR": 40}


@dataclass(frozen=True)
class LogRecord:
    """One structured log line."""

    seq: int
    time: float
    level: str
    event: str
    fields: dict[str, Any]

    def render(self) -> str:
        extra = " ".join(f"{k}={v}" for k, v in sorted(self.fields.items()))
        return f"[{self.time:10.2f}] {self.level:<7} {self.event} {extra}".rstrip()

    def to_json(self) -> str:
        return json.dumps({"seq": self.seq, "time": self.time, "level": self.level,
                           "event": self.event, **self.fields}, sort_keys=True)


class Logger:
    """Level-filtered logger keeping a bounded buffer and optionally forwarding to a sink."""

    def __init__(self, level: str = "INFO", capacity: int = 1000,
                 clock: Callable[[], float] = lambda: 0.0,
                 sink: Callable[[str], None] | None = None) -> None:
        if level not in LEVELS:
            raise ValueError(f"unknown level {level!r}")
        self.level = level
        self.capacity = capacity
        self._clock = clock
        self._sink = sink
        self._seq = 0
        self.records: list[LogRecord] = []

    def log(self, level: str, event: str, **fields: Any) -> LogRecord | None:
        if LEVELS[level] < LEVELS[self.level]:
            return None
        self._seq += 1
        rec = LogRecord(self._seq, self._clock(), level, event, fields)
        self.records.append(rec)
        if len(self.records) > self.capacity:
            del self.records[0]
        if self._sink:
            self._sink(rec.render())
        return rec

    def debug(self, event: str, **f: Any) -> LogRecord | None: return self.log("DEBUG", event, **f)
    def info(self, event: str, **f: Any) -> LogRecord | None: return self.log("INFO", event, **f)
    def warning(self, event: str, **f: Any) -> LogRecord | None: return self.log("WARNING", event, **f)
    def error(self, event: str, **f: Any) -> LogRecord | None: return self.log("ERROR", event, **f)

    def dump_jsonl(self) -> str:
        return "".join(r.to_json() + "\n" for r in self.records)


class Metrics:
    """Counters for commands, errors, denials and unknown commands, fed by bot events."""

    def __init__(self, logger: Logger | None = None) -> None:
        self.logger = logger or Logger()
        self.commands: Counter[str] = Counter()
        self.errors: Counter[str] = Counter()
        self.denied: Counter[str] = Counter()
        self.unknown: Counter[str] = Counter()
        self.messages = 0
        self.users: Counter[int] = Counter()
        self._handlers = {"message": self._on_message, "command": self._on_command,
                          "command_error": self._on_error, "command_denied": self._on_denied,
                          "command_unknown": self._on_unknown}

    def attach(self, bot: Any) -> "Metrics":
        for name, fn in self._handlers.items():
            bot.events.on(name, fn)
        return self

    def detach(self, bot: Any) -> None:
        for name, fn in self._handlers.items():
            bot.events.off(name, fn)

    def _on_message(self, message: Any) -> None:
        self.messages += 1
        self.logger.debug("message", user=message.author.id, chars=len(message.content))

    def _on_command(self, ctx: Any, cmd: Any) -> None:
        self.commands[cmd.name] += 1
        self.users[ctx.message.author.id] += 1
        self.logger.info("command", name=cmd.name, user=ctx.message.author.id)

    def _on_error(self, ctx: Any, exc: BaseException) -> None:
        self.errors[type(exc).__name__] += 1
        self.logger.error("command_error", error=type(exc).__name__, user=ctx.message.author.id)

    def _on_denied(self, ctx: Any, entry: Any) -> None:
        self.denied[entry.command] += 1
        self.logger.warning("command_denied", name=entry.command, user=entry.user_id)

    def _on_unknown(self, ctx: Any, name: str) -> None:
        self.unknown[name] += 1
        self.logger.debug("command_unknown", name=name)

    def snapshot(self) -> dict[str, Any]:
        return {"messages": self.messages, "commands_total": sum(self.commands.values()),
                "commands": dict(sorted(self.commands.items())),
                "errors": dict(sorted(self.errors.items())),
                "denied": dict(sorted(self.denied.items())),
                "unknown": dict(sorted(self.unknown.items())),
                "unique_users": len(self.users)}

    def top(self, n: int = 3) -> list[tuple[str, int]]:
        return sorted(self.commands.items(), key=lambda kv: (-kv[1], kv[0]))[:n]

    def render(self) -> str:
        s = self.snapshot()
        lines = [f"messages seen: {s['messages']}", f"commands run: {s['commands_total']}",
                 f"unique users: {s['unique_users']}"]
        lines += [f"  {n}: {c}" for n, c in self.top(10)]
        if s["errors"]:
            lines.append("errors: " + ", ".join(f"{k}×{v}" for k, v in s["errors"].items()))
        if s["denied"]:
            lines.append("denied: " + ", ".join(f"{k}×{v}" for k, v in s["denied"].items()))
        if s["unknown"]:
            lines.append("unknown: " + ", ".join(f"{k}×{v}" for k, v in s["unknown"].items()))
        return "\n".join(lines)
