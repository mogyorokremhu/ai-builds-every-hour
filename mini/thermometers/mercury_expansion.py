"""How far a mercury column rises in a thermometer capillary as temperature increases."""
import math

BETA_HG = 1.81e-4  # volumetric expansion of mercury per kelvin


def column_rise_mm(bulb_volume_mm3: float, bore_diameter_mm: float, delta_t: float) -> float:
    """Rise of the mercury column (mm), ignoring glass expansion."""
    area = math.pi * (bore_diameter_mm / 2) ** 2
    return bulb_volume_mm3 * BETA_HG * delta_t / area


if __name__ == "__main__":
    for dt in (1, 5, 10, 42):
        print(f"bulb 150 mm3, bore 0.2 mm, +{dt:>2} K -> {column_rise_mm(150, 0.2, dt):7.1f} mm")
