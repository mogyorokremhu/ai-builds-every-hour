"""Simple combat and hazard model (task 14.5).

Three small pieces that share one hit-point pool for the player:

* **Foes** live in rooms with their own hit points. `attack goblin with sword` (also `fight`, `hit`,
  `kill`, `slay`) trades blows: the weapon's damage (bare hands do 1) against the foe, then the foe
  strikes back if it survives. Hit chances use a seeded RNG stored on the world, so a given seed
  always plays out the same way and tests are deterministic.
* **Hazards** are rooms that hurt on arrival (`add_hazard`) unless a protective item is carried,
  e.g. a gas cloud with a wet cloth or scalding steam with a heatproof glove.
* **Healing**: `add_healer` makes an item (a bandage, a potion) restore hit points with `bandage`,
  and `health` / `hp` shows the current state.

Reaching 0 hit points ends the game exactly like the grue does (`player_dead`, `quit_requested`).
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field

from .parser import Command
from .scoring import award
from .verbs import Context, registry

DEFAULT_MAX_HP = 10
DEATH_LINE = "*** You have died ***"


@dataclass
class Foe:
    id: str
    name: str
    room: str
    hp: int
    damage: int
    accuracy: int = 60          # percent chance the foe hits the player
    aliases: tuple[str, ...] = field(default_factory=tuple)
    loot: str | None = None     # item id dropped in the room on defeat
    award_id: str = ""
    alive: bool = True

    def matches(self, phrase: str) -> bool:
        p = phrase.strip().lower()
        n = self.name.lower()
        return bool(p) and (p == n or p in self.aliases or p == n.split()[-1])


@dataclass
class Hazard:
    room: str
    damage: int
    message: str
    protect_item: str | None = None
    safe_message: str = ""


@dataclass
class CombatState:
    hp: int = DEFAULT_MAX_HP
    max_hp: int = DEFAULT_MAX_HP
    foes: dict[str, Foe] = field(default_factory=dict)
    hazards: dict[str, Hazard] = field(default_factory=dict)
    weapons: dict[str, int] = field(default_factory=dict)   # item id -> damage
    healers: dict[str, int] = field(default_factory=dict)   # item id -> hit points restored
    rng: random.Random = field(default_factory=lambda: random.Random(0))


def state(world) -> CombatState:
    return world.__dict__.setdefault("combat", CombatState())


def seed(ctx: Context, value: int) -> None:
    state(ctx.world).rng = random.Random(value)


def set_max_hp(ctx: Context, max_hp: int) -> None:
    if max_hp < 1:
        raise ValueError("max hp must be at least 1")
    st = state(ctx.world)
    st.max_hp = st.hp = max_hp


def add_foe(ctx: Context, foe: Foe) -> Foe:
    st = state(ctx.world)
    if foe.id in st.foes:
        raise ValueError(f"foe {foe.id!r} already exists")
    ctx.world.room(foe.room)
    if foe.loot:
        ctx.world.item(foe.loot)
    st.foes[foe.id] = foe
    return foe


def add_hazard(ctx: Context, hazard: Hazard) -> Hazard:
    ctx.world.room(hazard.room)
    if hazard.protect_item:
        ctx.world.item(hazard.protect_item)
    state(ctx.world).hazards[hazard.room] = hazard
    return hazard


def add_weapon(ctx: Context, item_id: str, damage: int) -> None:
    ctx.world.item(item_id)
    if damage < 1:
        raise ValueError("weapon damage must be at least 1")
    state(ctx.world).weapons[item_id] = damage


def add_healer(ctx: Context, item_id: str, amount: int) -> None:
    ctx.world.item(item_id)
    state(ctx.world).healers[item_id] = amount


def foes_here(ctx: Context) -> list[Foe]:
    return [f for f in state(ctx.world).foes.values() if f.alive and f.room == ctx.player.location]


def hurt(ctx: Context, amount: int) -> str:
    """Remove hit points; returns the death line when that finishes the player, else ''."""
    st = state(ctx.world)
    st.hp = max(0, st.hp - amount)
    if st.hp == 0:
        ctx.world.__dict__["player_dead"] = True
        ctx.quit_requested = True
        return DEATH_LINE
    return ""


def condition(ctx: Context) -> str:
    st = state(ctx.world)
    ratio = st.hp / st.max_hp
    word = ("at death's door" if ratio <= 0.2 else "badly hurt" if ratio <= 0.5
            else "scratched" if ratio < 1 else "in perfect health")
    return f"You are {word} ({st.hp}/{st.max_hp} hit points)."


def best_weapon(ctx: Context, named: str = "") -> tuple[str, int] | str:
    """(label, damage) for the weapon to use, or an error string if the named one is unusable."""
    st = state(ctx.world)
    if named:
        for iid in ctx.player.inventory:
            it = ctx.world.item(iid)
            if it.matches(named) or named.lower() == it.name.lower():
                if iid in st.weapons:
                    return it.name, st.weapons[iid]
                return f"The {it.name} is no good as a weapon."
        return f"You aren't carrying any {named}."
    carried = [(st.weapons[i], i) for i in ctx.player.inventory if i in st.weapons]
    if carried:
        dmg, iid = max(carried)
        return ctx.world.item(iid).name, dmg
    return "bare hands", 1


def arrive(ctx: Context) -> str:
    """Extra text after entering a room: hazard damage and watching foes. Called by movement."""
    st = state(ctx.world)
    out: list[str] = []
    hz = st.hazards.get(ctx.player.location)
    if hz is not None:
        if hz.protect_item and ctx.player.carrying(hz.protect_item):
            if hz.safe_message:
                out.append(hz.safe_message)
        else:
            out.append(f"{hz.message} (-{hz.damage} hp)")
            dead = hurt(ctx, hz.damage)
            if dead:
                out.append(dead)
                return "\n".join(out)
    for f in foes_here(ctx):
        out.append(f"The {f.name} snarls and readies itself.")
    return "\n".join(out)


def strike(ctx: Context, foe: Foe, label: str, damage: int) -> str:
    st = state(ctx.world)
    foe.hp -= damage
    if foe.hp <= 0:
        foe.alive = False
        out = [f"You hit the {foe.name} with your {label} for {damage}. It collapses."]
        if foe.loot:
            ctx.world.move_item(foe.loot, foe.room)
            out.append(f"It drops {ctx.world.item(foe.loot).listing()}.")
        if foe.award_id:
            bonus = award(ctx, foe.award_id)
            if bonus:
                out.append(bonus)
        return " ".join(out)
    out = [f"You hit the {foe.name} with your {label} for {damage}."]
    if st.rng.randrange(100) < foe.accuracy:
        out.append(f"The {foe.name} hits you for {foe.damage}.")
        dead = hurt(ctx, foe.damage)
        if dead:
            out.append(dead)
    else:
        out.append(f"The {foe.name} swings and misses.")
    return " ".join(out)


def _attack(ctx: Context, cmd: Command) -> str:
    if not cmd.noun:
        return f"What do you want to {cmd.verb}?"
    foe = next((f for f in foes_here(ctx) if f.matches(cmd.noun)), None)
    if foe is None:
        return "There is nothing like that here to fight."
    choice = best_weapon(ctx, cmd.indirect)
    if isinstance(choice, str):
        return choice
    return strike(ctx, foe, *choice)


for _v in ("attack", "fight", "hit", "kill", "slay"):
    registry.register(_v)(_attack)


@registry.register("health")
def health(ctx: Context, cmd: Command) -> str:
    return condition(ctx)


registry.register("hp")(health)


@registry.register("bandage")
def bandage(ctx: Context, cmd: Command) -> str:
    """Use a carried healer to restore hit points (consumed)."""
    st = state(ctx.world)
    held = [i for i in ctx.player.inventory if i in st.healers]
    if cmd.noun:
        held = [i for i in held if ctx.world.item(i).matches(cmd.noun)]
    if not held:
        return "You have nothing to heal yourself with."
    if st.hp == st.max_hp:
        return "You are already in perfect health."
    iid = held[0]
    gained = min(st.healers[iid], st.max_hp - st.hp)
    st.hp += gained
    ctx.player.inventory.remove(iid)
    ctx.world.item_location[iid] = None
    return f"You use the {ctx.world.item(iid).name} and recover {gained} hit points. {condition(ctx)}"
