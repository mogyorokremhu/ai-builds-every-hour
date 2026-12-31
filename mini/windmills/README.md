# windmills

Wind-turbine physics.

- `betz_limit.py` — wind power formula and the 16/27 Betz limit.
- `tip_speed.py` — tip-speed ratio and rotor RPM for different blade counts.
- `weibull_wind.py` — annual energy from a Weibull wind distribution and a power curve.
- `capacity_factor.py` — capacity factor from an idealised power curve and a wind-speed histogram.
- `wake_spacing.py` — Jensen wake model: power loss for turbines spaced N rotor diameters apart.
- `yaw_error.py` — cos³ power loss and annual energy lost to yaw misalignment.
- `rotor_swept_area.py` — swept area, wind power density and specific power of a rotor.
- `hub_height_shear.py` — power-law wind shear: speed at hub height and the shear exponent from two readings.
- `cut_in_cut_out.py` — piecewise power curve with cut-in, rated and cut-out speeds.
- `solidity.py` — rotor solidity and a rule-of-thumb design tip-speed ratio by blade count.
- `air_density.py` — air density from temperature and altitude, and the resulting power ratio.
- `rotor_inertia_spinup.py` — blade/rotor inertia and time to spin up to a target RPM.
- `blade_tip_speed_noise.py` — rule-of-thumb noise change (50 log10) with tip speed.
- `turbine_spacing_array_loss.py` — Jensen wake deficit and power fraction of a turbine row.
- `gust_factor.py` — peak gust speed from mean speed and turbulence intensity.
