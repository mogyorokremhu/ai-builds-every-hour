"""Dice and polls plugin: ``!roll NdM+K``, ``!poll``, ``!vote``, ``!pollresults``, ``!endpoll``."""
import random
import re
from dataclasses import dataclass, field

from .plugins import Plugin, command

MAX_DICE = 100
MAX_SIDES = 1000
MAX_OPTIONS = 9
_DICE_RE = re.compile(r"^(\d*)d(\d+)(?:([+-])(\d+))?$", re.IGNORECASE)


class DiceError(ValueError):
    """Raised for malformed or out-of-range dice expressions."""


def parse_dice(expr: str) -> tuple[int, int, int]:
    """Parse ``2d6+3`` into ``(count, sides, modifier)``."""
    m = _DICE_RE.match(expr.strip().replace(" ", ""))
    if not m:
        raise DiceError(f"`{expr}` is not a dice expression (try 2d6+3)")
    count = int(m.group(1) or 1)
    sides = int(m.group(2))
    mod = int(m.group(4) or 0) * (-1 if m.group(3) == "-" else 1)
    if not 1 <= count <= MAX_DICE:
        raise DiceError(f"roll between 1 and {MAX_DICE} dice")
    if not 2 <= sides <= MAX_SIDES:
        raise DiceError(f"dice need 2 to {MAX_SIDES} sides")
    return count, sides, mod


def roll_dice(expr: str, rng: random.Random) -> tuple[list[int], int, int]:
    """Return ``(rolls, modifier, total)`` for ``expr``."""
    count, sides, mod = parse_dice(expr)
    rolls = [rng.randint(1, sides) for _ in range(count)]
    return rolls, mod, sum(rolls) + mod


@dataclass
class Poll:
    id: int
    channel_id: int
    author_id: int
    question: str
    options: list[str]
    votes: dict[int, int] = field(default_factory=dict)  # user id -> option index
    open: bool = True

    def tally(self) -> list[int]:
        counts = [0] * len(self.options)
        for idx in self.votes.values():
            counts[idx] += 1
        return counts

    def render(self) -> str:
        counts, total = self.tally(), len(self.votes)
        lines = [f"📊 Poll #{self.id}{'' if self.open else ' (closed)'}: {self.question}"]
        for i, (opt, n) in enumerate(zip(self.options, counts), 1):
            pct = round(100 * n / total) if total else 0
            lines.append(f"{i}. {opt} — {'█' * (pct // 10)}{'░' * (10 - pct // 10)} {n} ({pct}%)")
        return "\n".join(lines)


class DicePollPlugin(Plugin):
    """Dice rolling plus one-vote-per-user channel polls."""

    name = "dicepolls"
    description = "Roll dice and run quick polls."

    def __init__(self, seed: int | None = None) -> None:
        super().__init__()
        self.rng = random.Random(seed)
        self.polls: dict[int, Poll] = {}
        self._next_id = 1

    @command("roll", aliases=("dice",), description="Roll dice, e.g. !roll 2d6+3.")
    def roll(self, ctx, expr: str = "1d6") -> str:
        try:
            rolls, mod, total = roll_dice(expr, self.rng)
        except DiceError as e:
            return f"❌ {e}"
        shown = ", ".join(map(str, rolls[:20])) + ("…" if len(rolls) > 20 else "")
        extra = f" {'+' if mod >= 0 else '-'} {abs(mod)}" if mod else ""
        return f"🎲 {ctx.author.mention} rolled [{shown}]{extra} = **{total}**"

    @command("poll", description="Start a poll: !poll Question | opt1 | opt2 ...")
    def poll(self, ctx, *text: str) -> str:
        parts = [p.strip() for p in " ".join(text).split("|")]
        if len(parts) < 3 or not all(parts):
            return "❌ Usage: !poll Question | option 1 | option 2 [| ...]"
        if len(parts) - 1 > MAX_OPTIONS:
            return f"❌ At most {MAX_OPTIONS} options."
        p = Poll(self._next_id, ctx.channel.id, ctx.author.id, parts[0], parts[1:])
        self.polls[p.id] = p
        self._next_id += 1
        return p.render() + f"\nVote with !vote {p.id} <number>"

    def _open_poll(self, pid: int) -> Poll | str:
        p = self.polls.get(pid)
        return p if p else f"❌ No poll #{pid}."

    @command("vote", description="Vote (or change your vote): !vote <poll> <option>.")
    def vote(self, ctx, poll_id: int, option: int) -> str:
        p = self._open_poll(poll_id)
        if isinstance(p, str):
            return p
        if not p.open:
            return f"❌ Poll #{p.id} is closed."
        if not 1 <= option <= len(p.options):
            return f"❌ Pick an option from 1 to {len(p.options)}."
        changed = ctx.author.id in p.votes
        p.votes[ctx.author.id] = option - 1
        return f"✅ {'Changed vote to' if changed else 'Voted for'} {p.options[option - 1]}."

    @command("pollresults", aliases=("results",), description="Show a poll's current tally.")
    def results(self, ctx, poll_id: int) -> str:
        p = self._open_poll(poll_id)
        return p if isinstance(p, str) else p.render()

    @command("endpoll", description="Close a poll (author only).")
    def endpoll(self, ctx, poll_id: int) -> str:
        p = self._open_poll(poll_id)
        if isinstance(p, str):
            return p
        if p.author_id != ctx.author.id:
            return "❌ Only the poll's author can close it."
        p.open = False
        return p.render()
