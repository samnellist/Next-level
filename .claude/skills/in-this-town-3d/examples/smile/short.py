# "In this town, smiling is against the law." The finished example (45 s, 17 shots).
# Run by lib/kit.py, which provides C, w(i), place/stand/walk/aim/push/close_up/toss and the fabrics.
# Times below were read off voice/words.txt (the word each shot starts on is in the comment).

CAST = {
    'dad': dict(top='shirt', top_fab=fab_tile('plaid_red', (0.95, 0.72, 0.52), 2.4), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
                shoes='brown', hair='horseshoe', hair_rgb=(0.32, 0.12, 0.04), face='flat', seed=3),
    'kid': dict(top='tee', top_fab=fab_flat((0.93, 0.93, 0.91), 0.015, 2), sleeve='short', pants='track', pants_fab=fab_flat((0.05, 0.62, 0.55), 0.04, 5),
                shoes='white', hair='messy', hair_rgb=(0.95, 0.28, 0.03), face='happy', seed=7, wrinkle_k=6),
    'teen': dict(top='tank', top_fab=fab_flat((0.1, 0.12, 0.38), 0.05, 8), trim=(0.72, 0.1, 0.12), logo=True, under=(0.93, 0.93, 0.9), pants='slacks',
                 pants_fab=fab_flat((0.86, 0.76, 0.58), 0.04, 9), shoes='brown', hair='swoop', hair_rgb=(0.3, 0.14, 0.05), face='flat', seed=9),
    'mom': dict(top='sweater', top_fab=fab_knit((0.72, 0.5, 0.3), (0.38, 0.2, 0.1), (0.92, 0.85, 0.7)), sleeve='long', rib=(0.4, 0.24, 0.12),
                pants='slacks', pants_fab=fab_flat((0.32, 0.2, 0.12), 0.04, 12), shoes='brown', hair='long', hair_rgb=(0.75, 0.25, 0.04), face='flat', seed=12),
    'boss': dict(top='suit', top_fab=fab_flat((0.04, 0.04, 0.05), 0.06, 14), sleeve='long', tie=(0.75, 0.04, 0.06), pants='slacks',
                 pants_fab=fab_flat((0.04, 0.04, 0.05), 0.06, 15), shoes='black', hair='curly', hair_rgb=(0.06, 0.045, 0.035), face='flat', seed=14),
    'cop': dict(top='police', top_fab=fab_flat((0.55, 0.72, 0.92), 0.04, 16), sleeve='short', pants='slacks', pants_fab=fab_flat((0.06, 0.08, 0.16), 0.05, 17),
                shoes='black', hair='horseshoe', hair_rgb=(0.06, 0.045, 0.035), hat='police', face='angry', seed=16, skin='light'),
}
SCALE = {'kid': 0.78}
END_T = 45.0
MUSIC = 'playful'
# (time, sound, gain dB). Footsteps are added by themselves for every walk().
SOUNDS = [
    (12.25, 'boing', -6),         # Leo, born with a smile, bouncing
    (17.62, 'pop', -4),           # he peeks out from behind Mom
    (20.8, 'riser', -6),          # one second too slow...
    (23.1, 'whistle', -6),        # the officer stops in front of him
    (24.55, 'sting', -2),         # "Is that a smile?"
    (27.85, 'kid_laugh', -2),     # He laughed.
    (31.4, 'record_scratch', -6), # He held it for three seconds.
    (33.6, 'man_laugh', -2),      # Then he laughed so hard
    (35.3, 'whoosh_hat', -2),     # his hat fell off
    (36.24, 'thud', -8),          # the hat lands
    (37.2, 'crowd_laugh', -6),    # Now nobody hides their smile
    (43.35, 'ding', -6),          # Dad's tiny smile
]

SHOTS = [0, 3.0, 6.0, 7.6, 10.2, 12.1, 16.3, 19.5, 22.3, 24.5, 26.4, 28.5, 31.4, 33.5, 37.1, 40.1, 41.8, 45.0]

DADX, DADY = 3.0, -9.5
def shot(t):
    cop = C['cop']
    if t < 3.0:  # In this town, smiling is against the law.
        hide_all_but(['boss', 'teen', 'mom'])
        walk(C['boss'], t, -9, 1.8, 3, 1.8, -0.5, 4.5, 'flat'); walk(C['teen'], t, 11, -0.8, 1, -0.8, -0.3, 4.2, 'flat')
        walk(C['mom'], t, -16, -1.5, -8, -1.5, 0.0, 4.0, 'flat')
        aim(push(t, 0, 3, (4.5, 20, 7.5), (2.0, 14.5, 5.2)), (0.0, 0.0, 3.6), lens=21, fstop=3.5)
    elif t < 6.0:  # Every morning, Officer Grant walks down our street
        hide_all_but(['cop', 'boss'])
        walk(cop, t, 20, 1.6, 2.0, 1.6, 3.0, 6.0, 'angry')
        place(C['boss'], -2.4, 1.6, EAST); stand(C['boss'], t, 'flat')
        hp_ = Vector((cop.root.location.x, 1.6, 4.6))
        aim(hp_ + Vector((-6.5 + (t - 3) * 0.3, 4.8, -2.6)), hp_ + Vector((0, 0, 0.3)), lens=28, fstop=2.0)
    elif t < 7.6:  # and checks every face.
        hide_all_but(['cop', 'boss'])
        place(cop, 0.6, 1.6, WEST); k = sm((t - 6.0) / 0.6)
        stand(cop, t, 'angry', arms=((0, 0.06), (0, 0.06)), head=(0.15 * k, 0), lean=0.22 * k)
        place(C['boss'], -2.4, 1.6, EAST); stand(C['boss'], t, 'flat', head=(-0.08 * k, 0), lean=-0.05 * k)
        aim(push(t, 6.0, 7.6, (-1.0, 10.0, 4.4), (-1.0, 8.6, 4.7)), (-1.0, 1.6, 4.8), lens=24, fstop=2.2)
    elif t < 10.2:  # My dad hasn't smiled in twenty years.
        hide_all_but(['dad'])
        place(C['dad'], DADX, DADY, math.radians(8)); stand(C['dad'], t, 'flat')
        aim(push(t, 7.6, 10.2, (4.3, -2.0, 4.2), (3.8, -4.4, 4.7)), (DADX, DADY, 4.8), lens=34, fstop=1.4)
    elif t < 12.1:  # He says it's easier that way.
        hide_all_but(['dad'])
        place(C['dad'], DADX, DADY, math.radians(8)); k = sm((t - 10.4) / 0.35) * (1 - sm((t - 11.6) / 0.4))
        stand(C['dad'], t, 'flat', arms=((0.5 * k, 0.06 + 0.5 * k), (0.5 * k, 0.06 + 0.5 * k)), head=(0, 0.12 * k))
        aim(push(t, 10.2, 12.1, (1.5, -1.0, 3.9), (2.0, -2.4, 4.1)), (DADX, DADY, 4.0), lens=30, fstop=2.0)
    elif t < 16.3:  # But my little brother Leo was born with a smile he can't turn off.
        hide_all_but(['kid'])
        kid = C['kid']; place(kid, 0.6, 1.0, math.radians(-6))
        bob = abs(math.sin(t * 6.0)) * 0.18
        stand(kid, t, 'happy' if t < 14.6 else 'grin', arms=((0.2, 0.55 + 0.1 * math.sin(t * 6)), (0.2, 0.55 + 0.1 * math.sin(t * 6 + 1))), head=(0.06, 0.1 * math.sin(t * 2.5)))
        kid.root.location.z = 0.3 + bob
        aim(push(t, 12.1, 16.3, (1.4, 7.8, 2.3), (1.0, 5.6, 2.9)), (0.6, 1.0, 3.4), lens=30, fstop=1.4)
    elif t < 19.5:  # So every morning, Mom hides him behind her back.
        hide_all_but(['mom', 'kid'])
        place(C['mom'], 0.2, 2.2, 0.0); stand(C['mom'], t, 'flat', arms=((-0.35, 0.25), (-0.35, 0.25)))
        kid = C['kid']; peek = sm((t - 17.6) / 0.3) * (1 - sm((t - 18.7) / 0.3))
        place(kid, 0.2 + 1.7 * peek, 0.6, 0.0); stand(kid, t, 'happy', head=(0, -0.25 * peek)); kid.root.rotation_euler.y = -0.18 * peek
        aim(push(t, 16.3, 19.5, (2.4, 12.5, 3.9), (1.6, 10.0, 3.8)), (0.6, 1.6, 3.6), lens=32, fstop=2.2)
    elif t < 22.3:  # Today, she was one second too slow.
        hide_all_but(['mom', 'kid', 'cop'])
        walk(C['mom'], t, 2.0, 2.2, -5.0, 2.2, 19.6, 22.6, 'flat'); walk(C['kid'], t, 3.0, 0.8, 5.2, 1.8, 19.5, 20.8, 'happy')
        if t > 20.8: place(C['kid'], 5.2, 1.8, math.radians(-25)); stand(C['kid'], t, 'happy')
        walk(cop, t, 17, 1.8, 9.8, 1.8, 19.6, 22.3, 'angry')
        aim(push(t, 19.5, 22.3, (5.0, 16.5, 4.6), (5.6, 14.0, 4.3)), (5.5, 1.6, 3.4), lens=22, fstop=3.0)
    elif t < 24.5:  # Officer Grant stopped right in front of him.
        hide_all_but(['kid', 'cop'])
        place(C['kid'], 5.2, 1.8, EAST); stand(C['kid'], t, 'happy', head=(-0.25, 0))
        walk(cop, t, 9.8, 1.8, 7.7, 1.8, 22.3, 23.1, 'angry')
        if t >= 23.1: place(cop, 7.7, 1.8, WEST); stand(cop, t, 'angry', arms=((0, 0.35), (0, 0.35)))
        aim(push(t, 22.3, 24.5, (3.6, 6.8, 1.8), (4.2, 6.0, 2.0)), (7.4, 1.8, 5.0), lens=26, fstop=2.2)
    elif t < 26.4:  # "Is that a smile?"
        hide_all_but(['kid', 'cop'])
        place(C['kid'], 5.2, 1.8, EAST); stand(C['kid'], t, 'happy', head=(-0.3, 0))
        place(cop, 7.7, 1.8, WEST); k = sm((t - 24.5) / 0.5)
        stand(cop, t, 'angry', arms=((0, 0.35), (0, 0.35)), head=(0.25 * k, 0), lean=0.3 * k)
        hp_ = head_pos(cop)
        aim(push(t, 24.5, 26.4, (5.3, 3.9, 3.6), (5.7, 3.4, 3.9)), hp_, lens=34, fstop=1.4)
    elif t < 28.5:  # Leo didn't hide it. He laughed.
        hide_all_but(['kid', 'cop'])
        kid = C['kid']; place(kid, 5.2, 1.8, EAST)
        laugh = t > 27.85; j = abs(math.sin((t - 27.85) * 7)) * 0.35 if laugh else 0
        stand(kid, t, 'grin' if laugh else 'happy', arms=((0, 0.3 + (0.9 if laugh else 0)), (0, 0.3 + (0.9 if laugh else 0))), head=(-0.3 + (0.15 if laugh else 0), 0))
        kid.root.location.z = 0.3 + j
        place(cop, 7.7, 1.8, WEST); stand(cop, t, 'angry', head=(0.25, 0), lean=0.3)
        hp_ = head_pos(kid)
        aim(push(t, 26.4, 28.5, (7.6, 4.3, 3.8), (7.3, 3.8, 3.8)), hp_ + Vector((0, 0, -0.35)), lens=26, fstop=1.6)
    elif t < 31.4:  # And the officer's mouth started to twitch.
        hide_all_but(['kid', 'cop'])
        place(C['kid'], 5.2, 1.8, EAST); stand(C['kid'], t, 'grin', arms=((0, 1.0), (0, 1.0)), head=(-0.2, 0))
        place(cop, 7.7, 1.8, WEST)
        tw = t > 29.6 and int((t - 29.6) * 7) % 2 == 1
        stand(cop, t, 'squint' if tw else 'angry', head=(0.18, 0.06 * math.sin(t * 40) if tw else 0), lean=0.2)
        hp_ = head_pos(cop)
        aim(push(t, 28.5, 31.4, (5.0, 4.4, 4.9), (5.6, 3.6, 5.0)), hp_, lens=36, fstop=1.4)
    elif t < 33.5:  # He held it for three seconds.
        hide_all_but(['cop'])
        place(cop, 7.7, 1.8, WEST); tr = 0.03 * math.sin(t * 55)
        stand(cop, t, 'squint', head=(0.1 + tr, tr), lean=0.1, arms=((0.15, 0.2 + tr), (0.15, 0.2 - tr)))
        hp_ = head_pos(cop)
        aim(push(t, 31.4, 33.5, (4.0, 3.6, 5.2), (4.8, 3.0, 5.2)), hp_, lens=34, fstop=1.3)
    elif t < 37.1:  # Then he laughed so hard his hat fell off.
        hide_all_but(['kid', 'cop'])
        place(C['kid'], 5.2, 1.8, EAST); stand(C['kid'], t, 'grin', arms=((0, 1.0), (0, 1.0)), head=(-0.15, 0))
        C['kid'].root.location.z = 0.3 + abs(math.sin(t * 7)) * 0.3
        place(cop, 7.7, 1.8, WEST); lb = math.sin(t * 16) * 0.08
        stand(cop, t, 'grin', arms=((0.9, 0.3), (0.9, 0.3)), head=(-0.12 + lb, 0), lean=-0.1 + lb)
        if t >= 35.3: toss(cop.cap, t, 35.3, (7.7, 1.8, 5.9), (-1.2, 1.4, 6.5))  # the hat flies off
        aim(push(t, 33.5, 37.1, (3.6, 9.5, 5.2), (4.3, 8.0, 5.2)), (6.6, 1.8, 4.9), lens=26, fstop=2.6)
    elif t < 40.1:  # Now nobody in this town hides their smile,
        hide_all_but(['boss', 'teen', 'mom', 'kid', 'cop', 'dad'])
        for k_, x_, f_ in (('boss', -5.5, 'grin'), ('teen', -2.5, 'happy'), ('mom', 0.5, 'smile'), ('kid', 3.2, 'grin'), ('cop', 6.2, 'grin')):
            place(C[k_], x_, 1.2, math.radians(-x_ * 1.5)); b_ = abs(math.sin(t * 5 + x_)) * 0.15
            stand(C[k_], t, f_, arms=((0, 0.7 + 0.2 * math.sin(t * 5 + x_)), (0, 0.7 + 0.2 * math.sin(t * 5 + x_ + 1))))
            C[k_].root.location.z = 0.3 + b_
        if cop.cap: cop.cap.matrix_world = Matrix.Translation(Vector((5.0, 3.2, 0.55))) @ Euler((math.radians(170), 0.3, 0)).to_matrix().to_4x4()
        place(C['dad'], DADX, DADY, math.radians(8)); stand(C['dad'], t, 'flat')
        aim(push(t, 37.1, 40.1, (0.5, 27, 12), (0.8, 21, 8)), (0.8, -2.0, 3.8), lens=28, fstop=4.0)
    elif t < 41.8:  # except my dad.
        hide_all_but(['dad'])
        place(C['dad'], DADX, DADY, math.radians(8)); stand(C['dad'], t, 'flat')
        aim(push(t, 40.1, 41.8, (2.3, -3.5, 4.6), (2.6, -4.6, 4.8)), (DADX, DADY, 4.9), lens=36, fstop=1.4)
    else:  # He still says it's easier that way.
        hide_all_but(['dad'])
        place(C['dad'], DADX, DADY, math.radians(8)); stand(C['dad'], t, 'smug' if t > 43.35 else 'flat', head=(0, 0.06 if t > 43.35 else 0))
        aim(push(t, 41.8, END_T, (3.9, -4.6, 4.8), (3.4, -6.0, 4.9)), (DADX, DADY, 4.95), lens=40, fstop=1.2)
