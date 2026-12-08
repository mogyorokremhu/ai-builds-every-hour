"""Double pendulum with RK4; shows sensitive dependence on initial conditions."""
import math

G = 9.81


def deriv(s, m1=1.0, m2=1.0, l1=1.0, l2=1.0):
    t1, w1, t2, w2 = s
    d = t1 - t2
    den = 2 * m1 + m2 - m2 * math.cos(2 * d)
    a1 = (-G * (2 * m1 + m2) * math.sin(t1) - m2 * G * math.sin(t1 - 2 * t2)
          - 2 * math.sin(d) * m2 * (w2 ** 2 * l2 + w1 ** 2 * l1 * math.cos(d))) / (l1 * den)
    a2 = (2 * math.sin(d) * (w1 ** 2 * l1 * (m1 + m2) + G * (m1 + m2) * math.cos(t1)
          + w2 ** 2 * l2 * m2 * math.cos(d))) / (l2 * den)
    return (w1, a1, w2, a2)


def rk4(s, dt):
    k1 = deriv(s)
    k2 = deriv([x + dt / 2 * k for x, k in zip(s, k1)])
    k3 = deriv([x + dt / 2 * k for x, k in zip(s, k2)])
    k4 = deriv([x + dt * k for x, k in zip(s, k3)])
    return [x + dt / 6 * (a + 2 * b + 2 * c + d) for x, a, b, c, d in zip(s, k1, k2, k3, k4)]


def energy(s):
    t1, w1, t2, w2 = s
    ke = w1 ** 2 + 0.5 * w2 ** 2 + w1 * w2 * math.cos(t1 - t2)
    pe = -G * (2 * math.cos(t1) + math.cos(t2))
    return ke + pe


if __name__ == "__main__":
    a = [math.radians(120), 0, math.radians(-10), 0]
    b = [a[0] + 1e-9, 0, a[2], 0]
    e0, dt = energy(a), 0.001
    for step in range(1, 20001):
        a, b = rk4(a, dt), rk4(b, dt)
        if step % 4000 == 0:
            print(f"t={step * dt:5.1f}s  separation {abs(a[0] - b[0]):.3e} rad  energy drift {energy(a) - e0:+.2e}")
