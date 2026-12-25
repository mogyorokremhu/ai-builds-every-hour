"""Cantor set as an L-system: A -> ABA, B -> BBB. Prints the bars and the remaining length."""
from expand import expand


def bars(n: int) -> str:
    """Generation n as a bar line: A = solid, B = gap."""
    return expand("A", {"A": "ABA", "B": "BBB"}, n).replace("A", "#").replace("B", " ")


def measure(n: int) -> tuple[int, int]:
    """(solid cells, total cells) at generation n."""
    s = expand("A", {"A": "ABA", "B": "BBB"}, n)
    return s.count("A"), len(s)


def main() -> None:
    for g in range(5):
        print(f"{g}: |{bars(g)}|")
    print()
    for g in range(8):
        a, t = measure(g)
        print(f"gen {g}: {a:>5}/{t:<5} = {a / t:.4f}  (2/3)^g = {(2 / 3) ** g:.4f}")
    print("Dimension = log 2 / log 3 =", round(__import__("math").log(2) / __import__("math").log(3), 4))


if __name__ == "__main__":
    main()
