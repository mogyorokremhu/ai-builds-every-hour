"""Cisco-style wildcard masks: convert to/from netmasks and test address matches."""


def _to_int(ip: str) -> int:
    a, b, c, d = (int(x) for x in ip.split("."))
    return (a << 24) | (b << 16) | (c << 8) | d


def _to_ip(n: int) -> str:
    return ".".join(str((n >> s) & 255) for s in (24, 16, 8, 0))


def wildcard_from_prefix(prefix: int) -> str:
    """Wildcard mask for a CIDR prefix length (inverse of the netmask)."""
    return _to_ip(~((0xFFFFFFFF << (32 - prefix)) & 0xFFFFFFFF) & 0xFFFFFFFF)


def netmask_from_wildcard(wild: str) -> str:
    return _to_ip(~_to_int(wild) & 0xFFFFFFFF)


def matches(addr: str, base: str, wild: str) -> bool:
    """True if addr equals base on every bit where the wildcard bit is 0."""
    care = ~_to_int(wild) & 0xFFFFFFFF
    return (_to_int(addr) & care) == (_to_int(base) & care)


if __name__ == "__main__":
    assert wildcard_from_prefix(24) == "0.0.0.255"
    assert wildcard_from_prefix(20) == "0.0.15.255"
    assert netmask_from_wildcard("0.0.3.255") == "255.255.252.0"
    assert matches("10.1.2.77", "10.1.2.0", "0.0.0.255")
    assert not matches("10.1.3.77", "10.1.2.0", "0.0.0.255")
    assert matches("10.1.3.5", "10.1.2.0", "0.0.1.255")  # spans two /24s
    print("wildcard for /20:", wildcard_from_prefix(20))
