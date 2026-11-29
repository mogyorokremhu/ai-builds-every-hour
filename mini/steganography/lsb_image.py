"""Least-significant-bit steganography in a PPM (P6) image, standard library only."""
import random
import struct


def make_cover(w: int = 64, h: int = 64, seed: int = 1) -> bytes:
    rng = random.Random(seed)
    pixels = bytes(rng.randrange(256) for _ in range(w * h * 3))
    return f"P6\n{w} {h}\n255\n".encode() + pixels


def _split(ppm: bytes) -> tuple[bytes, bytearray]:
    parts = ppm.split(b"\n", 3)
    return b"\n".join(parts[:3]) + b"\n", bytearray(parts[3])


def embed(ppm: bytes, secret: bytes) -> bytes:
    header, data = _split(ppm)
    payload = struct.pack(">I", len(secret)) + secret
    bits = [(byte >> (7 - i)) & 1 for byte in payload for i in range(8)]
    if len(bits) > len(data):
        raise ValueError("secret too large for image")
    for i, bit in enumerate(bits):
        data[i] = (data[i] & 0xFE) | bit
    return header + bytes(data)


def extract(ppm: bytes) -> bytes:
    _, data = _split(ppm)

    def read(start: int, nbytes: int) -> bytes:
        out = bytearray()
        for b in range(nbytes):
            v = 0
            for i in range(8):
                v = (v << 1) | (data[(start + b) * 8 + i] & 1)
            out.append(v)
        return bytes(out)

    n = struct.unpack(">I", read(0, 4))[0]
    return read(4, n)


if __name__ == "__main__":
    cover = make_cover()
    stego = embed(cover, b"the treasure is under the old oak")
    assert extract(stego) == b"the treasure is under the old oak"
    changed = sum(a != b for a, b in zip(cover, stego))
    print(f"recovered message; {changed} of {len(cover)} bytes changed (each by at most 1)")
