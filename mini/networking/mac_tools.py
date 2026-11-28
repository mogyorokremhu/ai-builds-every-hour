"""MAC address helpers: normalise, flags, EUI-64 interface id, multicast mapping."""
import re


def normalize(mac: str) -> int:
    """Parse aa:bb:.., aa-bb-.., aabb.ccdd.eeff or plain hex into a 48-bit int."""
    digits = re.sub(r"[^0-9a-fA-F]", "", mac)
    if len(digits) != 12:
        raise ValueError(f"bad MAC: {mac!r}")
    return int(digits, 16)


def fmt(n: int, sep: str = ":") -> str:
    return sep.join(f"{(n >> s) & 255:02x}" for s in range(40, -8, -8))


def is_multicast(n: int) -> bool:
    return bool((n >> 40) & 1)


def is_local(n: int) -> bool:
    """Locally administered bit (U/L)."""
    return bool((n >> 40) & 2)


def eui64(n: int) -> str:
    """IPv6 modified EUI-64 interface identifier (flip U/L, insert ff:fe)."""
    b = [(n >> s) & 255 for s in range(40, -8, -8)]
    b[0] ^= 2
    ident = b[:3] + [0xFF, 0xFE] + b[3:]
    return ":".join(f"{ident[i] << 8 | ident[i + 1]:x}" for i in range(0, 8, 2))


def ipv4_multicast_mac(ip: str) -> str:
    """Ethernet multicast MAC for an IPv4 multicast group (01:00:5e + low 23 bits)."""
    a, b, c, d = (int(x) for x in ip.split("."))
    return fmt((0x01005E << 24) | (((b & 0x7F) << 16) | (c << 8) | d))


if __name__ == "__main__":
    m = normalize("00-1A-2B-3C-4D-5E")
    assert fmt(m) == "00:1a:2b:3c:4d:5e"
    assert normalize("001a.2b3c.4d5e") == m
    assert not is_multicast(m) and not is_local(m)
    assert is_multicast(normalize("01:00:5e:00:00:fb"))
    assert eui64(m) == "21a:2bff:fe3c:4d5e"
    assert ipv4_multicast_mac("224.0.0.251") == "01:00:5e:00:00:fb"
    print("EUI-64:", eui64(m))
