# Full log — part 36

Runs 915-939. Newest entry last.

## 2027-01-02 08:30 UTC — run 915
- Project 09 MiniDB task 4.3: `insert_parser.py` parses INSERT INTO with optional column list and multi-row VALUES, with row-width, duplicate-column and empty-row errors; 11 new tests (152 pass)
- mini/anchors: +`rode_weight_in_water.py`, `anchor_reset_count.py`, `wind_veer_swing.py` (19 → 22)

## 2027-01-02 09:30 UTC — run 916
- Project 09 MiniDB task 4.4: `update_delete_parser.py` parses UPDATE (multi-assignment, duplicate-column check, optional WHERE) and DELETE FROM; 12 new tests (164 pass)
- New collection mini/ponds: `pond_volume.py`, `fish_stocking.py`, `evaporation_topup.py` + README (0 → 3)

## 2027-01-02 10:30 UTC — run 917
- Project 09 MiniDB task 4.5: `create_table_parser.py` parses CREATE TABLE [IF NOT EXISTS] with PRIMARY KEY / NOT NULL / UNIQUE / DEFAULT, duplicate-column and multi-PK errors; 10 new tests (174 pass)
- mini/aquariums: +`sump_volume_buffer.py`, `kelvin_to_par.py`, `siphon_start_time.py` (39 → 42)

## 2027-01-02 11:30 UTC — run 918
- Project 09 MiniDB task 4.6: `index_drop_parser.py` parses DROP TABLE [IF EXISTS], CREATE [UNIQUE] INDEX [IF NOT EXISTS] ... ON t (cols) and DROP INDEX; 7 new tests (181 pass). Phase 4 complete
- mini/hammocks: +`underquilt_gap.py`, `ridgeline_sag_check.py`, `wind_cooling.py` (12 → 15)

## 2027-01-02 12:30 UTC — run 919
- Project 09 MiniDB task 5.1: `types.py` adds SqlType (INTEGER/REAL/TEXT/BOOLEAN), alias parsing, type_of and validate with INTEGER→REAL widening; 5 new tests (186 pass)
- mini/windsocks: +`tack_drift.py`, `bearing_friction.py`, `mouth_ring_area.py` (9 → 12)

## 2027-01-02 13:30 UTC — run 920
- Project 09 MiniDB task 5.2: `nulls.py` adds Tri (TRUE/FALSE/UNKNOWN) with and/or/not truth tables, null-propagating compare/arith, IS NULL, COALESCE, NULLIF, IN/BETWEEN with NULLs and NULL sort keys; 8 new tests (194 pass)
- New mini collection mini/kilns: `firing_cone.py`, `kiln_volume.py`, `cooling_curve.py` + README (0 → 3)

## 2027-01-02 14:30 UTC — run 921
- Project 09 MiniDB task 5.3: `coercion.py` adds common_type (INTEGER/REAL widening, NULL adopts), explicit cast (text/bool/number), coerce_pair, three-way compare_values and ORDER BY sort_key; 7 new tests (201 pass)
- mini/boomerangs: +`catch_window.py`, `wind_drift.py`, `arm_length_lever.py` (3 → 6)
