"""Head To Head v2 fight card. Facts and sources: see the script notes in HH.md and the json."""
from vs2 import make

build, SFX = make('header', 'dunker', 'bg_stadium', values=[('2.56 M', '3.05 M+'), ('1.87 M', '1.98 M'), ('BOOTS + GRASS', 'HARDWOOD')], flip=(False, True), box=((540, 840), (540, 840)))
