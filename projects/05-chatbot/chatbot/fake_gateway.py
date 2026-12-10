"""A gateway that replays scripted events and records everything the bot sends."""
from __future__ import annotations

from collections import deque
from typing import Any

from .gateway import Gateway, GatewayError, GatewayEvent, OutgoingMessage
from .models import Channel, Message, User


class FakeGateway(Gateway):
    """Replays a queue of events on a virtual clock and captures outgoing messages."""

    def __init__(self, start_time: float = 0.0, first_message_id: int = 1000) -> None:
        super().__init__()
        self.queue: deque[GatewayEvent] = deque()
        self.sent: list[OutgoingMessage] = []
        self.clock = start_time
        self._next_id = first_message_id
        self.log: list[str] = []

    # -- scripting ---------------------------------------------------------
    def script(self, name: str, delay: float = 0.0, **data: Any) -> "FakeGateway":
        self.queue.append(GatewayEvent(name, dict(data), delay))
        return self

    def script_message(self, author: User, channel: Channel, content: str,
                       delay: float = 0.0) -> "FakeGateway":
        """Queue a ``message_create`` event carrying a ready-made Message."""
        msg = Message(self._take_id(), author, channel, content, timestamp=0.0)
        return self.script("message_create", delay, message=msg)

    def _take_id(self) -> int:
        self._next_id += 1
        return self._next_id

    # -- Gateway API -------------------------------------------------------
    def connect(self) -> None:
        if self.connected:
            raise GatewayError("already connected")
        self.connected = True
        self.log.append("connect")

    def close(self) -> None:
        self.connected = False
        self.log.append("close")

    def send(self, message: OutgoingMessage) -> OutgoingMessage:
        if not self.connected:
            raise GatewayError("cannot send while disconnected")
        message.id = self._take_id()
        self.sent.append(message)
        return message

    def poll(self) -> bool:
        if not self.connected:
            raise GatewayError("cannot poll while disconnected")
        if not self.queue:
            return False
        event = self.queue.popleft()
        self.clock += event.delay
        if event.name == "message_create" and isinstance(event.data.get("message"), Message):
            event.data["message"].timestamp = self.clock
        self.log.append(event.name)
        self._deliver(event.name, event.data)
        return True

    # -- inspection --------------------------------------------------------
    def sent_texts(self) -> list[str]:
        return [m.content for m in self.sent]
