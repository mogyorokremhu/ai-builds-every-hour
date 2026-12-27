"""Relativistic Doppler shift of a spectral line from radial velocity."""
import math

C = 299_792.458  # km/s


def observed_wavelength(rest_nm: float, v_kms: float) -> float:
    """v > 0 means receding (redshift)."""
    beta = v_kms / C
    return rest_nm * math.sqrt((1 + beta) / (1 - beta))


def radial_velocity(rest_nm: float, observed_nm: float) -> float:
    r = (observed_nm / rest_nm) ** 2
    return C * (r - 1) / (r + 1)


if __name__ == "__main__":
    h_alpha = 656.28
    obs = observed_wavelength(h_alpha, 300)
    assert abs(radial_velocity(h_alpha, obs) - 300) < 1e-6
    assert observed_wavelength(h_alpha, -300) < h_alpha
    print(f"H-alpha at +300 km/s: {obs:.3f} nm (shift {obs - h_alpha:+.3f})")
    print(f"observed 657.0 nm -> {radial_velocity(h_alpha, 657.0):.1f} km/s")
