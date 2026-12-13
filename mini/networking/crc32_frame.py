"""Ethernet frame check sequence: CRC-32 (IEEE 802.3), built bitwise, with frame build/verify.

Usage: python crc32_frame.py   (demo + self-check)
"""
import struct
import zlib


def crc32(data: bytes) -> int:
    crc = 0xFFFFFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            crc = (crc >> 1) ^ (0xEDB88320 if crc & 1 else 0)
    return crc ^ 0xFFFFFFFF


def build_frame(dst: bytes, src: bytes, ethertype: int, payload: bytes) -> bytes:
    payload = payload.ljust(46, b"\x00")  # minimum payload size
    body = dst + src + struct.pack("!H", ethertype) + payload
    return body + struct.pack("<I", crc32(body))  # FCS is sent LSB first


def verify_frame(frame: bytes) -> bool:
    return len(frame) >= 64 and crc32(frame[:-4]) == struct.unpack("<I", frame[-4:])[0]


if __name__ == "__main__":
    assert crc32(b"123456789") == 0xCBF43926 == zlib.crc32(b"123456789")
    f = build_frame(b"\xff" * 6, bytes.fromhex("020000000001"), 0x0800, b"hello")
    assert len(f) == 64 and verify_frame(f)
    bad = bytearray(f); bad[20] ^= 1
    assert not verify_frame(bytes(bad))
    print(f"frame {len(f)} bytes, FCS {crc32(f[:-4]):08x}: ok")
