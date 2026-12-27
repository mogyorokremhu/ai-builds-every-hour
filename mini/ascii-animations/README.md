# ASCII animations

Terminal animations in pure Python (no dependencies). Each runs forever until Ctrl+C,
or for a fixed number of frames with `--frames N`. Most accept `--fps`, `--width`,
`--height`, `--seed` and `--no-color`.

| File | What it shows |
|---|---|
| [fire.py](fire.py) | Doom-style fire: heat rises and cools, 256-colour flame ramp |
| [starfield.py](starfield.py) | Stars flying at you with perspective projection |
| [life.py](life.py) | Conway's Game of Life on a torus, half-block cells (random, glider gun, acorn, R-pentomino) |
| [torus.py](torus.py) | Spinning shaded 3D torus with a z-buffer and luminance characters |
| [plasma.py](plasma.py) | Demoscene plasma from interfering sine waves |
| [digital_rain.py](digital_rain.py) | Falling glyph streams with bright heads and fading tails (`--ascii` for plain glyphs) |
| [double_pendulum.py](double_pendulum.py) | Chaotic double pendulum (RK4) with a fading trail; `--twin` races two started 0.01° apart |
| [sorting.py](sorting.py) | Seven sorting algorithms as animated bars, driven by their real compare/write events |
| [maze.py](maze.py) | A maze carves itself (DFS or Prim, `--loops`), then a BFS wavefront solves it |
| [ripples.py](ripples.py) | Raindrops on a pond: the damped 2D wave equation with slope shading |
| [bouncing.py](bouncing.py) | Balls with gravity and momentum-conserving collisions, drawn in half-block pixels |
| [dna_helix.py](dna_helix.py) | A rotating DNA double helix with A–T / C–G base pairs scrolling past |
| [snake.py](snake.py) | A self-playing Snake: BFS to the food, keeps its tail reachable, restarts when boxed in |
| [lissajous.py](lissajous.py) | Lissajous curves drawn as a drifting braille-dot trail (`--a`, `--b`) |
| [spiral.py](spiral.py) | A rotating colour spiral tunnel from angle + log-radius (`--arms`) |
| [fireworks.py](fireworks.py) | Rockets rise and explode into gravity-bound, fading particles |
| [waves.py](waves.py) | Parallax sine-wave ocean under a starry sky and moon |
| [clock.py](clock.py) | Big block-font digital clock with a blinking colon (`--time` freezes it) |
| [matrix_rain.py](matrix_rain.py) | Falling character columns with random trails |
| [bouncing_ball.py](bouncing_ball.py) | Gravity bounce with a fading trail |
| [life_glider.py](life_glider.py) | Conway's Life on a torus: glider plus blinker |
| [rain.py](rain.py) | Rain drops fall onto a puddle line with expanding splashes |
| [pendulum_wave.py](pendulum_wave.py) | Pendulums of increasing frequency drift in and out of phase (`--count`) |
| [bubbles.py](bubbles.py) | Wobbling bubbles of three sizes rise and pop at the surface |
| [snowfall.py](snowfall.py) | Wind-blown snowflakes settle into an uneven drift on the ground |
| [scanner.py](scanner.py) | Knight-Rider scanner: bright head with a fading tail (`--tail`) |
| [heartbeat.py](heartbeat.py) | Scrolling ECG trace with a P-QRS-T wave (`--bpm`) |
| [equalizer.py](equalizer.py) | Audio-style equalizer bars that jump to random targets and fall (`--bars`, `--seed`) |
| [tunnel.py](tunnel.py) | Fly through a swirling tunnel of rings |
| [bouncing_text.py](bouncing_text.py) | DVD-logo style bouncing banner with a corner-hit counter (`--text`) |
| [radar.py](radar.py) | Rotating radar beam lights up blips that fade (`--blips`, `--seed`) |
| [countdown.py](countdown.py) | Big 3x5 block-digit countdown (`--from`) |
| [orbits.py](orbits.py) | Planets on concentric orbits, inner ones faster (`--planets`) |
| [cube.py](cube.py) | Rotating wireframe cube with perspective (`--size`) |
| [metronome.py](metronome.py) | Swinging metronome arm that ticks at the extremes (`--bpm`) |
| [sandpile.py](sandpile.py) | Abelian sandpile toppling pattern (`--grains`, `--size`) |
| [boids.py](boids.py) | Boids flocking: separation, alignment, cohesion on a wrapping field (`--boids`, `--seed`) |
| [hourglass.py](hourglass.py) | Sand grains falling through an hourglass neck (`--grains`) |
| [campfire.py](campfire.py) | Flickering flames and rising sparks (`--seed`) |
| [lava_lamp.py](lava_lamp.py) | Metaball blobs drifting in a glass tube (`--blobs`) |
| [pulse_rings.py](pulse_rings.py) | Expanding concentric rings (`--period`) |
| [aurora.py](aurora.py) | Drifting sine-wave curtains of light |
| [spinner_gallery.py](spinner_gallery.py) | Twelve classic terminal spinners side by side |
| [pacman_chase.py](pacman_chase.py) | A chomper eats dots with a ghost in pursuit (`--width`) |
| [spiral_galaxy.py](spiral_galaxy.py) | Stars orbiting a core along spiral arms (`--arms`, `--stars`) |
| [rope_swing.py](rope_swing.py) | Damped pendulum weight swinging on a drawn rope |
| [bar_race.py](bar_race.py) | Live-sorted bars of random-walk scores overtaking each other |
| [spirograph.py](spirograph.py) | Hypotrochoid curve traced point by point (`--R`, `--r`, `--d`) |
| [fireflies.py](fireflies.py) | Blinking fireflies drifting over a meadow (`--count`) |
| [conveyor.py](conveyor.py) | Boxes on a belt, big ones hop a sorting gate |
| [elevator.py](elevator.py) | Elevator car serving random floor calls with SCAN direction (`--floors`) |
| [rule110.py](rule110.py) | Elementary cellular automaton scrolling down the screen (`--rule`, `--seed`) |
| [kaleidoscope.py](kaleidoscope.py) | Drifting specks mirrored into 4-fold symmetry (`--size`, `--specks`) |
| [windmill.py](windmill.py) | Windmill with four sails turning in gusty wind (`--speed`) |
| [tide.py](tide.py) | Waves rolling in and out over foam and wet sand |
| [mandala.py](mandala.py) | Breathing N-fold radial mandala (`--folds`) |
| [comet.py](comet.py) | Comet on an elliptical orbit with a tail pointing away from the sun |
| [langton_ant.py](langton_ant.py) | Langton's ant: turn on colour, flip, step; chaos then a diagonal highway (`--steps`) |
| [sine_scroller.py](sine_scroller.py) | Demoscene sine scroller with a 5x5 block font (`--text`) |
| [vortex.py](vortex.py) | Particles spiral faster toward a central sink, then respawn at the rim (`--count`) |
| [ferris_wheel.py](ferris_wheel.py) | A rotating Ferris wheel with gondolas hanging from the rim (`--spokes`) |
| [lighthouse.py](lighthouse.py) | A lighthouse beam sweeps a night sea under twinkling stars |
| [ticker_tape.py](ticker_tape.py) | A scrolling stock ticker of random-walk prices with green/red arrows |
| [candle.py](candle.py) | A flickering candle flame swaying over melting wax |
| [metro_map.py](metro_map.py) | Two trains shuttle along a subway line past named stations |
| [lantern_parade.py](lantern_parade.py) | Paper lanterns drift upward, swaying and glowing |
| [meteor_shower.py](meteor_shower.py) | Meteors streak across a starry sky with fading tails (`--seed`) |
| [jellyfish.py](jellyfish.py) | Pulsing jellyfish drift upward trailing wavy tentacles (`--count`) |
| [pinwheel.py](pinwheel.py) | A pinwheel spins with gusting wind |
| [typewriter.py](typewriter.py) | A typewriter types lines with typos, backspaces and a carriage-return ding (`--typos`) |
| [traffic_light.py](traffic_light.py) | Traffic light cycle with a walk-signal countdown (`--speed`) |
| [piston.py](piston.py) | Crank-slider engine: connecting-rod geometry drives the piston (`--rpm`) |
| [escalator.py](escalator.py) | Passengers ride a scrolling diagonal escalator belt (`--seed`) |
| [drawbridge.py](drawbridge.py) | A drawbridge lifts to let a sailboat pass, then lowers |
| [seesaw.py](seesaw.py) | A seesaw tilts by the kids' weights (`--left`, `--right`) |
| [sunrise.py](sunrise.py) | The sun climbs over a sea horizon while the sky brightens from night to day |
| [satellite_pass.py](satellite_pass.py) | A bright dot arcs across a starry sky leaving a fading trail |
| [snow_globe.py](snow_globe.py) | Snow swirls inside a glass dome and settles on a tiny house |
| [bouncing_dots.py](bouncing_dots.py) | Several balls with gravity bouncing off floor and walls |
| [swinging_lamp.py](swinging_lamp.py) | A hanging lamp swinging on its cord, lighting the floor beneath |
| [dripping_tap.py](dripping_tap.py) | Drops form, fall and splash into a basin with ripples |

```bash
python fire.py
python life.py --pattern glider-gun
python torus.py --frames 200
python double_pendulum.py --twin
python sorting.py --algo quick --size 80
python maze.py --algo prim --loops
```
