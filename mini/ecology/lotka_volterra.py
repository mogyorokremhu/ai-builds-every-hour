"""Lotka-Volterra predator-prey model integrated with RK4, plotted as ASCII."""


def deriv(x: float, y: float, a=1.0, b=0.1, c=1.5, d=0.075) -> tuple[float, float]:
    """Return (dx/dt, dy/dt): prey x, predators y."""
    return a * x - b * x * y, d * x * y - c * y


def rk4(x: float, y: float, dt: float) -> tuple[float, float]:
    k1 = deriv(x, y)
    k2 = deriv(x + dt / 2 * k1[0], y + dt / 2 * k1[1])
    k3 = deriv(x + dt / 2 * k2[0], y + dt / 2 * k2[1])
    k4 = deriv(x + dt * k3[0], y + dt * k3[1])
    return (x + dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]),
            y + dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]))


def simulate(x0=10.0, y0=5.0, dt=0.01, steps=2500):
    out, x, y = [(x0, y0)], x0, y0
    for _ in range(steps):
        x, y = rk4(x, y, dt)
        out.append((x, y))
    return out


def main() -> None:
    traj = simulate()
    sample = traj[::100]
    top = max(max(p) for p in sample)
    for i, (x, y) in enumerate(sample):
        row = [" "] * 61
        row[int(x / top * 60)] = "r"
        row[int(y / top * 60)] = "P" if row[int(y / top * 60)] == " " else "*"
        print(f"t={i:2d} |{''.join(row)}")
    print("r = prey (rabbits), P = predators, * = overlap")


if __name__ == "__main__":
    main()
