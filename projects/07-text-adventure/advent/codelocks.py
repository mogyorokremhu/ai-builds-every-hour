"""Combination locks and codes (task 14.2).

A `CodeLock` is a keypad/dial in one room guarding a door (or just a puzzle flag). Players try
`dial 3 1 4 on safe` or `dial safe with 3141`. Digits may be spaced or run together. Wrong
attempts give mastermind-style feedback (how many digits are in the right place); too many
failures jam the lock for a few moves. A solved lock stays solved, unlocks its door and pays
an award through `scoring` when one with the lock's id is declared.
"""
from __future__ import annotations

from dataclasses import dataclass

from .doors import find_door
from .parser import Command
from .scoring import award
from .verbs import Context, registry


@dataclass
class CodeLock:
    """State of one combination lock."""

    id: str
    name: str
    room: str
    code: str
    door: str | None = None
    max_tries: int = 5
    jam_moves: int = 3
    feedback: bool = True
    solved: bool = False
    tries: int = 0
    jammed_until: int = 0

    def __post_init__(self) -> None:
        if not self.code.isdigit():
            raise ValueError("code must be digits only")
        if self.max_tries < 1 or self.jam_moves < 1:
            raise ValueError("max_tries and jam_moves must be positive")


def _locks(world) -> dict[str, CodeLock]:
    return world.__dict__.setdefault("code_locks", {})


def add_lock(ctx: Context, lock: CodeLock) -> CodeLock:
    """Register a lock with the world (ids are unique)."""
    table = _locks(ctx.world)
    if lock.id in table:
        raise ValueError(f"code lock {lock.id!r} already exists")
    table[lock.id] = lock
    return lock


def extract_digits(text: str) -> str:
    """Digits from 'three words'-free input: '3 1 4', '314' and '3-1-4' all give '314'."""
    return "".join(ch for ch in text if ch.isdigit())


def _is_codeish(text: str) -> bool:
    stripped = text.replace("-", "").replace(" ", "")
    return bool(stripped) and stripped.isdigit()


def find_lock(ctx: Context, phrase: str) -> CodeLock | None:
    """A lock in the player's room whose name contains the words of `phrase`."""
    words = phrase.lower().split()
    if not words:
        return None
    for lock in _locks(ctx.world).values():
        if lock.room != ctx.player.location:
            continue
        name = lock.name.lower()
        if phrase.lower() == name or all(w in name.split() for w in words):
            return lock
    return None


def _hits(code: str, guess: str) -> int:
    return sum(1 for a, b in zip(code, guess) if a == b)


def try_code(ctx: Context, lock: CodeLock, guess: str) -> str:
    """Attempt `guess` on `lock` and return the narration."""
    if lock.solved:
        return f"The {lock.name} is already open."
    now = ctx.player.moves
    if now < lock.jammed_until:
        left = lock.jammed_until - now
        return f"The {lock.name} is jammed. Give it {left} more move{'s' if left != 1 else ''}."
    if len(guess) != len(lock.code):
        return f"The {lock.name} takes exactly {len(lock.code)} digits."
    lock.tries += 1
    if guess == lock.code:
        lock.solved = True
        out = f"Click! The {lock.name} springs open."
        if lock.door:
            door = find_door(ctx.world, lock.room, lock.door)
            if door is not None:
                door.locked = False
                out += f" The {door.name} unlocks."
        bonus = award(ctx, lock.id)
        return out + (" " + bonus if bonus else "")
    out = f"Nothing happens. The {lock.name} stays shut."
    if lock.feedback:
        n = _hits(lock.code, guess)
        out += f" {n} digit{'s' if n != 1 else ''} feel{'s' if n == 1 else ''} right."
    if lock.tries % lock.max_tries == 0:
        lock.jammed_until = now + lock.jam_moves
        out += f" The mechanism jams for {lock.jam_moves} moves!"
    return out


@registry.register("dial")
def dial_verb(ctx: Context, cmd: Command) -> str:
    """'dial 3 1 4 on safe' or 'dial safe with 314'."""
    if not cmd.noun:
        return "What do you want to dial?"
    if _is_codeish(cmd.noun):
        digits, target = extract_digits(cmd.noun), cmd.indirect
    elif cmd.indirect and _is_codeish(cmd.indirect):
        digits, target = extract_digits(cmd.indirect), cmd.noun
    else:
        lock = find_lock(ctx, cmd.noun)
        if lock is None:
            return f"You can't dial the {cmd.noun}."
        return f"What code do you want to dial on the {lock.name}?"
    if not target:
        here = [lk for lk in _locks(ctx.world).values() if lk.room == ctx.player.location]
        if len(here) != 1:
            return "What do you want to dial that on?"
        lock = here[0]
    else:
        lock = find_lock(ctx, target)
        if lock is None:
            return f"You see no {target} to dial."
    return try_code(ctx, lock, digits)
