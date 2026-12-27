"""Spring-bed energy: how deep a jumper sinks and the peak force on the springs."""
import math

def max_depth(mass: float, drop: float, k: float, g: float = 9.81) -> float:
    """Depth d from m*g*(drop+d) = 0.5*k*d^2 (positive root)."""
    mg = mass * g
    return (mg + math.sqrt(mg * mg + 2 * k * mg * drop)) / k

def peak_force(mass: float, drop: float, k: float) -> float:
    return k * max_depth(mass, drop, k)

if __name__ == "__main__":
    for drop in (0.2, 0.5, 1.0):
        d = max_depth(60, drop, 20000)
        print(f"drop {drop} m: sink {d:.3f} m, peak force {peak_force(60, drop, 20000):.0f} N ({peak_force(60, drop, 20000)/(60*9.81):.1f} g-weights)")
