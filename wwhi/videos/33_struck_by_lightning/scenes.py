"""WWHI 33: struck by lightning (Zack-D-style test). Facts: a typical bolt carries ~30,000 A; ~30,000 K, about 5x the
Sun's surface (~5,800 K); strikes can blow off shoes and clothing; Lichtenberg figures are fern-like skin marks;
cardiac arrest is the main cause of death; about 90% of people struck survive (CDC / NWS)."""
from shots import shot, big_label, ecg

P = 'assets/hh/scenes/lightning/'


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def build(ctx):
    T = ctx.T; END = ctx.total
    t_struck = T('struck by'); t_amps = T('The bolt'); t_sun = T('Its five'); t_shoes = T('It can blast'); t_burn = T('and leave')
    t_lich = T('called'); t_heart = T('The real'); t_stop = T('The shock'); t_twist = T('But heres'); t_surv = T('About nine'); t_thunder = T('So when'); t_in = T('get inside')
    S = [
        (0.0, t_struck, shot(P + '01_storm.png', 'in', dur=t_struck, flicker=True)),
        (t_struck, t_amps, shot(P + '02_strike.png', 'punch', flash_at=(0.0,), shake_at=(0.0,))),
        (t_amps, t_amps + 1.2, shot(P + '04_bolt.png', 'in', dur=1.2, flicker=True, extra=lambda c, lt, t: big_label(c, '30,000 AMPS', lt))),
        (t_amps + 1.2, t_sun, shot(P + '03_xray.png', 'out', dur=1.2, flicker=True)),
        (t_sun, t_shoes, shot(P + '05_sun.png', 'in', extra=lambda c, lt, t: big_label(c, '5X HOTTER THAN THE SUN', lt, size=74))),
        (t_shoes, t_shoes + 0.9, shot(P + '12_ground.png', 'punch', flash_at=(0.0,), shake_at=(0.05,))),
        (t_shoes + 0.9, t_burn, shot(P + '06_shoes.png', 'in', dur=1.0)),
        (t_burn, t_heart, shot(P + '07_skin.png', 'down', dur=t_heart - t_burn, extra=lambda c, lt, t: big_label(c, 'LICHTENBERG FIGURES', lt, y=1560, size=64, delay=t_lich - t_burn))),
        (t_heart, t_stop, shot(P + '08_heart.png', 'in', dur=t_stop - t_heart)),
        (t_stop, t_twist, shot(P + '08_heart.png', 'still', grade=('#300000', 0.35), extra=lambda c, lt, t: ecg(c, lt, t, 0.7))),
        (t_twist, t_surv, shot(P + '11_clouds.png', 'right', dur=1.4, flicker=True)),
        (t_surv, t_thunder, shot(P + '09_hospital.png', 'in', extra=lambda c, lt, t: big_label(c, '9 IN 10 SURVIVE', lt, y=1580, fill='#06d6a0', tc='#ffffff'))),
        (t_thunder, END, shot(P + '10_run.png', 'in', dur=END - t_thunder, flicker=True)),
    ]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "riser", "t": 0.0}, {"kind": "boom", "t": T('struck by')}, {"kind": "impact", "t": T('struck by') + 0.05},
            {"kind": "reveal", "t": T('The bolt') + 0.2}, {"kind": "whoosh", "t": T('Its five')}, {"kind": "bang", "t": T('It can blast')},
            {"kind": "whoosh", "t": T('and leave')}, {"kind": "fail", "t": T('The shock') + 0.8}, {"kind": "sparkle", "t": T('About nine')},
            {"kind": "boom", "t": T('So when') + 0.3}]
