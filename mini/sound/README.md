# sound

WAV generators using only the standard library (`wave`, `struct`, `math`).

- `tones.py` — sine/square/saw/triangle tone to a WAV file.
- `melody.py` — render note-name scores (`C4 E4 G4:2 R`) to audio; plays Twinkle Twinkle.
- `chord.py` — mix major, minor and dominant-7th chords into one file.
- `envelope.py` — ADSR amplitude envelopes: a plucked note and a slow pad note.
- `noise.py` — white, brown (random walk) and rain-like noise.
- `arpeggio.py` — plucked minor-pentatonic arpeggio up and down.
- `vibrato.py` — sine tone with LFO pitch vibrato.
- `sweep.py` — exponential chirp from low to high frequency.
- `drum_beat.py` — synthesized kick/snare/hi-hat loop.
- `fm_bell.py` — FM synthesis bell with a decaying modulator.
- `stereo_pan.py` — stereo tone that pans left and right with equal-power gain.
- `bitcrush.py` — bit-depth and sample-rate reduction of a sweeping saw.
- `square_pwm.py` — square wave with a sweeping pulse-width (duty cycle).
- `karplus_strong.py` — plucked-string synthesis with a delay-line average.
- `tremolo.py` — LFO amplitude modulation of a C major chord.
- `flanger.py` — LFO-swept short delay mixed with a saw wave, with interpolated delay reads.
- `echo.py` — feedback echo with decaying repeats on a plucked note.
- `beating.py` — two close frequencies make audible amplitude beats.
- `reverse_reverb.py` — time-reversed plucks that swell into their attack.
- `ring_mod.py` — ring modulation of a tone by two carriers for metallic sidebands.
- `shepard_tone.py` — endlessly rising Shepard-tone illusion from octave-spaced sines.
- `wobble_bass.py` — saw bass through a low-pass filter whose cutoff is swept by an LFO.
- `detune_supersaw.py` — seven detuned saws summed into a thick supersaw tone.
- `wavetable.py` — wavetable oscillator morphing sine → triangle → square with interpolation.
- `chorus.py` — three LFO-modulated delay taps thicken a saw wave.
- `portamento.py` — sine glides smoothly between notes.
- `additive.py` — clarinet-like tone from odd harmonics.
- `tape_stop.py` — a saw chord decelerates and pitch-drops to a halt like a stopping tape.
- `bell_chime.py` — inharmonic decaying partials make a four-note bell chime.
- `sidechain_pump.py` — a pad ducks on every kick for the classic pumping EDM feel.
- `formant_vowels.py` — resonator filters turn a glottal pulse into the vowels A, E, I, O, U.
- `granular_cloud.py` — hundreds of tiny windowed sine grains bloom into a shimmering cloud.
- `waveshaper.py` — tanh soft clipping plus a Chebyshev polynomial add harmonics to a sine.
- `haas_effect.py` — a few milliseconds of delay on one channel steers a mono tone left or right.
- `comb_filter.py` — a delayed copy of noise carves evenly spaced notches; shorter delays spread them wider.
- `bouncing_ball.py` — thuds that speed up and rise in pitch as each bounce loses energy.
