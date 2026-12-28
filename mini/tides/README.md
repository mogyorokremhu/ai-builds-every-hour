# tides

Tide and lunar-cycle arithmetic, standard library only.

- `harmonic_tide.py` — sum-of-constituents tide height prediction (M2, S2, N2, K1, O1) as an ASCII chart.
- `spring_neap.py` — spring/neap cycle from the beat between M2 and S2, with moon-phase mapping.
- `tidal_window.py` — find the time windows when a tide is high enough for a boat to cross a bar.
- `tide_table.py` — daily table of high/low water times and heights from M2 + S2.
- `rule_of_twelfths.py` — 1-2-3-3-2-1 rule of twelfths for height between low and high water.
- `tide_clock.py` — high-water times drifting ~50 minutes later each day.
- `tide_range.py` — classify tidal range as micro/meso/macro/mega-tidal (Davies).
- `tide_height_at.py` — cosine interpolation of height between a low and high water, and time-to-height.
- `anchor_depth.py` — depth under the keel, grounding check at low water, and anchor scope length.
- `tidal_stream.py` — tidal stream rate profile by hour after slack, spring/neap interpolation, set distance.
- `tide_gauge_filter.py` — despike plus moving-average filter for a noisy synthetic tide-gauge series.
- `tidal_energy.py` — barrage energy and mean power from basin area and tidal range.
- `tide_bore.py` — when a tidal bore forms, its front speed and travel time up a river.
- `tide_pole_marks.py` — convert tide-pole readings to chart-datum height, painted marks and trend.
- `lunitidal_interval.py` — high water predicted from moon transit plus the port's lunitidal interval.
