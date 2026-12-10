"""Plain data models for the fake chat world: users, channels, guilds, messages."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class User:
    id: int
    name: str
    bot: bool = False

    @property
    def mention(self) -> str:
        return f"<@{self.id}>"


@dataclass(frozen=True)
class Channel:
    id: int
    name: str
    guild_id: int | None = None  # None means a direct-message channel

    @property
    def is_dm(self) -> bool:
        return self.guild_id is None

    @property
    def mention(self) -> str:
        return f"<#{self.id}>"


@dataclass
class Guild:
    id: int
    name: str
    owner_id: int
    members: dict[int, User] = field(default_factory=dict)
    channels: dict[int, Channel] = field(default_factory=dict)

    def add_member(self, user: User) -> None:
        self.members[user.id] = user

    def remove_member(self, user_id: int) -> User | None:
        return self.members.pop(user_id, None)

    def add_channel(self, channel: Channel) -> Channel:
        if channel.guild_id != self.id:
            raise ValueError(f"channel {channel.name!r} belongs to guild {channel.guild_id}, not {self.id}")
        self.channels[channel.id] = channel
        return channel

    def find_channel(self, name: str) -> Channel | None:
        return next((c for c in self.channels.values() if c.name == name), None)

    def find_member(self, name: str) -> User | None:
        lowered = name.lower()
        return next((u for u in self.members.values() if u.name.lower() == lowered), None)

    @property
    def owner(self) -> User | None:
        return self.members.get(self.owner_id)


@dataclass
class Message:
    id: int
    author: User
    channel: Channel
    content: str
    timestamp: float = 0.0
    mentions: list[int] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.mentions:
            self.mentions = _extract_mentions(self.content)

    @property
    def guild_id(self) -> int | None:
        return self.channel.guild_id


def _extract_mentions(text: str) -> list[int]:
    """Return user ids mentioned as ``<@123>`` or ``<@!123>`` in order, without duplicates."""
    ids: list[int] = []
    i = 0
    while True:
        i = text.find("<@", i)
        if i < 0:
            return ids
        j = text.find(">", i)
        if j < 0:
            return ids
        raw = text[i + 2:j].lstrip("!")
        if raw.isdigit() and int(raw) not in ids:
            ids.append(int(raw))
        i = j + 1
