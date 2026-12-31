"""HH stats card, New Year story in two parts (made-up characters, real facts).
Facts: Quitter's Day = second Friday of January (8 Jan 2027, day 8). 66 days = average time for a habit to feel automatic
(Lally et al. 2009, range 18-254). 20 min x 365 days = 121.7 hours. Tomorrow guy = 2 h (day 1) + 3 h (June) = 5 h."""
from statcard import make

build, SFX = make([
    ['assets/hh/scenes/resolution/02_disc_portrait.png', (0.5, 0.15)],
    ['assets/hh/scenes/resolution/02_disc_portrait.png', (0.5, 0.15)],
    ['assets/hh/scenes/resolution/03_disc_run.png', (0.5, 0.15)],
    ['assets/hh/scenes/resolution/04_disc_gym.png', (0.5, 0.15)],
    ['assets/hh/scenes/resolution/02_disc_portrait.png', (0.5, 0.15)]], [
    ['assets/hh/scenes/resolution/06_tom_hype.png', (0.5, 0.15)],
    ['assets/hh/scenes/resolution/06_tom_hype.png', (0.5, 0.15)],
    ['assets/hh/scenes/resolution/06_tom_hype.png', (0.5, 0.15)],
    ['assets/hh/scenes/resolution/07_tom_sofa.png', (0.5, 0.15)],
    ['assets/hh/scenes/resolution/08_tom_sleep.png', (0.5, 0.15)]], hook_bg='assets/hh/scenes/resolution/06_tom_hype.png')
