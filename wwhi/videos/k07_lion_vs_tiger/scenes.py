"""Head To Head v2 fight card. Facts and sources: see the script notes in HH.md and the json."""
from vs2 import make

build, SFX = make('lion', 'tiger', 'bg_jungle', values=[('250 KG', '300 KG'), ('PRIDE', 'SOLO'), ('MANE', 'NO MANE')], flip=(False, True), box=((620, 560), (620, 560)))
