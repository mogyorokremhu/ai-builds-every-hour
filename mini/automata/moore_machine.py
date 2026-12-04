"""Moore machine: outputs depend on state only. Run: python moore_machine.py"""
from __future__ import annotations


class Moore:
    def __init__(self, start, output, delta):
        self.start, self.output, self.delta = start, output, delta

    def run(self, word: str) -> str:
        s = self.start
        out = [self.output[s]]
        for ch in word:
            s = self.delta[(s, ch)]
            out.append(self.output[s])
        return "".join(out)


def mod3_counter() -> Moore:
    """Outputs the running value (mod 3) of a binary number read MSB first."""
    delta = {(r, b): (r * 2 + int(b)) % 3 for r in range(3) for b in "01"}
    return Moore(0, {0: "0", 1: "1", 2: "2"}, delta)


if __name__ == "__main__":
    m = mod3_counter()
    for w in ("110", "1011", "111111"):
        print(w, "->", m.run(w))
