"""Head To Head v2 fight card. Facts and sources: see the script notes in HH.md and the json."""
from vs2 import make

build, SFX = make('swimmer', 'sprinter', 'bg_stadium', values=[('8 KM/H', '44 KM/H'), ('46.4 S', '9.58 S'), ('IN THE POOL', 'SINKS')], flip=(False, False), box=((540, 840), (540, 840)))
