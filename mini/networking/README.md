# networking

Small networking utilities, standard library only. Each runs with no args as a demo + self-check.

- `cidr_calc.py` — CIDR calculator: network, broadcast, mask, host range, host count.
- `internet_checksum.py` — RFC 1071 checksum and an IPv4 header builder/verifier.
- `subnet_splitter.py` — VLSM planner that splits a parent network by host counts.
- `wildcard_mask.py` — Cisco wildcard masks: from prefix, to netmask, address matching.
- `mac_tools.py` — MAC parsing/formatting, U/L and multicast bits, EUI-64, IPv4 multicast MAC.
- `ip_classify.py` — classful class plus private/loopback/link-local/CGNAT/multicast labels.
- `ip_range_to_cidr.py` — minimal CIDR cover for an inclusive IPv4 range.
- `supernet_aggregator.py` — drop covered prefixes and merge sibling prefixes into supernets.
- `port_lookup.py` — well-known port names and IANA range classification.
- `crc32_frame.py` — Ethernet FCS: bitwise CRC-32, frame builder and verifier.
- `tcp_seq_math.py` — TCP sequence numbers with 32-bit wraparound, windows, cumulative ACKs.
- `token_bucket.py` — token-bucket shaper with injectable clock and a drop simulation.
