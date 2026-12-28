"""RAID-5 style XOR parity: rebuild a lost disk and compare usable capacity of RAID levels. Usage: python raid_parity.py"""
from __future__ import annotations
from functools import reduce


def parity(blocks: list[bytes]) -> bytes:
    """Byte-wise XOR of equal-length blocks."""
    return bytes(reduce(lambda a, b: a ^ b, col) for col in zip(*blocks))


def rebuild(surviving: list[bytes], parity_block: bytes) -> bytes:
    """Recover the single missing data block."""
    return parity(surviving + [parity_block])


def usable(level: int, disks: int, size: int) -> int:
    """Usable capacity for RAID 0/1/5/6."""
    return {0: disks * size, 1: size, 5: (disks - 1) * size, 6: (disks - 2) * size}[level]


if __name__ == "__main__":
    data = [b"HELLO!!!", b"OS-SIMS.", b"RAID5 ok"]
    p = parity(data)
    print("parity:", p.hex())
    print("rebuilt disk 1:", rebuild([data[0], data[2]], p))
    for lvl in (0, 1, 5, 6):
        print(f"RAID {lvl} with 4x1000GB -> {usable(lvl, 4, 1000)}GB")
