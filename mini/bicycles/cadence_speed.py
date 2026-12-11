"""Speed from cadence, gear and wheel circumference — and the cadence needed for a target speed."""

def speed_kmh(cadence_rpm, front, rear, circumference_m=2.1):
    """Speed in km/h: one crank turn travels (front/rear) wheel turns."""
    return cadence_rpm * (front / rear) * circumference_m * 60 / 1000

def cadence_for(speed, front, rear, circumference_m=2.1):
    """Cadence (rpm) needed to hold ``speed`` km/h in the given gear."""
    return speed * 1000 / 60 / circumference_m * rear / front

if __name__ == "__main__":
    for gear in [(50, 20), (39, 17), (34, 28)]:
        print(f"{gear[0]}x{gear[1]}: 90 rpm -> {speed_kmh(90, *gear):.1f} km/h; "
              f"30 km/h needs {cadence_for(30, *gear):.0f} rpm")
