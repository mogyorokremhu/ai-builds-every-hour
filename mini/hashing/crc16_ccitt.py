"""CRC-16/CCITT-FALSE (poly 0x1021, init 0xFFFF), bitwise and table-driven, with the standard check value."""


def crc16_bitwise(data: bytes, crc: int = 0xFFFF) -> int:
    for byte in data:
        crc ^= byte << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF if crc & 0x8000 else (crc << 1) & 0xFFFF
    return crc


TABLE = []
for i in range(256):
    c = i << 8
    for _ in range(8):
        c = ((c << 1) ^ 0x1021) & 0xFFFF if c & 0x8000 else (c << 1) & 0xFFFF
    TABLE.append(c)


def crc16_table(data: bytes, crc: int = 0xFFFF) -> int:
    for byte in data:
        crc = ((crc << 8) & 0xFFFF) ^ TABLE[(crc >> 8) ^ byte]
    return crc


if __name__ == "__main__":
    assert crc16_bitwise(b"123456789") == 0x29B1  # published check value
    assert crc16_table(b"123456789") == 0x29B1
    blob = bytes(range(256)) * 3
    assert crc16_bitwise(blob) == crc16_table(blob)
    # Appending the CRC (big-endian) makes the running CRC zero for a CRC with no final xor/reflect.
    msg = b"hello"
    c = crc16_table(msg)
    assert crc16_table(msg + bytes([c >> 8, c & 0xFF]), 0xFFFF) == 0
    print(f"check value {crc16_table(b'123456789'):#06x}")
