"""HH stats card. Facts: Serve: Groth 263 km/h, Challenger 2012 (Guinness; not ATP-recognised). Pitch: Chapman 105.8 mph = 170 km/h, 2010. Time = our estimate: pitch ~17 m from release ~0.37 s; serve ~25 m, slowed by drag and the bounce, ~0.5 s. Bat max 2.61 in = 6.6 cm; racket head ~23-27 cm."""
from statcard import make

build, SFX = make('assets/hh/scenes/serve_pitch/02_tennis.png', 'assets/hh/scenes/serve_pitch/03_pitcher.png', focus=((0.5, 0.0), (0.5, 0.0)), hook_bg='assets/hh/scenes/serve_pitch/01_hook.png')
