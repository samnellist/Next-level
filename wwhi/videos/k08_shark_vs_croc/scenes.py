"""Head To Head v2 fight card. Facts and sources: see the script notes in HH.md and the json."""
from vs2 import make

build, SFX = make('shark', 'croc', 'bg_ocean', values=[('6 M', '6 M'), ('NEVER TESTED', '16,460 N'), ('DEEP WATER', 'RIVERS')], flip=(False, False), box=((640, 460), (640, 460)))
