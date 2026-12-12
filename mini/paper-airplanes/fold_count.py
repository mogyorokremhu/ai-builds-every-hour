"""Count creases and layers for a simple dart: each fold doubles the layers at the nose."""


def layers_after(folds: int) -> int:
    return 2 ** folds


def dart_plan() -> list[tuple[str, int]]:
    """(step, cumulative nose layers) for the classic dart."""
    steps = ["centre crease", "fold corners to centre", "fold edges to centre", "fold in half", "fold wings down"]
    layers, plan = 1, []
    for s in steps:
        if s in ("fold corners to centre", "fold edges to centre", "fold in half"):
            layers *= 2
        plan.append((s, layers))
    return plan


def main() -> None:
    assert layers_after(3) == 8
    for step, n in dart_plan():
        print(f"{step:<26} layers at nose: {n}")
    assert dart_plan()[-1][1] == 8


if __name__ == "__main__":
    main()
