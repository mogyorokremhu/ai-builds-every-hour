"""Mixing and crafting recipes (task 14.4).

A `Recipe` lists ingredient item ids (a multiset), the id of the item it produces (already
registered in the world, parked in no room) and optionally a `station` room where it must be
made plus a `tool` item that must be carried but is not used up. `mix herb with water`,
`combine herb and water` and `craft` all try to match what you name against the recipes;
the ingredients must all be carried. Order does not matter. Failed experiments say what is
missing; `recipes` lists the recipes you have discovered by making them once.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field

from .parser import Command
from .scoring import award
from .verbs import Context, registry


@dataclass
class Recipe:
    id: str
    ingredients: list[str]
    result: str
    station: str | None = None
    tool: str | None = None
    verb_text: str = "You combine the ingredients."
    award_id: str = ""

    def __post_init__(self) -> None:
        if len(self.ingredients) < 2:
            raise ValueError("a recipe needs at least two ingredients")


@dataclass
class CraftBook:
    recipes: dict[str, Recipe] = field(default_factory=dict)
    known: list[str] = field(default_factory=list)


def _book(world) -> CraftBook:
    return world.__dict__.setdefault("craftbook", CraftBook())


def add_recipe(ctx: Context, recipe: Recipe) -> Recipe:
    book = _book(ctx.world)
    if recipe.id in book.recipes:
        raise ValueError(f"recipe {recipe.id!r} already exists")
    for iid in [*recipe.ingredients, recipe.result]:
        ctx.world.item(iid)  # raises KeyError if unknown
    book.recipes[recipe.id] = recipe
    return recipe


def _resolve(ctx: Context, phrase: str) -> str | None:
    """Carried item id matching `phrase`, or None."""
    for iid in ctx.player.inventory:
        if ctx.world.item(iid).matches(phrase) or phrase.lower() == ctx.world.item(iid).name.lower():
            return iid
    return None


def split_names(cmd: Command) -> list[str]:
    """Ingredient phrases from 'a and b', 'a with b' or 'a, b, c'."""
    parts = [cmd.noun, cmd.indirect]
    names: list[str] = []
    for p in parts:
        for chunk in p.replace(",", " and ").split(" and "):
            chunk = chunk.strip()
            if chunk:
                names.append(chunk)
    return names


def find_recipe(ctx: Context, item_ids: list[str]) -> Recipe | None:
    want = Counter(item_ids)
    for r in _book(ctx.world).recipes.values():
        if Counter(r.ingredients) == want:
            return r
    return None


def attempt(ctx: Context, item_ids: list[str]) -> str:
    """Try to make something from the named carried items."""
    recipe = find_recipe(ctx, item_ids)
    if recipe is None:
        return "You fiddle with them for a while, but nothing useful comes of it."
    if recipe.station and ctx.player.location != recipe.station:
        return "That might work, but you need the right place to do it."
    if recipe.tool and not ctx.player.carrying(recipe.tool):
        tool = ctx.world.item(recipe.tool).name
        return f"You would need the {tool} for that."
    for iid in recipe.ingredients:
        ctx.player.inventory.remove(iid)
        ctx.world.item_location[iid] = None
    ctx.player.inventory.append(recipe.result)
    ctx.world.item_location[recipe.result] = None
    book = _book(ctx.world)
    if recipe.id not in book.known:
        book.known.append(recipe.id)
    out = [recipe.verb_text, f"You now have {ctx.world.item(recipe.result).listing()}."]
    if recipe.award_id:
        bonus = award(ctx, recipe.award_id)
        if bonus:
            out.append(bonus)
    return " ".join(out)


def _craft(ctx: Context, cmd: Command) -> str:
    names = split_names(cmd)
    if len(names) < 2:
        return f"What do you want to {cmd.verb} together? Try '{cmd.verb} X with Y'."
    ids: list[str] = []
    for n in names:
        iid = _resolve(ctx, n)
        if iid is None:
            return f"You aren't carrying any {n}."
        if iid in ids and ids.count(iid) >= ctx.player.inventory.count(iid):
            return f"You only have one {n}."
        ids.append(iid)
    return attempt(ctx, ids)


for _verb in ("mix", "combine", "craft", "blend", "brew"):
    registry.register(_verb)(_craft)


@registry.register("recipes")
def recipes_known(ctx: Context, cmd: Command) -> str:
    """List the recipes made at least once."""
    book = _book(ctx.world)
    if not book.known:
        return "You have not made anything yet. Try mixing things together."
    lines = []
    for rid in book.known:
        r = book.recipes[rid]
        parts = " + ".join(ctx.world.item(i).name for i in r.ingredients)
        lines.append(f"{parts} = {ctx.world.item(r.result).name}")
    return "\n".join(lines)
