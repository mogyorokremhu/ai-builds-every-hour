# bagpipes

Highland bagpipe physics and tuning, standard library only.

- `scale_frequencies.py` — just-intonation chanter scale from a chosen low-A frequency.
- `drone_beats.py` — beat rates between drones and chanter, with tuning advice.
- `bag_pressure.py` — toy bag-pressure simulation with leak, blowing and squeezing.
- `reed_cutoff.py` — toy model of the pressure at which a chanter reed starts to sound.
- `grace_note_timing.py` — gracenote durations by style and tempo.
- `chanter_hole_positions.py` — finger-hole positions along the chanter from semitone ratios.
- `drone_tuning_slide.py` — slide travel needed to raise a flat drone to target pitch.
- `bag_moisture_drift.py` — reed pitch drift as moisture builds during a session.
- `piobaireachd_ground_timing.py` — scale pibroch phrase note lengths to a total duration.
- `reed_strength_grades.py` — reed strength grade to cutoff pressure and pitch sharpness.
- `bagpipe_tune_checklist.py` — compare measured pitches to targets with correction advice.
- `march_tempo_chart.py` — BPM ranges per tune type and step timing.
- `drone_harmonics.py` — drone harmonic series and nearest harmonic to each chanter note.
- `blowing_stamina.py` — fatigue and sustainable set length by effort level.
- `tune_bar_counter.py` — tune duration from time signature, bars, tempo and repeats.
- `chanter_cents.py` — chanter notes as cents above low A and deviation from the just scale.
- `drone_reed_length.py` — reed tongue length change needed for a given pitch error.
- `blowpipe_valve_check.py` — blowpipe valve leak rate from a bag deflation timing.
- `drone_length_for_pitch.py` — quarter-wave drone air-column length for a pitch and temperature.
- `temperature_pitch_shift.py` — pitch change in cents with temperature.
- `tune_set_planner.py` — greedy tune selection for a time-limited set.
- `chanter_reed_beats.py` — beat rate and cents gap between two slightly mistuned chanters.
- `bag_volume_fill.py` — breaths needed to fill the bag from slack, allowing for leak.
- `tune_key_signature.py` — check a tune's notes against the nine-note chanter scale.
- `drone_reed_flow.py` — orifice air use of a drone reed and how long the bag lasts unblown.
- `chanter_scale_ratios.py` — Highland chanter scale in cents versus just intonation.
- `tuning_pin_drift.py` — tuning pin slide distance needed to correct a flat drone.
- `chanter_hole_gaps.py` — distances between neighbouring finger holes.
- `bag_squeeze_rate.py` — arm squeeze rate that cancels bag leak and drone air use.
- `reed_moisture_swab.py` — swab times that keep reed drift under a cents limit.
- `drone_reed_warmup.py` — drone pitch rise as the reed warms, minutes to settle within N cents.
- `chanter_low_g_sharp.py` — chanter pitch shift in cents versus bag pressure, and the reverse.
- `bag_leak_time.py` — seconds for the bag pressure to halve through a leak of given area.
