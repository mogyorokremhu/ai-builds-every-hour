"""Role and permission model: flag permissions, per-guild roles, member assignments."""
from __future__ import annotations

import enum
from dataclasses import dataclass, field


class Permission(enum.IntFlag):
    NONE = 0
    SEND_MESSAGES = enum.auto()
    MANAGE_MESSAGES = enum.auto()
    KICK_MEMBERS = enum.auto()
    BAN_MEMBERS = enum.auto()
    MANAGE_ROLES = enum.auto()
    MANAGE_GUILD = enum.auto()
    ADMINISTRATOR = enum.auto()


ALL = Permission.SEND_MESSAGES | Permission.MANAGE_MESSAGES | Permission.KICK_MEMBERS \
    | Permission.BAN_MEMBERS | Permission.MANAGE_ROLES | Permission.MANAGE_GUILD \
    | Permission.ADMINISTRATOR
EVERYONE = "@everyone"


class PermissionError_(Exception):
    """Raised for invalid role operations (duplicate role, unknown role, ...)."""


@dataclass
class Role:
    name: str
    permissions: Permission = Permission.NONE
    position: int = 0  # higher outranks lower

    def __post_init__(self) -> None:
        self.permissions = Permission(self.permissions)


@dataclass
class GuildRoles:
    """Roles of one guild and which members hold them."""
    roles: dict[str, Role] = field(default_factory=dict)
    members: dict[int, set[str]] = field(default_factory=dict)

    def __post_init__(self) -> None:
        self.roles.setdefault(EVERYONE, Role(EVERYONE, Permission.SEND_MESSAGES, 0))


class PermissionManager:
    """Answers "what may this user do in this guild?" for the whole bot."""

    def __init__(self) -> None:
        self._guilds: dict[int, GuildRoles] = {}

    def _g(self, guild_id: int) -> GuildRoles:
        return self._guilds.setdefault(guild_id, GuildRoles())

    # -- roles ---------------------------------------------------------------
    def create_role(self, guild_id: int, name: str, permissions: Permission = Permission.NONE,
                    position: int | None = None) -> Role:
        g = self._g(guild_id)
        if name in g.roles:
            raise PermissionError_(f"role {name!r} already exists")
        if position is None:
            position = 1 + max(r.position for r in g.roles.values())
        role = Role(name, permissions, position)
        g.roles[name] = role
        return role

    def delete_role(self, guild_id: int, name: str) -> None:
        g = self._g(guild_id)
        if name == EVERYONE:
            raise PermissionError_("cannot delete @everyone")
        if g.roles.pop(name, None) is None:
            raise PermissionError_(f"no role {name!r}")
        for held in g.members.values():
            held.discard(name)

    def get_role(self, guild_id: int, name: str) -> Role | None:
        return self._g(guild_id).roles.get(name)

    def roles(self, guild_id: int) -> list[Role]:
        return sorted(self._g(guild_id).roles.values(), key=lambda r: -r.position)

    # -- membership ----------------------------------------------------------
    def assign(self, guild_id: int, user_id: int, role: str) -> None:
        g = self._g(guild_id)
        if role not in g.roles:
            raise PermissionError_(f"no role {role!r}")
        g.members.setdefault(user_id, set()).add(role)

    def revoke(self, guild_id: int, user_id: int, role: str) -> bool:
        held = self._g(guild_id).members.get(user_id, set())
        if role in held:
            held.discard(role)
            return True
        return False

    def roles_of(self, guild_id: int, user_id: int) -> list[Role]:
        g = self._g(guild_id)
        names = g.members.get(user_id, set()) | {EVERYONE}
        return sorted((g.roles[n] for n in names if n in g.roles), key=lambda r: -r.position)

    def has_role(self, guild_id: int, user_id: int, name: str) -> bool:
        return any(r.name == name for r in self.roles_of(guild_id, user_id))

    def top_position(self, guild_id: int, user_id: int) -> int:
        return self.roles_of(guild_id, user_id)[0].position

    # -- resolution ----------------------------------------------------------
    def permissions_for(self, guild_id: int, user_id: int, owner_id: int | None = None) -> Permission:
        """Union of the member's role permissions; the owner and administrators get everything."""
        if owner_id is not None and user_id == owner_id:
            return ALL
        total = Permission.NONE
        for role in self.roles_of(guild_id, user_id):
            total |= role.permissions
        if total & Permission.ADMINISTRATOR:
            return ALL
        return total

    def can(self, guild_id: int, user_id: int, needed: Permission, owner_id: int | None = None) -> bool:
        return (self.permissions_for(guild_id, user_id, owner_id) & needed) == needed

    def outranks(self, guild_id: int, actor: int, target: int, owner_id: int | None = None) -> bool:
        """True if ``actor`` may act on ``target`` (owner outranks everyone, nobody outranks owner)."""
        if target == owner_id:
            return False
        if actor == owner_id:
            return True
        return self.top_position(guild_id, actor) > self.top_position(guild_id, target)
