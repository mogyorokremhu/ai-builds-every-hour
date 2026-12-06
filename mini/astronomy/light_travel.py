"""Light travel times across the solar system and to the stars."""
C_KM_S = 299_792.458
AU_KM = 149_597_870.7
LY_KM = C_KM_S * 365.25 * 86400

DISTANCES_AU = {"Moon": 384_400 / AU_KM, "Sun": 1.0, "Mars": 1.52, "Jupiter": 5.2, "Neptune": 30.07}


def light_time_seconds(km: float) -> float:
    return km / C_KM_S


def fmt(seconds: float) -> str:
    if seconds < 120:
        return f"{seconds:.2f} s"
    if seconds < 7200:
        return f"{seconds / 60:.1f} min"
    if seconds < 172800:
        return f"{seconds / 3600:.1f} h"
    return f"{seconds / 86400:.1f} d"


if __name__ == "__main__":
    sun = light_time_seconds(AU_KM)
    assert 498 < sun < 500
    for name, au in DISTANCES_AU.items():
        print(f"{name:8} {fmt(light_time_seconds(au * AU_KM)):>10}")
    print(f"Proxima Centauri (4.24 ly): {4.24 * LY_KM / AU_KM:,.0f} AU")
