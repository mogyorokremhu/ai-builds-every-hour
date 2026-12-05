"""Well-known port lookup and range classification (IANA ranges)."""
import sys

PORTS = {
    20: "FTP data", 21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
    67: "DHCP server", 68: "DHCP client", 80: "HTTP", 110: "POP3", 123: "NTP",
    143: "IMAP", 161: "SNMP", 443: "HTTPS", 465: "SMTPS", 587: "SMTP submission",
    993: "IMAPS", 995: "POP3S", 3306: "MySQL", 5432: "PostgreSQL", 6379: "Redis",
    8080: "HTTP alt",
}


def classify(port: int) -> str:
    if not 0 <= port <= 65535:
        raise ValueError("port must be 0-65535")
    if port < 1024:
        return "system (well-known)"
    if port < 49152:
        return "user (registered)"
    return "dynamic (ephemeral)"


def describe(port: int) -> str:
    return f"{port}: {PORTS.get(port, 'unassigned/unknown')} — {classify(port)}"


def main() -> None:
    if len(sys.argv) > 1:
        for a in sys.argv[1:]:
            print(describe(int(a)))
        return
    assert classify(80) == "system (well-known)"
    assert classify(3306) == "user (registered)"
    assert classify(50000) == "dynamic (ephemeral)"
    assert "HTTPS" in describe(443)
    for p in (22, 443, 5432, 60000):
        print(describe(p))
    print("ok")


if __name__ == "__main__":
    main()
