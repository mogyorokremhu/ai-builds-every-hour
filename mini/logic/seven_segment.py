"""BCD to seven-segment decoder: segment truth table, minimized check, and an ASCII renderer."""

#        a  b  c  d  e  f  g
SEGMENTS = {
    0: "1111110", 1: "0110000", 2: "1101101", 3: "1111001", 4: "0110011",
    5: "1011011", 6: "1011111", 7: "1110000", 8: "1111111", 9: "1111011",
}


def render(digit: int) -> str:
    a, b, c, d, e, f, g = (ch == "1" for ch in SEGMENTS[digit])
    h = lambda on: " _ " if on else "   "
    top = h(a)
    mid = ("|" if f else " ") + ("_" if g else " ") + ("|" if b else " ")
    bot = ("|" if e else " ") + ("_" if d else " ") + ("|" if c else " ")
    return "\n".join([top, mid, bot])


def segment_a(n: int) -> int:
    """Segment a as a boolean function of the BCD bits (A=msb): a = A + C + BD + B'D'."""
    A, B, C, D = (n >> 3) & 1, (n >> 2) & 1, (n >> 1) & 1, n & 1
    return A | C | (B & D) | ((1 - B) & (1 - D))


if __name__ == "__main__":
    for n in range(10):
        assert segment_a(n) == int(SEGMENTS[n][0]), n
    assert render(8).count("_") == 3 and render(1).count("|") == 2
    print(render(5))
    print("ok")
