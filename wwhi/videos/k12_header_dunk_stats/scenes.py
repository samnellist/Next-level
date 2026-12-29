"""HH stats card. Facts: 2.56 m = height of the header v Sampdoria, Dec 2019 (Juventus.com / Sky Italia). Rim = 10 ft = 3.05 m. Head height v hand height, said in the script. NBA average height ~1.98-2.00 m."""
from statcard import make

build, SFX = make('assets/hh/scenes/header_dunk/02_header.png', 'assets/hh/scenes/header_dunk/03_dunk.png', focus=((0.5, 0.0), (0.7, 0.0)), hook_bg='assets/hh/scenes/header_dunk/03_dunk.png')
