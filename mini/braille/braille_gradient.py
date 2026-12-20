"""Horizontal gradient bar using ordered-dither density in braille cells."""
BITS = ((0x01, 0x08), (0x02, 0x10), (0x04, 0x20), (0x40, 0x80))
BAYER = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5))


def gradient_row(width: int, level: int = 16) -> str:
    out = ""
    for cx in range(width):
        t = cx / max(1, width - 1) * level
        m = 0
        for dy in range(4):
            for dx in range(2):
                if BAYER[dy][(cx * 2 + dx) % 4] < t:
                    m |= BITS[dy][dx]
        out += chr(0x2800 + m)
    return out


def main() -> None:
    for _ in range(3):
        print(gradient_row(60))


if __name__ == "__main__":
    main()
