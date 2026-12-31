"""Tiny dichotomous key: crustose, foliose or fruticose lichen from three yes/no observations."""

def classify(flat_crust_glued: bool, leafy_lobes: bool, upright_branches: bool) -> str:
    if flat_crust_glued:
        return "crustose"
    if leafy_lobes:
        return "foliose"
    if upright_branches:
        return "fruticose"
    return "unknown (try squamulose or leprose)"

if __name__ == "__main__":
    assert classify(True, False, False) == "crustose"
    assert classify(False, True, False) == "foliose"
    assert classify(False, False, True) == "fruticose"
    assert classify(False, False, False).startswith("unknown")
    print("key ok:", classify(False, True, False))
