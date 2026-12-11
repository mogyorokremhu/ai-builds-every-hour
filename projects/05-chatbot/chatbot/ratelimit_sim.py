"""Rate-limit simulation: spam a cooldown-protected command and measure what gets through.

``simulate_spam(rate, per, bucket, ...)`` builds a throwaway bot with one command
(``spam``) guarded by ``CooldownSpec(rate, per, bucket)``, then sends messages from several
users at fixed intervals on the virtual clock. The ``RateLimitReport`` says how many calls
were allowed or blocked and what the longest advertised ``retry_after`` was.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .bot import Bot
from .cooldowns import CooldownSpec
from .fake_gateway import FakeGateway
from .models import Channel, Message, User


@dataclass
class RateLimitReport:
    """Outcome of one spam simulation."""
    spec: CooldownSpec
    sent: int = 0
    allowed: int = 0
    blocked: int = 0
    max_retry_after: float = 0.0
    allowed_times: list[float] = field(default_factory=list)
    per_user_allowed: dict[str, int] = field(default_factory=dict)

    @property
    def block_ratio(self) -> float:
        return self.blocked / self.sent if self.sent else 0.0

    def summary(self) -> str:
        return (f"{self.spec.rate}/{self.spec.per:g}s per {self.spec.bucket}: sent {self.sent}, "
                f"allowed {self.allowed}, blocked {self.blocked} ({self.block_ratio:.0%}), "
                f"max retry {self.max_retry_after:.1f}s")


def expected_allowed(rate: int, per: float, interval: float, duration: float) -> int:
    """Closed-form count for ONE sender calling every ``interval`` s for ``duration`` s.

    The sliding window admits a call at time t when fewer than ``rate`` earlier admitted
    calls fall in (t - per, t]; computed by direct simulation of the admitted times.
    """
    if interval <= 0:
        raise ValueError("interval must be positive")
    admitted: list[float] = []
    n = int(duration / interval + 1e-9)
    for i in range(n):
        t = (i + 1) * interval
        if len([a for a in admitted if a > t - per]) < rate:
            admitted.append(t)
    return len(admitted)


def simulate_spam(rate: int = 3, per: float = 10.0, bucket: str = "user", users: int = 1,
                  interval: float = 1.0, duration: float = 60.0,
                  same_channel: bool = True) -> RateLimitReport:
    """Send one ``spam`` message per user every ``interval`` seconds for ``duration`` seconds."""
    spec = CooldownSpec(rate, per, bucket)
    gw = FakeGateway()
    bot = Bot(gw)
    bot.cooldowns.set("spam", spec)

    @bot.registry.command("spam")
    def spam(ctx):  # noqa: ANN001
        """Do nothing, quietly."""
        ctx.reply("ok")

    gw.connect()
    pool = [User(7000 + i, f"spammer{i + 1}") for i in range(users)]
    chans = [Channel(800 if same_channel else 800 + i, "spam", guild_id=1) for i in range(users)]
    report = RateLimitReport(spec)
    pre = bot.prefixes.get(1)
    steps = int(duration / interval + 1e-9)
    mid = 1_000_000
    for step in range(steps):
        now = (step + 1) * interval
        gw.clock = now
        for user, chan in zip(pool, chans):
            mid += 1
            before = len(gw.sent)
            ok = bot.handle_message(Message(mid, user, chan, pre + "spam", timestamp=now))
            report.sent += 1
            replies = [m for m in gw.sent[before:]]
            blocked = any("cooldown" in str(getattr(m, "content", m)).lower() for m in replies)
            if blocked:
                report.blocked += 1
                for m in replies:
                    text = str(getattr(m, "content", m))
                    if "try again in" in text:
                        secs = float(text.split("try again in")[1].split("s")[0])
                        report.max_retry_after = max(report.max_retry_after, secs)
            elif ok:
                report.allowed += 1
                report.allowed_times.append(now)
                report.per_user_allowed[user.name] = report.per_user_allowed.get(user.name, 0) + 1
    return report
