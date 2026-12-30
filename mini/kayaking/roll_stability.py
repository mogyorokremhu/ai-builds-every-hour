"""Initial stability of a kayak: metacentric height GM from beam, draft and loaded mass (box-hull approximation)."""
import sys

def metacentric_height(beam_m: float, draft_m: float, kg_m: float) -> float:
    """GM = KB + BM - KG for a rectangular waterplane of length-independent form (BM = B^2 / (12 T))."""
    kb = draft_m / 2
    bm = beam_m ** 2 / (12 * draft_m)
    return kb + bm - kg_m

if __name__ == "__main__":
    beam, draft, kg = (float(x) for x in (sys.argv[1:4] or ["0.58", "0.12", "0.25"]))
    gm = metacentric_height(beam, draft, kg)
    print(f"GM = {gm:.3f} m -> {'stable' if gm > 0 else 'unstable'}")
