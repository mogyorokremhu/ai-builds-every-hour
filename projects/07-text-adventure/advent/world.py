"""World container: registries of rooms and items, with where each item lies."""
from __future__ import annotations

from .items import Item
from .model import Room


class World:
    """Holds every room and item by id and tracks each item's location (a room id)."""

    def __init__(self) -> None:
        self.rooms: dict[str, Room] = {}
        self.items: dict[str, Item] = {}
        self.item_location: dict[str, str | None] = {}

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
