"""Permission config file: load/dump a PermissionManager from JSON.

Format::

    {"guilds": {"5": {
        "roles": {"mod": {"permissions": ["KICK_MEMBERS"], "position": 2}},
        "members": {"1": ["mod"]},
        "channels": {"10": {"role:@everyone": {"deny": ["SEND_MESSAGES"]},
                            "user:2": {"allow": ["SEND_MESSAGES"]}}}}}}
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .permissions import EVERYONE, Permission, PermissionError_, PermissionManager


def _flags(names: Any, where: str) -> Permission:
    if not isinstance(names, list):
        raise PermissionError_(f"{where}: expected a list of permission names")
    total = Permission.NONE
    for n in names:
        if not isinstance(n, str) or n not in Permission.__members__ or n == "NONE":
            raise PermissionError_(f"{where}: unknown permission {n!r}")
        total |= Permission[n]
    return total


def _names(perm: Permission) -> list[str]:
    return [p.name for p in Permission if p and p in perm]


def load_dict(data: dict[str, Any], pm: PermissionManager | None = None) -> PermissionManager:
    """Build (or extend) a manager from parsed config data; raises PermissionError_ on bad input."""
    pm = pm or PermissionManager()
    for gkey, g in data.get("guilds", {}).items():
        gid = int(gkey)
        for name, spec in g.get("roles", {}).items():
            perms = _flags(spec.get("permissions", []), f"guild {gid} role {name}")
            if name == EVERYONE:
                role = pm.get_role(gid, EVERYONE) or pm._g(gid).roles[EVERYONE]
                role.permissions = perms
                role.position = spec.get("position", role.position)
            else:
                pm.create_role(gid, name, perms, spec.get("position"))
        for ukey, roles in g.get("members", {}).items():
            for role in roles:
                pm.assign(gid, int(ukey), role)
        for ckey, table in g.get("channels", {}).items():
            for target, spec in table.items():
                kind, _, ident = target.partition(":")
                if kind not in ("role", "user") or not ident:
                    raise PermissionError_(f"bad override target {target!r}")
                where = f"guild {gid} channel {ckey} {target}"
                pm.set_overwrite(gid, int(ckey), ident if kind == "role" else int(ident),
                                 _flags(spec.get("allow", []), where),
                                 _flags(spec.get("deny", []), where))
    return pm


def dump_dict(pm: PermissionManager) -> dict[str, Any]:
    """Inverse of :func:`load_dict`."""
    out: dict[str, Any] = {}
    for gid, g in sorted(pm._guilds.items()):
        entry: dict[str, Any] = {"roles": {}, "members": {}, "channels": {}}
        for r in g.roles.values():
            entry["roles"][r.name] = {"permissions": _names(r.permissions), "position": r.position}
        for uid, held in sorted(g.members.items()):
            if held:
                entry["members"][str(uid)] = sorted(held)
        for (g2, cid), table in sorted(pm._overwrites.items()):
            if g2 != gid or not table:
                continue
            entry["channels"][str(cid)] = {
                f"{kind}:{ident}": {"allow": _names(ow.allow), "deny": _names(ow.deny)}
                for (kind, ident), ow in table.items()}
        out[str(gid)] = entry
    return {"guilds": out}


def load_file(path: str | Path, pm: PermissionManager | None = None) -> PermissionManager:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise PermissionError_(f"{path}: invalid JSON ({exc})") from exc
    return load_dict(data, pm)


def save_file(pm: PermissionManager, path: str | Path) -> None:
    Path(path).write_text(json.dumps(dump_dict(pm), indent=2, sort_keys=True) + "\n", encoding="utf-8")
