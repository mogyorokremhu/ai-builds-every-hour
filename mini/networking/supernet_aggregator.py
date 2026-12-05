"""Aggregate a list of CIDR prefixes: drop covered ones, merge adjacent siblings."""
import sys


def parse(c: str) -> tuple[int, int]:
    ip, _, b = c.partition("/")
    p = [int(x) for x in ip.split(".")]
    n = (p[0] << 24) | (p[1] << 16) | (p[2] << 8) | p[3]
    bits = int(b) if b else 32
    mask = (0xFFFFFFFF << (32 - bits)) & 0xFFFFFFFF
    return n & mask, bits


def fmt(net: int, bits: int) -> str:
    return ".".join(str((net >> s) & 255) for s in (24, 16, 8, 0)) + f"/{bits}"


def aggregate(cidrs: list[str]) -> list[str]:
    nets = set(parse(c) for c in cidrs)
    changed = True
    while changed:
        changed = False
        # remove prefixes covered by a shorter one
        for net, bits in sorted(nets, key=lambda x: x[1]):
            if (net, bits) not in nets:
                continue
            for n2, b2 in list(nets):
                if b2 > bits and (n2 >> (32 - bits)) == (net >> (32 - bits)) if bits else b2 > 0:
                    nets.discard((n2, b2))
                    changed = True
        # merge sibling pairs
        for net, bits in list(nets):
            if bits == 0 or (net, bits) not in nets:
                continue
            sib = net ^ (1 << (32 - bits))
            if (sib, bits) in nets:
                nets -= {(net, bits), (sib, bits)}
                nets.add((min(net, sib), bits - 1))
                changed = True
    return [fmt(n, b) for n, b in sorted(nets)]


def main() -> None:
    if len(sys.argv) > 1:
        print("\n".join(aggregate(sys.argv[1:])))
        return
    assert aggregate(["10.0.0.0/25", "10.0.0.128/25"]) == ["10.0.0.0/24"]
    assert aggregate(["10.0.0.0/24", "10.0.0.5/32"]) == ["10.0.0.0/24"]
    assert aggregate(["10.0.0.0/24", "10.0.2.0/24"]) == ["10.0.0.0/24", "10.0.2.0/24"]
    assert aggregate(["192.168.0.0/24", "192.168.1.0/24", "192.168.2.0/24", "192.168.3.0/24"]) == ["192.168.0.0/22"]
    print(aggregate(["172.16.0.0/17", "172.16.128.0/17", "172.16.5.0/24", "8.8.8.8"]))
    print("ok")


if __name__ == "__main__":
    main()
