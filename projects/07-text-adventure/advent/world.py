"""World container: registries of rooms and items, with where each item lies."""
from __future__ import annotations

from .items import Item
from .model import Direction, Room


class World:
    """Holds every room and item by id and tracks each item's location (a room id)."""

    def __init__(self) -> None:
        self.rooms: dict[str, Room] = {}
        self.items: dict[str, Item] = {}
        self.item_location: dict[str, str | None] = {}
        # (room_id, Direction) -> message shown when the player tries that exit
        self.blocked: dict[tuple[str, Direction], str] = {}
        # option (task 5.4): walking into a closed, unlocked door opens it first
        self.auto_open: bool = False

    def block_exit(self, room_id: str, direction: Direction, message: str) -> None:
        """Make an exit impassable with a custom message (use `unblock_exit` to undo)."""
        self.blocked[(room_id, direction)] = message

    def unblock_exit(self, room_id: str, direction: Direction) -> None:
        self.blocked.pop((room_id, direction), None)

    def add_room(self, room: Room) -> Room:
        if room.id in self.rooms:
            raise ValueError(f"duplicate room id: {room.id}")
        self.rooms[room.id] = room
        return room

    def add_item(self, item: Item, room_id: str | None = None) -> Item:
        """Register an item, optionally placing it in a room."""
        if item.id in self.items:
            raise ValueError(f"duplicate item id: {item.id}")
        if room_id is not None and room_id not in self.rooms:
            raise KeyError(f"unknown room: {room_id}")
        self.items[item.id] = item
        self.item_location[item.id] = room_id
        return item

    def room(self, room_id: str) -> Room:
        try:
            return self.rooms[room_id]
        except KeyError:
            raise KeyError(f"unknown room: {room_id}") from None

    def item(self, item_id: str) -> Item:
        try:
            return self.items[item_id]
        except KeyError:
            raise KeyError(f"unknown item: {item_id}") from None

    def items_in(self, room_id: str) -> list[Item]:
        """Items lying in a room, in registration order."""
        return [self.items[i] for i, loc in self.item_location.items() if loc == room_id]

    def move_item(self, item_id: str, room_id: str | None) -> None:
        """Put an item in a room, or None to take it out of play."""
        self.item(item_id)
        if room_id is not None:
            self.room(room_id)
        self.item_location[item_id] = room_id

    def find_item_in(self, room_id: str, word: str) -> Item | None:
        for it in self.items_in(room_id):
            if it.matches(word):
                return it
        return None

    def validate(self) -> list[str]:
        """Return a list of problems: dangling exits/items, id mismatches, unreachable rooms."""
        problems: list[str] = []
        for rid, room in self.rooms.items():
            if room.id != rid:
                problems.append(f"room registered as {rid!r} has id {room.id!r}")
            for d, ex in room.exits.items():
                if ex.target not in self.rooms:
                    problems.append(f"room {rid!r}: exit {d.value} leads to unknown room {ex.target!r}")
        for iid, item in self.items.items():
            if item.id != iid:
                problems.append(f"item registered as {iid!r} has id {item.id!r}")
            loc = self.item_location.get(iid)
            if loc is not None and loc not in self.rooms:
                problems.append(f"item {iid!r} is in unknown room {loc!r}")
        if self.rooms:
            start = next(iter(self.rooms))
            for rid in sorted(set(self.rooms) - self.reachable_from(start)):
                problems.append(f"room {rid!r} is unreachable from {start!r}")
        return problems

    def reachable_from(self, room_id: str) -> set[str]:
        """Ids of all rooms reachable by following exits from room_id (inclusive)."""
        seen = {room_id}
        stack = [room_id]
        while stack:
            for ex in self.rooms[stack.pop()].exits.values():
                if ex.target in self.rooms and ex.target not in seen:
                    seen.add(ex.target)
                    stack.append(ex.target)
        return seen
