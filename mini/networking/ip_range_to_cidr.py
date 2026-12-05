"""Convert an inclusive IPv4 range into the minimal list of CIDR blocks."""
import sys


def ip_to_int(ip: str) -> int:
    p = [int(x) for x in ip.split(".")]
    if len(p) != 4 or any(not 0 <= x <= 255 for x in p):
        raise ValueError(f"bad IPv4 address: {ip}")
    return (p[0] << 24) | (p[1] << 16) | (p[2] << 8) | p[3]


def int_to_ip(n: int) -> str:
    return ".".join(str((n >> s) & 255) for s in (24, 16, 8, 0))


def range_to_cidrs(start: str, end: str) -> list[str]:
    lo, hi = ip_to_int(start), ip_to_int(end)
    if lo > hi:
        raise ValueError("start after end")
    out = []
    while lo <= hi:
        size = lo & -lo if lo else 1 << 32
        while size > hi - lo + 1:
            size >>= 1
        out.append(f"{int_to_ip(lo)}/{32 - size.bit_length() + 1}")
        lo += size
    return out


def main() -> None:
    if len(sys.argv) == 3:
        print("\n".join(range_to_cidrs(sys.argv[1], sys.argv[2])))
        return
    assert range_to_cidrs("10.0.0.0", "10.0.0.255") == ["10.0.0.0/24"]
    assert range_to_cidrs("192.168.1.5", "192.168.1.10") == [
        "192.168.1.5/32", "192.168.1.6/31", "192.168.1.8/31", "192.168.1.10/32"]
    assert range_to_cidrs("0.0.0.0", "255.255.255.255") == ["0.0.0.0/0"]
    for c in range_to_cidrs("10.0.0.1", "10.0.1.20"):
        print(c)
    print("ok")


if __name__ == "__main__":
    main()
