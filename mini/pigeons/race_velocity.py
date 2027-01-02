"""Pigeon race results: velocity in m/min from release time, arrival time and distance."""


def velocity(distance_km, release_hms, arrival_hms):
    def secs(t):
        h, m, s = map(int, t.split(":"))
        return h * 3600 + m * 60 + s
    dt = secs(arrival_hms) - secs(release_hms)
    if dt <= 0:
        raise ValueError("arrival must be after release")
    return distance_km * 1000 / (dt / 60)


if __name__ == "__main__":
    entries = {"Blue-12": "11:42:10", "Red-7": "11:39:55", "Grey-3": "11:45:31"}
    ranked = sorted(((velocity(312.4, "07:00:00", t), n) for n, t in entries.items()), reverse=True)
    for i, (v, n) in enumerate(ranked, 1):
        print(f"{i}. {n:8} {v:7.2f} m/min")
