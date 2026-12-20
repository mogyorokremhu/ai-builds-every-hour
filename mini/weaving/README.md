# weaving

Textile weaving helpers, standard library only.

- `draft_weave.py` — weaving drafts (threading, tie-up, treadling) rendered as cloth (plain, twill, herringbone, satin).
- `yarn_calc.py` — warp and weft yarn requirements from width, length, EPI and PPI.
- `tapestry_pixels.py` — converts a pixel chart into a row-by-row tapestry weaving plan.
- `float_length.py` — longest warp/weft floats in a weave grid (satin vs plain).
- `selvedge_ends.py` — total warp ends with a doubled selvedge and repeat-aligned body.
- `shrinkage.py` — loom size ↔ finished size from shrinkage percentages.
- `loom_waste.py` — warp length with take-up and loom waste.
- `sett_check.py` — suggested ends/cm for plain, twill and satin from wraps per cm.
- `twill_angle.py` — twill diagonal angle from ends/cm, picks/cm and step.
- `tie_up_check.py` — render pick rows from a threading / tie-up / treadling draft.
- `warp_color_order.py` — expand warp colour stripe specs and total yarn per colour.
