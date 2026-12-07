"""Fuse timing: when to fire each shell so bursts land on the musical beats."""
import math

G = 9.81


def apex_time(muzzle_speed: float, angle_deg: float = 90.0) -> float:
    """Time to apex in a vacuum for a shell fired at angle_deg."""
    return muzzle_speed * math.sin(math.radians(angle_deg)) / G


def launch_times(beat_times, speed):
    """Launch moments so each shell bursts at its apex exactly on a beat."""
    t = apex_time(speed)
    return [round(b - t, 3) for b in beat_times]


def main() -> None:
    bpm = 120
    beats = [4 * 60 / bpm * i for i in range(1, 6)]
    for speed in (60, 80, 100):
        print(f"speed {speed} m/s, apex after {apex_time(speed):.2f}s ->", launch_times(beats, speed))


if __name__ == "__main__":
    main()
