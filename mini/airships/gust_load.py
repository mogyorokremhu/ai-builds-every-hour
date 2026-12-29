"""Gust load factor on an airship hull: sudden vertical gust adds lift/drag stress (Pratt-style estimate)."""
import math


def gust_load_factor(gust_ms: float, airspeed_ms: float, lift_slope: float = 2.0, wing_loading: float = 25.0, rho: float = 1.2) -> float:
    """Incremental load factor dn = rho*V*Ke*Ude*a / (2*W/S); a is lift-curve slope per rad."""
    if airspeed_ms <= 0 or wing_loading <= 0:
        raise ValueError("airspeed and wing_loading must be > 0")
    return rho * airspeed_ms * gust_ms * lift_slope / (2 * wing_loading)


def max_safe_gust(limit_dn: float, airspeed_ms: float, **kw) -> float:
    """Largest gust (m/s) that stays within an incremental load factor limit."""
    return limit_dn / gust_load_factor(1.0, airspeed_ms, **kw)


if __name__ == "__main__":
    for v in (15, 25, 35):
        print(f"{v} m/s: 5 m/s gust -> dn {gust_load_factor(5, v):.2f}; safe gust at dn 0.5 = {max_safe_gust(0.5, v):.1f} m/s")
