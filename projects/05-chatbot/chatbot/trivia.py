"""Trivia plugin: ``!trivia [category]``, ``!answer <text>``, ``!hint``, ``!skip``, ``!triviatop``.

One active question per channel. Answers are matched loosely (case, punctuation and
articles ignored). Scores are kept in any KeyValueStore. Time and randomness are injectable.
"""

import random
import re
from typing import Callable

from .plugins import Plugin, command
from .store import KeyValueStore, MemoryStore

QUESTION_TIMEOUT = 30.0
POINTS = 10
HINT_PENALTY = 4

QUESTIONS: list[tuple[str, str, str, tuple[str, ...]]] = [
    # (category, question, answer, alternative answers)
    ("science", "What is the chemical symbol for gold?", "Au", ()),
    ("science", "Which planet is known as the Red Planet?", "Mars", ()),
    ("science", "How many bones are in the adult human body?", "206", ()),
    ("geography", "What is the capital of Hungary?", "Budapest", ()),
    ("geography", "Which river flows through Vienna?", "Danube", ("the danube", "duna")),
    ("geography", "What is the largest ocean on Earth?", "Pacific", ("pacific ocean",)),
    ("games", "In Minecraft, what mob explodes near players?", "Creeper", ()),
    ("games", "What is the name of the princess in The Legend of Zelda?", "Zelda", ()),
    ("games", "Which company makes the Roblox platform?", "Roblox Corporation", ("roblox",)),
    ("tech", "What does CPU stand for?", "Central Processing Unit", ()),
    ("tech", "Which language is the Roblox scripting language Luau derived from?", "Lua", ()),
    ("tech", "What does HTTP stand for?", "HyperText Transfer Protocol", ("hypertext transfer protocol",)),
]


def normalize(text: str) -> str:
    """Lowercase, strip punctuation and leading articles."""
    t = re.sub(r"[^\w\s]", "", text.lower()).strip()
    t = re.sub(r"^(the|a|an)\s+", "", t)
    return re.sub(r"\s+", " ", t)


def make_hint(answer: str) -> str:
    """Reveal the first letter of each word; mask the rest with underscores."""
    return " ".join(w[0] + "_" * (len(w) - 1) if len(w) > 1 else w for w in answer.split())


class Round:
    """State of one running question."""

    def __init__(self, category: str, question: str, answer: str, alts: tuple[str, ...], started: float) -> None:
        self.category, self.question, self.answer, self.started = category, question, answer, started
        self.accepted = {normalize(answer), *(normalize(a) for a in alts)}
        self.hinted = False

    def check(self, guess: str) -> bool:
        return normalize(guess) in self.accepted


class TriviaPlugin(Plugin):
    """Per-channel trivia with scoring and a leaderboard."""

    name = "trivia"
    description = "Answer trivia questions to earn points."

    def __init__(self, store: KeyValueStore | None = None, clock: Callable[[], float] | None = None,
                 seed: int | None = None, questions=None) -> None:
        super().__init__()
        self.store = store if store is not None else MemoryStore()
        self.clock = clock or (lambda: 0.0)
        self.rng = random.Random(seed)
        self.questions = list(questions or QUESTIONS)
        self.rounds: dict[int, Round] = {}

    def categories(self) -> list[str]:
        return sorted({q[0] for q in self.questions})

    def _active(self, channel_id: int) -> Round | None:
        r = self.rounds.get(channel_id)
        if r and self.clock() - r.started > QUESTION_TIMEOUT:
            del self.rounds[channel_id]  # lazily expire
            return None
        return r

    def score(self, guild: int, user: int) -> int:
        return self.store.get(f"trivia:{guild}:{user}", 0)

    def top(self, guild: int, n: int = 5) -> list[tuple[int, int]]:
        prefix = f"trivia:{guild}:"
        rows = [(int(k.split(":")[2]), self.store.get(k)) for k in self.store.keys(prefix)]
        rows.sort(key=lambda r: (-r[1], r[0]))
        return rows[:n]

    @command("trivia", description="Start a question: !trivia [category].")
    def trivia(self, ctx, category: str = "") -> str:
        if self._active(ctx.channel.id):
            return "❓ A question is already running — use !answer, !hint or !skip."
        pool = [q for q in self.questions if not category or q[0] == category.lower()]
        if not pool:
            return f"❌ Unknown category. Try: {', '.join(self.categories())}"
        cat, q, a, alts = self.rng.choice(pool)
        self.rounds[ctx.channel.id] = Round(cat, q, a, alts, self.clock())
        return f"🧠 **Trivia ({cat})**: {q}\nYou have {int(QUESTION_TIMEOUT)}s — `!answer <text>`"

    @command("answer", aliases=("a",), description="Answer the current question.")
    def answer(self, ctx, *guess: str) -> str:
        r = self._active(ctx.channel.id)
        if not r:
            return "No active question. Start one with !trivia."
        if not guess:
            return "❌ Give an answer: !answer <text>"
        if not r.check(" ".join(guess)):
            return "❌ Not quite — try again!"
        g = ctx.channel.guild_id or 0
        pts = POINTS - (HINT_PENALTY if r.hinted else 0)
        new = self.score(g, ctx.author.id) + pts
        self.store.set(f"trivia:{g}:{ctx.author.id}", new)
        del self.rounds[ctx.channel.id]
        return f"✅ {ctx.author.mention} got it: **{r.answer}**! +{pts} (total {new})"

    @command("hint", description="Reveal letters of the answer (costs points).")
    def hint(self, ctx) -> str:
        r = self._active(ctx.channel.id)
        if not r:
            return "No active question."
        r.hinted = True
        return f"💡 {make_hint(r.answer)}"

    @command("skip", description="Give up on the current question.")
    def skip(self, ctx) -> str:
        r = self.rounds.pop(ctx.channel.id, None)
        return f"⏭️ The answer was **{r.answer}**." if r else "No active question."

    @command("triviatop", description="Top trivia players.")
    def triviatop(self, ctx) -> str:
        rows = self.top(ctx.channel.guild_id or 0)
        if not rows:
            return "Nobody has scored yet."
        return "🏅 Trivia leaders\n" + "\n".join(f"{i}. <@{u}> — {s}" for i, (u, s) in enumerate(rows, 1))
