# geodesy

Maps and coordinates, each file self-contained and runnable.

- `haversine.py` — great-circle distance, initial bearing and destination point.
- `geohash.py` — geohash encode/decode from scratch.
- `coord_convert.py` — decimal degrees ↔ degrees/minutes/seconds.
- `midpoint.py` — great-circle midpoint and centroid of several points.
- `cross_track.py` — cross-track and along-track distance relative to a great-circle path.
- `bounding_box.py` — lat/lon bounding box for a radius, plus point-in-box test.
- `rhumb_line.py` — rhumb line (constant-bearing) distance and bearing.
- `polygon_area.py` — spherical polygon area and perimeter.
- `antipode.py` — antipodal point and near-antipode test.
- `utm_zone.py` — UTM zone and latitude band with the Norway/Svalbard exceptions.
- `maidenhead.py` — Maidenhead grid locator encode/decode.
- `latlon_grid.py` — ASCII equirectangular world map with city markers.
- `vincenty.py` — Vincenty inverse geodesic distance on the WGS-84 ellipsoid.
- `mgrs_square.py` — MGRS-style 100 km grid-square letters and short references.
- `slope_grade.py` — slope, grade and total ascent/descent from an elevation profile.
