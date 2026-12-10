"""Cron-like recurring jobs: a 5-field expression parser and a scheduler on top of TimerWheel.

Fields: minute hour day-of-month month day-of-week. Times are UTC epoch seconds.
Supports ``*``, lists (``1,5``), ranges (``1-5``), steps (``*/15``, ``10-30/5``),
month/day names (``jan``, ``mon``) and the aliases ``@hourly``, ``@daily``, ``@weekly``.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any, Callable

from .timers import Timer, TimerWheel

MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
DAYS = ["sun", "mon", "tue", "wed", "thu", "fri", "sat"]
ALIASES = {"@hourly": "0 * * * *", "@daily": "0 0 * * *", "@weekly": "0 0 * * 0",
           "@monthly": "0 0 1 * *"}


class CronError(ValueError):
    """Raised for malformed cron expressions."""


def _value(tok: str, names: list[str], offset: int) -> int:
    if tok.isdigit():
        return int(tok)
    if tok.lower() in names:
        return names.index(tok.lower()) + offset
    raise CronError(f"bad value {tok!r}")


def _parse_field(text: str, lo: int, hi: int, names: list[str] | None = None,
                 offset: int = 0) -> frozenset[int]:
    out: set[int] = set()
    for part in text.split(","):
        if not part:
            raise CronError("empty list item")
        rng, _, step_s = part.partition("/")
        step = 1
        if step_s:
            if not step_s.isdigit() or int(step_s) == 0:
                raise CronError(f"bad step {step_s!r}")
            step = int(step_s)
        if rng == "*":
            a, b = lo, hi
        elif "-" in rng:
            x, _, y = rng.partition("-")
            a, b = _value(x, names or [], offset), _value(y, names or [], offset)
        else:
            a = _value(rng, names or [], offset)
            b = hi if step_s else a
        if a > b or a < lo or b > hi:
            raise CronError(f"{part!r} out of range {lo}-{hi}")
        out.update(range(a, b + 1, step))
    return frozenset(out)


class CronExpr:
    """A parsed cron expression."""

    def __init__(self, text: str) -> None:
        self.text = text.strip()
        expr = ALIASES.get(self.text, self.text)
        fields = expr.split()
        if len(fields) != 5:
            raise CronError(f"expected 5 fields, got {len(fields)}")
        self.minutes = _parse_field(fields[0], 0, 59)
        self.hours = _parse_field(fields[1], 0, 23)
        self.days = _parse_field(fields[2], 1, 31)
        self.months = _parse_field(fields[3], 1, 12, MONTHS, 1)
        dow = _parse_field(fields[4], 0, 7, DAYS, 0)
        self.weekdays = frozenset(d % 7 for d in dow)
        self._dom_star = fields[2].startswith("*")
        self._dow_star = fields[4].startswith("*")

    def _day_ok(self, dt: datetime) -> bool:
        dom = dt.day in self.days
        dow = (dt.weekday() + 1) % 7 in self.weekdays
        if self._dom_star or self._dow_star:
            return dom and dow
        return dom or dow  # classic cron: both restricted means either matches

    def matches(self, when: float) -> bool:
        dt = datetime.fromtimestamp(when, timezone.utc)
        return (dt.minute in self.minutes and dt.hour in self.hours
                and dt.month in self.months and self._day_ok(dt))

    def next_after(self, when: float) -> float:
        """First matching minute strictly after ``when`` (searches up to ~5 years)."""
        dt = datetime.fromtimestamp(when, timezone.utc).replace(second=0, microsecond=0)
        dt += timedelta(minutes=1)
        limit = dt + timedelta(days=366 * 5)
        while dt < limit:
            if dt.month not in self.months:
                dt = (dt.replace(day=1, hour=0, minute=0) + timedelta(days=32)).replace(day=1)
            elif not self._day_ok(dt):
                dt = dt.replace(hour=0, minute=0) + timedelta(days=1)
            elif dt.hour not in self.hours:
                dt = dt.replace(minute=0) + timedelta(hours=1)
            elif dt.minute not in self.minutes:
                dt += timedelta(minutes=1)
            else:
                return dt.timestamp()
        raise CronError(f"{self.text!r} never matches")


class CronJob:
    """A registered recurring job."""

    def __init__(self, name: str, expr: CronExpr, callback: Callable[..., Any],
                 args: tuple = ()) -> None:
        self.name, self.expr, self.callback, self.args = name, expr, callback, args
        self.runs = 0
        self.timer: Timer | None = None
        self.stopped = False


class CronScheduler:
    """Reschedules each job on a :class:`TimerWheel` after every run."""

    def __init__(self, wheel: TimerWheel) -> None:
        self.wheel = wheel
        self.jobs: dict[str, CronJob] = {}

    def add(self, name: str, expression: str, callback: Callable[..., Any], *args: Any) -> CronJob:
        if name in self.jobs:
            raise KeyError(f"job {name!r} already exists")
        job = CronJob(name, CronExpr(expression), callback, args)
        self.jobs[name] = job
        self._arm(job)
        return job

    def remove(self, name: str) -> bool:
        job = self.jobs.pop(name, None)
        if job is None:
            return False
        job.stopped = True
        if job.timer:
            job.timer.cancel()
        return True

    def _arm(self, job: CronJob) -> None:
        when = job.expr.next_after(self.wheel.clock.now())
        job.timer = self.wheel.call_at(when, self._fire, job, name=f"cron:{job.name}")

    def _fire(self, job: CronJob) -> None:
        if job.stopped:
            return
        job.runs += 1
        try:
            job.callback(*job.args)
        finally:
            if not job.stopped:
                self._arm(job)

    def next_runs(self) -> list[tuple[str, float]]:
        return sorted(((j.name, j.timer.due) for j in self.jobs.values() if j.timer),
                      key=lambda x: x[1])
