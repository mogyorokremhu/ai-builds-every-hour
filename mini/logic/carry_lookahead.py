"""4-bit carry-lookahead adder: generate/propagate signals, checked on all 512 inputs."""


def cla4(a: int, b: int, cin: int = 0) -> tuple[int, int]:
    """Return (sum, carry_out) using lookahead equations instead of rippling."""
    A = [(a >> i) & 1 for i in range(4)]
    B = [(b >> i) & 1 for i in range(4)]
    g = [x & y for x, y in zip(A, B)]
    p = [x ^ y for x, y in zip(A, B)]
    c = [cin,
         g[0] | (p[0] & cin),
         g[1] | (p[1] & g[0]) | (p[1] & p[0] & cin),
         g[2] | (p[2] & g[1]) | (p[2] & p[1] & g[0]) | (p[2] & p[1] & p[0] & cin)]
    cout = (g[3] | (p[3] & g[2]) | (p[3] & p[2] & g[1]) | (p[3] & p[2] & p[1] & g[0])
            | (p[3] & p[2] & p[1] & p[0] & cin))
    s = sum((p[i] ^ c[i]) << i for i in range(4))
    return s, cout


if __name__ == "__main__":
    for a in range(16):
        for b in range(16):
            for cin in (0, 1):
                s, co = cla4(a, b, cin)
                assert s + 16 * co == a + b + cin
    print("carry-lookahead adder correct on all 512 inputs")
