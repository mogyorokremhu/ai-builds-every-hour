"""Ruling gradient: maximum train load a locomotive can start on a grade."""
G = 9.81


def max_load_tonnes(tractive_kn: float, loco_t: float, gradient_permille: float,
                    resistance_n_per_t: float = 40.0) -> float:
    """Trailing tonnes at constant speed on the given gradient (per mille)."""
    per_tonne_n = resistance_n_per_t + G * gradient_permille  # N per tonne
    total_t = tractive_kn * 1000 / per_tonne_n
    return max(0.0, total_t - loco_t)


if __name__ == "__main__":
    for g in (0, 5, 10, 20, 30):
        print(f"1:{1000/g:>6.0f}" if g else "  level", f"{g:>3} permille -> {max_load_tonnes(300, 90, g):7.0f} t trailing")
