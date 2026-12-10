"""Reminder command plugin: ``!remind <duration> <text>``, ``!reminders``, ``!unremind <id>``.

Reminders fire on a :class:`TimerWheel`, so with a ``VirtualClock`` they are fully testable.
"""
from dataclasses import dataclass

from .converters import to_duration
from .plugins import Plugin, command
from .gateway import OutgoingMessage
from .timers import Timer, TimerWheel

MAX_PER_USER = 10
MAX_DELAY = 30 * 86400


@dataclass
class Reminder:
    id: int
    user_id: int
    user_mention: str
    channel_id: int
    text: str
    due: float
    timer: Timer | None = None


def fmt_duration(seconds: float) -> str:
    """Render seconds as ``1h 30m 5s`` (``0s`` for zero)."""
    s = int(round(seconds))
    parts = []
    for unit, size in (("d", 86400), ("h", 3600), ("m", 60), ("s", 1)):
        n, s = divmod(s, size)
        if n:
            parts.append(f"{n}{unit}")
    return " ".join(parts) or "0s"


class ReminderPlugin(Plugin):
    """Per-user reminders delivered to the channel they were set in."""

    name = "reminders"
    description = "Set reminders that ping you later."

    def __init__(self, timers: TimerWheel | None = None) -> None:
        super().__init__()
        self.timers = timers
        self.reminders: dict[int, Reminder] = {}
        self._next_id = 1

    def on_load(self, bot) -> None:
        if self.timers is None:
            raise RuntimeError("ReminderPlugin needs a TimerWheel: load ReminderPlugin(timers)")

    def on_unload(self, bot) -> None:
        for r in self.reminders.values():
            if r.timer:
                r.timer.cancel()
        self.reminders.clear()

    def add(self, user, channel_id: int, delay: float, text: str) -> Reminder:
        """Schedule a reminder directly (used by the command and by persistence later)."""
        r = Reminder(self._next_id, user.id, user.mention, channel_id, text,
                     self.timers.clock.now() + delay)
        self._next_id += 1
        r.timer = self.timers.call_at(r.due, self._fire, r.id, name=f"reminder:{r.id}")
        self.reminders[r.id] = r
        return r

    def _fire(self, rid: int) -> None:
        r = self.reminders.pop(rid, None)
        if r is None:
            return
        self.bot.gateway.send(OutgoingMessage(r.channel_id, f"⏰ {r.user_mention} reminder: {r.text}"))

    def for_user(self, user_id: int) -> list[Reminder]:
        return sorted((r for r in self.reminders.values() if r.user_id == user_id),
                      key=lambda r: (r.due, r.id))

    @command("remind", aliases=("remindme",), description="Remind me: !remind 1h30m take out the bread")
    def remind(self, ctx, when: str, *text: str) -> str:
        delay = to_duration(when)
        if delay <= 0:
            return "❌ Duration must be greater than zero."
        if delay > MAX_DELAY:
            return "❌ Reminders can be at most 30d away."
        if not text:
            return "❌ Tell me what to remind you about."
        if len(self.for_user(ctx.author.id)) >= MAX_PER_USER:
            return f"❌ You already have {MAX_PER_USER} pending reminders."
        r = self.add(ctx.author, ctx.channel.id, delay, " ".join(text))
        return f"✅ Reminder #{r.id} set for {fmt_duration(delay)} from now."

    @command("reminders", description="List your pending reminders.")
    def list_reminders(self, ctx) -> str:
        mine = self.for_user(ctx.author.id)
        if not mine:
            return "You have no pending reminders."
        now = self.timers.clock.now()
        return "\n".join(f"#{r.id} in {fmt_duration(max(0, r.due - now))}: {r.text}" for r in mine)

    @command("unremind", aliases=("forget",), description="Cancel one of your reminders by id.")
    def unremind(self, ctx, rid: int) -> str:
        r = self.reminders.get(rid)
        if r is None or r.user_id != ctx.author.id:
            return f"❌ No reminder #{rid} of yours."
        if r.timer:
            r.timer.cancel()
        del self.reminders[rid]
        return f"🗑️ Reminder #{rid} cancelled."
