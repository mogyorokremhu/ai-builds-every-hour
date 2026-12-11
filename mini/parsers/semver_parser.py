"""Semantic-version parser (semver 2.0.0): parse, compare with precedence rules, bump, and match ranges."""
import re

_RE = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
                 r"(?:-((?:0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*)(?:\.(?:0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*))*))?"
                 r"(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?$")


def parse(s: str) -> tuple[int, int, int, tuple, str]:
    m = _RE.match(s.strip().lstrip("v"))
    if not m:
        raise ValueError(f"invalid semver: {s!r}")
    pre = tuple(m.group(4).split(".")) if m.group(4) else ()
    return int(m.group(1)), int(m.group(2)), int(m.group(3)), pre, m.group(5) or ""


def key(s: str):
    """Sort key: prerelease sorts below release; numeric ids < alphanumeric ids; build ignored."""
    major, minor, patch, pre, _ = parse(s)
    pre_key = (1,) if not pre else (0, tuple((0, int(p), "") if p.isdigit() else (1, 0, p) for p in pre))
    return (major, minor, patch, pre_key)


def bump(s: str, part: str) -> str:
    major, minor, patch, _, _ = parse(s)
    if part == "major":
        return f"{major + 1}.0.0"
    if part == "minor":
        return f"{major}.{minor + 1}.0"
    if part == "patch":
        return f"{major}.{minor}.{patch + 1}"
    raise ValueError(part)


def satisfies(version: str, spec: str) -> bool:
    """Space-separated comparators (>=1.2.0 <2.0.0), caret (^1.2.3) and tilde (~1.2.3)."""
    v = key(version)
    for tok in spec.split():
        if tok[0] == "^":
            lo = parse(tok[1:])
            hi = bump(f"{lo[0]}.{lo[1]}.{lo[2]}", "major" if lo[0] else ("minor" if lo[1] else "patch"))
            ok = key(tok[1:]) <= v < key(hi)
        elif tok[0] == "~":
            lo = parse(tok[1:])
            ok = key(tok[1:]) <= v < key(bump(f"{lo[0]}.{lo[1]}.{lo[2]}", "minor"))
        else:
            op = re.match(r"(>=|<=|>|<|=)?(.*)", tok)
            o, rhs = op.group(1) or "=", key(op.group(2))
            ok = {">=": v >= rhs, "<=": v <= rhs, ">": v > rhs, "<": v < rhs, "=": v == rhs}[o]
        if not ok:
            return False
    return True


if __name__ == "__main__":
    order = ["1.0.0-alpha", "1.0.0-alpha.1", "1.0.0-alpha.beta", "1.0.0-beta", "1.0.0-beta.2",
             "1.0.0-beta.11", "1.0.0-rc.1", "1.0.0"]
    assert sorted(reversed(order), key=key) == order
    assert key("1.0.0+a") == key("1.0.0+b")
    assert bump("1.4.9", "minor") == "1.5.0" and bump("v2.0.1", "patch") == "2.0.2"
    assert satisfies("1.5.0", "^1.2.3") and not satisfies("2.0.0", "^1.2.3")
    assert satisfies("0.2.5", "^0.2.3") and not satisfies("0.3.0", "^0.2.3")
    assert satisfies("1.2.9", "~1.2.3") and not satisfies("1.3.0", "~1.2.3")
    assert satisfies("1.9.0", ">=1.2.0 <2.0.0") and not satisfies("1.0.0-rc.1", ">=1.0.0")
    for bad in ("1.2", "01.2.3", "1.2.3-", "a.b.c"):
        try:
            parse(bad)
            raise SystemExit(f"accepted {bad}")
        except ValueError:
            pass
    print("semver_parser ok")
