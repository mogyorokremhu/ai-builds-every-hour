"""Mealy machine: outputs on transitions. Run: python mealy_machine.py"""
from __future__ import annotations


class Mealy:
    def __init__(self, start, delta):
        self.start, self.delta = start, delta  # delta[(state, in)] = (next, out)

    def run(self, word: str) -> str:
        s, out = self.start, []
        for ch in word:
            s, o = self.delta[(s, ch)]
            out.append(o)
        return "".join(out)


def serial_adder() -> Mealy:
    """Adds two binary numbers fed LSB first as pair symbols like 'ab'."""
    delta = {}
    for carry in (0, 1):
        for a in (0, 1):
            for b in (0, 1):
                t = a + b + carry
                delta[(carry, f"{a}{b}")] = (t // 2, str(t % 2))
    return Mealy(0, delta)


if __name__ == "__main__":
    m = serial_adder()
    # 6 + 7 = 13 -> LSB first: 6=011, 7=111, pad one zero pair
    pairs = ["01", "11", "11", "00"]
    print("".join(reversed(m.run(pairs))), "(expected 1101)")
