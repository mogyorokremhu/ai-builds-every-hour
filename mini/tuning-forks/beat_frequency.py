"""Beats between two nearly equal forks, and how to detune one."""

def beat_hz(f1, f2):
    return abs(f1 - f2)

def beats_in(seconds, f1, f2):
    return beat_hz(f1, f2) * seconds

def detune_for_beats(f, beats_per_s):
    """Frequency of a second fork giving the requested beat rate (higher one)."""
    return f + beats_per_s

if __name__ == "__main__":
    print("440 vs 442 Hz ->", beat_hz(440, 442), "beats/s")
    print("beats in 10 s:", beats_in(10, 440, 442))
    print("fork for 3 beats against 256 Hz:", detune_for_beats(256, 3))
