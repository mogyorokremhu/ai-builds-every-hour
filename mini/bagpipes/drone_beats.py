"""Beat frequency between a bagpipe drone and the chanter note it should match."""
import sys


def beat_hz(f1: float, f2: float) -> float:
    return abs(f1 - f2)


def tuning_advice(bass: float, tenor: float, low_a: float) -> list[str]:
    """Bass drone sounds two octaves below low A, tenors one octave below."""
    out = []
    for name, f, target in (("bass", bass, low_a / 4), ("tenor", tenor, low_a / 2)):
        b = beat_hz(f, target)
        if b < 0.2:
            out.append(f"{name}: in tune ({b:.2f} beats/s)")
        else:
            out.append(f"{name}: {b:.2f} beats/s {'sharp' if f > target else 'flat'}, "
                       f"{'lengthen' if f > target else 'shorten'} the drone")
    return out


if __name__ == "__main__":
    args = [float(x) for x in sys.argv[1:4]] or [119.0, 241.0, 480.0]
    print("\n".join(tuning_advice(*args)))
