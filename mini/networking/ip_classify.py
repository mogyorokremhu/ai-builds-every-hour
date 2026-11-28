"""Classify IPv4 addresses: class, private/loopback/link-local/multicast/CGNAT, etc."""
import ipaddress

RANGES = [
    ("10.0.0.0/8", "private (RFC 1918)"),
    ("172.16.0.0/12", "private (RFC 1918)"),
    ("192.168.0.0/16", "private (RFC 1918)"),
    ("100.64.0.0/10", "carrier-grade NAT (RFC 6598)"),
    ("127.0.0.0/8", "loopback"),
    ("169.254.0.0/16", "link-local"),
    ("224.0.0.0/4", "multicast"),
    ("240.0.0.0/4", "reserved"),
    ("0.0.0.0/8", "this network"),
]


def classful(ip: str) -> str:
    first = int(ip.split(".")[0])
    for limit, name in ((128, "A"), (192, "B"), (224, "C"), (240, "D")):
        if first < limit:
            return name
    return "E"


def classify(ip: str) -> str:
    addr = ipaddress.IPv4Address(ip)
    for net, label in RANGES:
        if addr in ipaddress.IPv4Network(net):
            return label
    return "public"


if __name__ == "__main__":
    cases = {"8.8.8.8": ("A", "public"), "10.2.3.4": ("A", "private (RFC 1918)"),
             "172.31.0.1": ("B", "private (RFC 1918)"), "172.32.0.1": ("B", "public"),
             "192.168.1.1": ("C", "private (RFC 1918)"), "224.0.0.1": ("D", "multicast"),
             "100.64.1.1": ("A", "carrier-grade NAT (RFC 6598)"), "169.254.9.9": ("B", "link-local")}
    for ip, (cls, kind) in cases.items():
        assert (classful(ip), classify(ip)) == (cls, kind), ip
        print(f"{ip:15} class {cls}  {kind}")
