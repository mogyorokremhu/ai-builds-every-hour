"""Abstract gateway: the connection between the bot and a (fake or real) chat service."""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Callable

EventCallback = Callable[[str, dict[str, Any]], None]


@dataclass
class OutgoingMessage:
    """A message the bot wants to send."""
    channel_id: int
    content: str
    reply_to: int | None = None
    id: int = 0


@dataclass
class GatewayEvent:
    """One incoming event: a name like ``message_create`` plus a payload dict."""
    name: str
    data: dict[str, Any] = field(default_factory=dict)
    delay: float = 0.0  # virtual seconds since the previous event


class GatewayError(Exception):
    """Raised for gateway misuse (sending while closed, double connect, ...)."""


class Gateway(ABC):
    """Interface every gateway implements. Gateways are synchronous and pull-based."""

    def __init__(self) -> None:
        self._callback: EventCallback | None = None
        self.connected = False

    def set_callback(self, callback: EventCallback) -> None:
        """Register the function that receives every incoming event."""
        self._callback = callback

    def _deliver(self, name: str, data: dict[str, Any]) -> None:
        if self._callback is None:
            raise GatewayError("no event callback registered")
        self._callback(name, data)

    @abstractmethod
    def connect(self) -> None:
        """Open the connection."""

    @abstractmethod
    def close(self) -> None:
        """Close the connection."""

    @abstractmethod
    def send(self, message: OutgoingMessage) -> OutgoingMessage:
        """Send a message; returns it with an id assigned."""

    @abstractmethod
    def poll(self) -> bool:
        """Deliver the next pending event. Return False when nothing is left."""

    def run_until_empty(self, limit: int = 10_000) -> int:
        """Deliver events until none remain (or ``limit``); return how many were delivered."""
        n = 0
        while n < limit and self.poll():
            n += 1
        return n
