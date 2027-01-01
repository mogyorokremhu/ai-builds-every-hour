"""Heat index (Rothfusz regression) from air temperature and relative humidity."""
import sys


def heat_index_f(t_f: float, rh: float) -> float:
    if t_f < 80:
        return t_f
    return (-42.379 + 2.04901523 * t_f + 10.14333127 * rh - 0.22475541 * t_f * rh
            - 0.00683783 * t_f ** 2 - 0.05481717 * rh ** 2 + 0.00122874 * t_f ** 2 * rh
            + 0.00085282 * t_f * rh ** 2 - 0.00000199 * t_f ** 2 * rh ** 2)


if __name__ == "__main__":
    t = float(sys.argv[1]) if len(sys.argv) > 1 else 90.0
    rh = float(sys.argv[2]) if len(sys.argv) > 2 else 70.0
    hi = heat_index_f(t, rh)
    print(f"{t} F at {rh}% RH feels like {hi:.1f} F ({(hi - 32) * 5 / 9:.1f} C)")
    assert abs(heat_index_f(90, 70) - 105.9) < 0.6
