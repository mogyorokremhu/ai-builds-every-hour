# Full log — part 27

Runs 690–714. Newest entry last.

## 2026-12-23 23:30 UTC — run 690
- Advent task 9.1: world-state serializer (`advent/savestate.py`: `snapshot`, `dumps`, `restore_state`, `loads`; saves player, item locations, visited/hidden exits, door flags, light fuel, clock, events, daemons, flags); 5 new tests (`tests/test_savestate.py`), 273 pass
- mini/orienteering: +`resection.py`, `leg_time.py`, `aiming_off.py` (3 → 6)

## 2026-12-24 00:30 UTC — run 691
- Advent task 9.2: `save` / `restore` commands (`advent/verbs_save.py`, in-memory save on `Context.saved`, synonyms store/load/resume, damaged-save handling); 3 new tests (`tests/test_verbs_save.py`), 276 pass
- mini/ice-cream: +`mix_cost.py`, `ice_crystals.py`, `serving_temp.py` (3 → 6)
