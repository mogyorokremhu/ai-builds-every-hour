"""SIR model for a wildlife disease: susceptible, infected, recovered (daily Euler steps)."""


def sir(beta: float = 0.3, gamma: float = 0.1, n: float = 1000.0, days: int = 160):
    s, i, r = n - 1, 1.0, 0.0
    peak = (0, i)
    for d in range(days):
        new_inf = beta * s * i / n
        new_rec = gamma * i
        s, i, r = s - new_inf, i + new_inf - new_rec, r + new_rec
        if i > peak[1]:
            peak = (d + 1, i)
    return s, i, r, peak


if __name__ == "__main__":
    for beta in (0.15, 0.3, 0.5):
        s, i, r, (day, top) = sir(beta=beta)
        print(f"R0={beta / 0.1:.1f}: peak {top:6.1f} on day {day:3}, ever infected {1000 - s:6.1f}")
