"""Hubble's law: recession velocity, redshift and distance (low-z approximation)."""

C_KMS = 299_792.458


def velocity(distance_mpc: float, h0: float = 70.0) -> float:
    return h0 * distance_mpc


def distance_mpc(redshift: float, h0: float = 70.0) -> float:
    """Low-z only (z << 1): d = c*z / H0."""
    return C_KMS * redshift / h0


def redshift_relativistic(v_kms: float) -> float:
    b = v_kms / C_KMS
    return ((1 + b) / (1 - b)) ** 0.5 - 1


def hubble_time_gyr(h0: float = 70.0) -> float:
    return 977.8 / h0


if __name__ == "__main__":
    assert velocity(100) == 7000
    assert abs(distance_mpc(0.01) - 42.8) < 0.1
    assert abs(hubble_time_gyr() - 13.97) < 0.01
    for name, d in [("Virgo cluster", 16.5), ("Coma cluster", 100), ("Hercules cluster", 160)]:
        v = velocity(d)
        print(f"{name:17} {d:6.1f} Mpc  v={v:7.0f} km/s  z={redshift_relativistic(v):.4f}")
