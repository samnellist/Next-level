"""Head To Head v2 fight card. Facts and sources: see the script notes in HH.md and the json."""
from vs2 import make

build, SFX = make('tennis', 'pitcher', 'bg_stadium', values=[('263 KM/H', '170 KM/H'), ('24 M', '18 M')], flip=(False, False), box=((540, 840), (540, 840)))
