# traffic

Road traffic models, standard library only.

- `nasch.py` — Nagel-Schreckenberg ring road, printed as a space-time diagram (`python nasch.py 0.3`).
- `fundamental_diagram.py` — flow vs density curve for the NaSch model.
- `traffic_light_cycle.py` — uniform delay at a signal and Webster's optimal cycle length.
- `braking_distance.py` — reaction + braking stopping distance, dry vs wet road.
- `gap_acceptance.py` — mean wait for a usable gap at a priority junction (Adams' formula vs simulation).
- `shockwave.py` — LWR/Greenshields shockwave speed between two densities.
- `flow_conservation.py` — flow = density x speed and bottleneck queue growth.
- `mm1_toll_booth.py` — M/M/1 toll booth utilisation, queue length and wait.
- `roundabout_capacity.py` — single-lane roundabout entry capacity vs circulating flow.
- `green_wave.py` — signal offsets that let a platoon at a set speed hit successive greens.
- `merge_zipper.py` — zipper vs early merge throughput in a simple lane-merge simulation.
- `ramp_metering.py` — on-ramp release rate from spare freeway capacity.
