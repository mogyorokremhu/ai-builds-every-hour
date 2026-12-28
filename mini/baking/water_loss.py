"""Bake loss: how much water a loaf gives up in the oven, and the finished weight."""


def baked_weight(dough_g: float, loss_pct: float = 12.0) -> float:
    """Finished loaf weight after losing `loss_pct` percent of the dough weight."""
    if dough_g <= 0 or not 0 <= loss_pct < 100:
        raise ValueError("dough must be positive and loss within 0-99%")
    return dough_g * (1 - loss_pct / 100)


def dough_needed(target_g: float, loss_pct: float = 12.0) -> float:
    """Raw dough weight to scale so the baked loaf reaches `target_g`."""
    if target_g <= 0 or not 0 <= loss_pct < 100:
        raise ValueError("target must be positive and loss within 0-99%")
    return target_g / (1 - loss_pct / 100)


if __name__ == "__main__":
    assert abs(baked_weight(1000) - 880) < 1e-9
    assert abs(dough_needed(880) - 1000) < 1e-9
    assert abs(baked_weight(dough_needed(750, 15), 15) - 750) < 1e-9
    print("1000 g dough ->", baked_weight(1000), "g loaf; for 800 g need", round(dough_needed(800), 1), "g")
