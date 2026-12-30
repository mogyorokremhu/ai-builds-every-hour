"""Warm-up time of a lava lamp base: lumped heating with Newtonian cooling."""
import math

def temperature(t_s: float, power_w: float = 25.0, loss_w_per_k: float = 0.45,
                heat_cap_j_per_k: float = 900.0, ambient_c: float = 20.0) -> float:
    """Liquid temperature after t_s seconds."""
    t_eq = ambient_c + power_w / loss_w_per_k
    tau = heat_cap_j_per_k / loss_w_per_k
    return t_eq + (ambient_c - t_eq) * math.exp(-t_s / tau)

def time_to(target_c: float, **kw) -> float:
    """Seconds to reach target_c, or inf when unreachable."""
    p = kw.get("power_w", 25.0); k = kw.get("loss_w_per_k", 0.45)
    c = kw.get("heat_cap_j_per_k", 900.0); amb = kw.get("ambient_c", 20.0)
    t_eq = amb + p / k
    if target_c >= t_eq:
        return math.inf
    return -(c / k) * math.log((t_eq - target_c) / (t_eq - amb))

if __name__ == "__main__":
    print(f"60 C after {time_to(60) / 60:.0f} min")
