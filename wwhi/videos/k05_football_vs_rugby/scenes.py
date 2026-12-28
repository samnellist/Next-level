"""Head To Head v2 fight card. Facts and sources: see the script notes in HH.md and the json."""
from vs2 import make

build, SFX = make('footballer', 'rugby', 'bg_stadium', values=[('10–13 KM', '6–7 KM'), ('~75 KG', '110+ KG'), ('35+ KM/H', '35+ KM/H')], flip=(False, False), box=((540, 840), (560, 840)))
