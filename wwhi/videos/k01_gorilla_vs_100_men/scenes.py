"""Head To Head v2 fight card. Facts and sources: see the script notes in HH.md and the json."""
from vs2 import make

build, SFX = make('gorilla', 'men', 'bg_jungle', values=[('SEVERAL X A MAN', '1 MAN EACH'), ('200 KG', '7,500 KG'), ('TIRES FAST', 'TAKE TURNS')], flip=(False, False), box=((580, 780), (680, 600)))
