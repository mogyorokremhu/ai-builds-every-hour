"""Context: what a command handler receives, with reply helpers."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .gateway import Gateway, OutgoingMessage
from .models import Channel, Guild, Message, User

MAX_LEN = 2000


def split_text(text: str, limit: int = MAX_LEN) -> list[str]:
    """Split ``text`` into chunks of at most ``limit`` chars, preferring newline/space breaks."""
    if limit < 1:
        raise ValueError("limit must be positive")
    chunks: list[str] = []
    while len(text) > limit:
        cut = text.rfind("\n", 0, limit + 1)
        if cut <= 0:
            cut = text.rfind(" ", 0, limit + 1)
        if cut <= 0:
            cut = limit
        chunks.append(text[:cut])
        text = text[cut:].lstrip("\n ") if cut < len(text) else ""
    if text or not chunks:
        chunks.append(text)
    return chunks


@dataclass
class Context:
    """Everything a handler needs: the message, who/where, and ways to answer."""
    message: Message
    gateway: Gateway
    guild: Guild | None = None
    prefix: str = "!"
    command_name: str | None = None
    args: list[str] = field(default_factory=list)
    flags: dict[str, Any] = field(default_factory=dict)
    bot: Any = None

    @property
    def author(self) -> User:
        return self.message.author

    @property
    def channel(self) -> Channel:
        return self.message.channel

    def send(self, content: str) -> list[OutgoingMessage]:
        """Send to the same channel, splitting overlong text."""
        return [self.gateway.send(OutgoingMessage(self.channel.id, part))
                for part in split_text(content)]

    def reply(self, content: str) -> list[OutgoingMessage]:
        """Like send, but the first part references the triggering message."""
        parts = split_text(content)
        out = [self.gateway.send(OutgoingMessage(self.channel.id, parts[0], self.message.id))]
        out += [self.gateway.send(OutgoingMessage(self.channel.id, p)) for p in parts[1:]]
        return out

    def mention_reply(self, content: str) -> list[OutgoingMessage]:
        return self.reply(f"{self.author.mention} {content}")
