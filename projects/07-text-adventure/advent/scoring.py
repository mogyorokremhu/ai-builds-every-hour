"""Scoring and ranks (task 14.1).

A world keeps a ledger of *awards*: named, one-time point rewards ("found the key", "lit the
lamp"). `award` pays each id only once, `max_score` is the sum of all declared awards, and
`rank_for` maps the percentage earned onto a configurable rank table. The `score` verb prints
the total, the rank and a per-award breakdown; `full score` lists unearned awards as '???'.
"""
from __future__ import annotations

from dataclasses import dataclass

from .parser import Command
from .textwrap_utils import wrap
from .verbs import Context, registry

DEFAULT_RANKS: tuple[tuple[int, str], ...] = (
    (0, "Wanderer"), (10, "Novice"), (25, "Delver"), (50, "Seeker"),
    (75, "Explorer"), (90, "Veteran"), (100, "Master Adventurer"),
)


@dataclass(frozen=True)
class Award:
    """One declared reward: stable id, points, and the line shown when earned."""

    id: str
    points: int
    text: str


def _declared(world) -> dict[str, Award]:
    return world.__dict__.setdefault("awards_declared", {})


def _earned(world) -> list[str]:
    return world.__dict__.setdefault("awards_earned", [])


def _ranks(world) -> tuple[tuple[int, str], ...]:
    return world.__dict__.get("rank_table", DEFAULT_RANKS)


def declare(ctx: Context, award_id: str, points: int, text: str) -> None:
    """Register an award and grow the player's max_score. Redeclaring an id is an error."""
    if points <= 0:
        raise ValueError("award points must be positive")
    table = _declared(ctx.world)
    if award_id in table:
        raise ValueError(f"award {award_id!r} already declared")
    table[award_id] = Award(award_id, points, text)
    ctx.player.max_score += points


def set_rank_table(ctx: Context, ranks: list[tuple[int, str]]) -> None:
    """Replace the rank table. Must start at 0% and have ascending percentages."""
    pcts = [p for p, _ in ranks]
    if not ranks or pcts[0] != 0 or pcts != sorted(set(pcts)):
        raise ValueError("rank table must start at 0 and ascend strictly")
    ctx.world.__dict__["rank_table"] = tuple(ranks)


def award(ctx: Context, award_id: str) -> str:
    """Pay out an award once. Returns the announcement ('' if unknown or already paid)."""
    a = _declared(ctx.world).get(award_id)
    if a is None or award_id in _earned(ctx.world):
        return ""
    _earned(ctx.world).append(award_id)
    ctx.player.add_score(a.points)
    return f"[Your score has gone up by {a.points}: {a.text}]"


def rank_for(ctx: Context) -> str:
    """Rank title for the current score under the world's rank table."""
    mx = ctx.player.max_score
    pct = 0.0 if mx <= 0 else 100 * ctx.player.score / mx
    title = _ranks(ctx.world)[0][1]
    for limit, name in _ranks(ctx.world):
        if pct >= limit:
            title = name
    return title


def next_rank(ctx: Context) -> tuple[str, int] | None:
    """(title, points still needed) for the next rank, or None at the top."""
    mx = ctx.player.max_score
    for limit, name in _ranks(ctx.world):
        need = -(-limit * mx // 100)  # ceil without floats
        if need > ctx.player.score:
            return name, need - ctx.player.score
    return None


def breakdown(ctx: Context, full: bool = False) -> str:
    """Lines for each earned award; with `full`, unearned ones appear as '???'."""
    lines = []
    done = _earned(ctx.world)
    for aid, a in _declared(ctx.world).items():
        if aid in done:
            lines.append(f"  +{a.points:<3} {a.text}")
        elif full:
            lines.append(f"  +{a.points:<3} ???")
    return "\n".join(lines)


@registry.register("score")
def score_verb(ctx: Context, cmd: Command) -> str:
    """'score' shows total and rank; 'score full' adds the breakdown."""
    p = ctx.player
    out = f"You have scored {p.score} of {p.max_score} points in {p.moves} moves, ranking you {rank_for(ctx)}."
    nxt = next_rank(ctx)
    if nxt:
        out += f" {nxt[1]} more point{'s' if nxt[1] != 1 else ''} for {nxt[0]}."
    detail = breakdown(ctx, full=(cmd.noun or "").strip().lower() in ("full", "all"))
    return wrap(out) + ("\n" + detail if detail else "")
