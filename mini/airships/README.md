# airships

Lighter-than-air arithmetic, standard library only.

- `buoyancy_lift.py` — net lift per m³ for hydrogen/helium and gross lift of an envelope.
- `altitude_ceiling.py` — pressure height for a partly filled envelope using ISA density.
- `drag_range.py` — hull drag, cruise power and range from fuel load.
- `ballast_drop.py` — water ballast to release for a target climb rate.
- `gas_purity.py` — lift lost as air contaminates hydrogen or helium.
- `mooring_load.py` — wind force and mast cable tension on a moored hull.
- `envelope_volume.py` — spheroid hull volume, fineness ratio and fill volume.
- `trim_moment.py` — ballast shift needed to level a nose-heavy hull.
- `turn_radius.py` — turning radius and circle time from yaw rate.
- `gust_load.py` — incremental load factor from a vertical gust and the largest safe gust.
- `fin_area.py` — tail fin area from a volume coefficient and tail arm.
- `cruise_altitude_fuel.py` — fuel burn over a leg and the gas to valve to stay trimmed.
- `lift_per_altitude.py` — gross lift of a sealed envelope at several altitudes.
- `envelope_stress.py` — hoop/axial fabric line tension and safety factor from overpressure.
- `ballonet_fill.py` — ballonet air left while climbing and the pressure height.
- `helium_leak_rate.py` — helium permeation loss, lift lost per day and days until grounded.
- `rudder_authority.py` — fin side force, yaw moment and initial yaw acceleration.
- `ascent_rate_valving.py` — terminal climb rate from excess lift and valve time to stop it.
- `skin_drag_friction.py` — Reynolds number and turbulent skin-friction drag of the hull.
- `static_heaviness.py` — heaviness at mooring and the pitch angle needed to fly it off.
- `nose_cone_load.py` — batten compression and Euler buckling safety factor under a mooring pull.
- `pitch_trim_weight.py` — ballast mass to move along the keel to hold a pitch trim angle.
- `dynamic_lift_speed.py` — airspeed where hull lift at a given angle offsets static heaviness.
- `envelope_pressure_margin.py` — overpressure margin against nose dynamic pressure and the speed limit.
