"""Flow = density x speed; check conservation across a lane drop (bottleneck)."""


def downstream_density(flow_vph: float, speed_kmh: float) -> float:
    """Density (veh/km) given flow (veh/h) and space-mean speed (km/h)."""
    return flow_vph / speed_kmh


def bottleneck_queue_growth(arrival_vph: float, capacity_vph: float, minutes: float) -> float:
    """Vehicles accumulated in a queue after `minutes` when arrivals exceed capacity."""
    return max(0.0, arrival_vph - capacity_vph) * minutes / 60.0


if __name__ == "__main__":
    print(f"1800 veh/h at 90 km/h -> {downstream_density(1800, 90):.1f} veh/km")
    for m in (5, 15, 30):
        print(f"{m:2d} min of 2400 veh/h into 2000 veh/h capacity: queue {bottleneck_queue_growth(2400, 2000, m):.0f} veh")
