"""Head To Head v2 fight card. Facts and sources: see the script notes in HH.md and the json."""
from vs2 import make

build, SFX = make('cyclist', 'runner', 'bg_stadium', values=[('6,000+ CAL', '2,600 CAL'), ('5–6 HRS', '2 HRS'), ('21 STAGES', '1 RACE')], flip=(False, False), box=((620, 560), (540, 840)))
