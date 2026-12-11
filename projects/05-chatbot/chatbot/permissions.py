"""Role and permission model: flag permissions, per-guild roles, member assignments."""
from __future__ import annotations

import enum
from dataclasses import dataclass, field


class Permission(enum.IntFlag):
    """Bit flags for what a member may do."""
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


@dataclass
class Overwrite:
    """Allow/deny flags applied on top of base permissions inside one channel."""
    allow: Permission = Permission.NONE
    deny: Permission = Permission.NONE

    def __post_init__(self) -> None:
        self.allow = Permission(self.allow)
        self.deny = Permission(self.deny)
        if self.allow & self.deny:
            raise PermissionError_("a permission cannot be both allowed and denied")

    @property
    def empty(self) -> bool:
        return not (self.allow or self.deny)


class PermissionManager:
    """Answers "what may this user do in this guild?" for the whole bot."""

    def __init__(self) -> None:
        self._guilds: dict[int, GuildRoles] = {}
        # (guild, channel) -> {("role", name) | ("user", id): Overwrite}
        self._overwrites: dict[tuple[int, int], dict[tuple[str, object], Overwrite]] = {}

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
    def permissions_for(self, guild_id: int, user_id: int, owner_id: int | None = None,
                        channel_id: int | None = None) -> Permission:
        """Union of the member's role permissions, then channel overrides if ``channel_id`` is given.

        The owner and administrators get everything and ignore overrides."""
        if owner_id is not None and user_id == owner_id:
            return ALL
        total = Permission.NONE
        for role in self.roles_of(guild_id, user_id):
            total |= role.permissions
        if total & Permission.ADMINISTRATOR:
            return ALL
        if channel_id is not None:
            total = self._apply_overwrites(total, guild_id, user_id, channel_id)
        return total

    def can(self, guild_id: int, user_id: int, needed: Permission, owner_id: int | None = None,
            channel_id: int | None = None) -> bool:
        have = self.permissions_for(guild_id, user_id, owner_id, channel_id)
        return (have & needed) == needed

    # -- per-channel overrides -----------------------------------------------
    def set_overwrite(self, guild_id: int, channel_id: int, target: int | str,
                      allow: Permission = Permission.NONE, deny: Permission = Permission.NONE) -> Overwrite:
        """Override permissions in one channel for a role (str name) or a user (int id)."""
        key = self._okey(guild_id, target)
        ow = Overwrite(allow, deny)
        table = self._overwrites.setdefault((guild_id, channel_id), {})
        if ow.empty:
            table.pop(key, None)
        else:
            table[key] = ow
        return ow

    def clear_overwrite(self, guild_id: int, channel_id: int, target: int | str) -> bool:
        table = self._overwrites.get((guild_id, channel_id), {})
        return table.pop(self._okey(guild_id, target), None) is not None

    def overwrites_in(self, guild_id: int, channel_id: int) -> dict[tuple[str, object], Overwrite]:
        return dict(self._overwrites.get((guild_id, channel_id), {}))

    def _okey(self, guild_id: int, target: int | str) -> tuple[str, object]:
        if isinstance(target, str):
            if target not in self._g(guild_id).roles:
                raise PermissionError_(f"no role {target!r}")
            return ("role", target)
        return ("user", target)

    def _apply_overwrites(self, base: Permission, guild_id: int, user_id: int, channel_id: int) -> Permission:
        """Discord-style order: @everyone, then all held roles (deny first, then allow), then the user."""
        table = self._overwrites.get((guild_id, channel_id))
        if not table:
            return base
        perms = base
        ev = table.get(("role", EVERYONE))
        if ev:
            perms = (perms & ~ev.deny) | ev.allow
        held = {r.name for r in self.roles_of(guild_id, user_id)} - {EVERYONE}
        deny = allow = Permission.NONE
        for name in held:
            ow = table.get(("role", name))
            if ow:
                deny |= ow.deny
                allow |= ow.allow
        perms = (perms & ~deny) | allow
        mine = table.get(("user", user_id))
        if mine:
            perms = (perms & ~mine.deny) | mine.allow
        return perms

    def outranks(self, guild_id: int, actor: int, target: int, owner_id: int | None = None) -> bool:
        """True if ``actor`` may act on ``target`` (owner outranks everyone, nobody outranks owner)."""
        if target == owner_id:
            return False
        if actor == owner_id:
            return True
        return self.top_position(guild_id, actor) > self.top_position(guild_id, target)
