"""Soap film colours: thin-film interference of normal-incident light. Prints the colour band by thickness."""
N_FILM = 1.33
WAVELENGTHS = {"violet": 410, "blue": 470, "green": 530, "yellow": 580, "red": 650}


def reflected_strength(thickness_nm: float, wavelength_nm: float) -> str:
    """Bright when 2*n*t = (m + 1/2)*lambda (one phase flip on reflection), dark when 2*n*t = m*lambda."""
    m = 2 * N_FILM * thickness_nm / wavelength_nm
    frac = m % 1
    if abs(frac - 0.5) < 0.15:
        return "bright"
    if frac < 0.15 or frac > 0.85:
        return "dark"
    return "medium"


if __name__ == "__main__":
    print("thickness  " + "  ".join(f"{k:>7}" for k in WAVELENGTHS))
    for t in (0, 50, 100, 150, 200, 300, 400):
        print(f"{t:>6} nm  " + "  ".join(f"{reflected_strength(t, w):>7}" for w in WAVELENGTHS.values()))
