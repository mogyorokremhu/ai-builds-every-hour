"""Tiny decision helper: guess how a watermark shows up under each detection method."""
from __future__ import annotations

METHODS = {
    "watermark fluid": "dark lines appear when the stamp is laid face down in the tray",
    "light": "hold against a bright light; works on thin paper only",
    "watermark detector": "electric-lit tray, best for faint or dandy-roll marks",
    "uv": "unreliable for watermarks; use to spot fluorescent tagging instead",
}


def pick_method(thin_paper: bool, faint: bool, gummed: bool) -> str:
    """Choose the least risky method for the stamp at hand."""
    if faint:
        return "watermark detector"
    if thin_paper:
        return "light"
    if gummed:
        return "watermark detector"  # fluid could harm gum or ink
    return "watermark fluid"


if __name__ == "__main__":
    for case in [(True, False, False), (False, True, False), (False, False, True), (False, False, False)]:
        m = pick_method(*case)
        print(f"thin={case[0]!s:5} faint={case[1]!s:5} gummed={case[2]!s:5} -> {m}: {METHODS[m]}")
