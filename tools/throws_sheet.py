"""Balance-sheet throws from the tie (Christopher 2026-12-14: "Throws from the tie" next). Paired clips from the approved
clinch (clinchHold / clinchHeld, partnerDx 27), built per row from /mnt/project-files/balance-sheet/throws-breakdowns-v1.md.
Hip throws (koshi-waza) first: Uchi-Mata and Ushiro-Goshi land Prone (template Hip Toss), Harai Goshi and Utsuri Goshi
land Mount (template Sweeping Shoulder).

States per row R: throwR (thrower, E) / throwRHit (receiver, W).
usage: python3 tools/throws_sheet.py [row ...]      render: bash tools/throws_pipeline.sh <row ...>"""
import copy, sys
sys.path.insert(0, '/mnt/project-files/hex-sprites/tools')
sys.path.insert(0, '/home/claude/astro-fighters-playtest/tools')
from gen import build, save, load
from guardmoves import fr, D, withx

CAND = 'E/W candidate v1 2026-12-14 ({}), awaiting user approval; S/N to author'
band = lambda a, e: {'construction': 'band', 'angle': a, 'elbow': {'at': 8, 'angle': e}}
HT0, HB0 = load(D + 'clinchHipToss.json'), load(D + 'clinchHipTossHit.json')
HT, HB = withx(HT0), withx(HB0)
SS0, SSB0 = load(D + 'clinchSweepingShoulder.json'), load(D + 'clinchSweepingShoulderHit.json')
MT0, MB0 = load(D + 'mountTop.json'), load(D + 'mountBottom.json')
P = lambda name, hx, hr, kx, kr, ax, ar, foot: {'name': name, 'construction': 'band', 'hipX': hx, 'hipRow': hr, 'kneeX': kx, 'kneeRow': kr, 'ankle': [ax, ar], 'foot': foot}
SUP = {'name': 'sup-far', 'construction': 'band', 'hipX': 31, 'hipRow': 42, 'kneeX': 31, 'kneeRow': 50, 'footX': 32, 'wrapRow': 56, 'foot': 'flat'}
# raised legs leave from the back of the seat (hip 30,44-45), not the waist, so the buttock stays covered (Christopher
# 2026-12-14: check for shearing/exposure of the buttocks). Thrower legs, in the frame's own (unflipped) coordinates: when the thrower has turned in (faceFlip), "behind" (-x) is
# toward the receiver. Straight legs keep the knee on the hip-ankle line (no hyperextension, Christopher 2026-12-08).
NEW_A = [SUP,
    P('um-knee', 31, 44, 27, 49, 21, 47, 'toe30k'),    # Uchi-Mata load: thigh driven back between his legs, shin folding up (flexion)
    P('um-reap', 30, 45, 23, 39, 16, 33, 'pointUL'),    # the reap: straight leg rising back and up, about 45 degrees
    P('um-high', 30, 45, 25, 37, 19, 29, 'pointUL'),    # the scorpion line: leg near vertical behind him
    P('ug-sink-near', 33, 43, 36, 49, 34, 57, 'levelR'),  # Ushiro-Goshi: knees bent, hips dropped under him
    P('ug-sink-far', 30, 43, 33, 50, 30, 57, 'levelR'),
    P('ug-step-far', 30, 42, 26, 49, 22, 56, 'levelR'),   # stepping back with the drop
    P('hg-load', 32, 42, 29, 49, 25, 55, 'toe30k'),
    P('to-bar', 31, 44, 24, 50, 17, 56, 'toe30k'),       # Tai-Otoshi: straight barring leg back across his shin, foot on the mat
    P('to-sup', 33, 44, 37, 50, 35, 56, 'levelR'),       # bent support leg under him       # Harai Goshi: sweep leg swinging back, low
    P('hg-sweep', 30, 44, 24, 46, 18, 48, 'toe30k'),      # straight leg sweeping back across his thighs
    P('hg-high', 30, 44, 23, 43, 16, 41, 'toe30k'),       # follow-through at hip height
]
NEW_B = [P('split-near', 32, 42, 37, 36, 42, 30, 'toe30k'),   # Uchi-Mata: his near leg lifted by the reaping thigh, the legs split
         P('dangle-near', 32, 42, 34, 49, 33, 56, 'toe30k'),  # lifted off the mat: legs hanging, toes down
         P('dangle-far', 31, 42, 32, 49, 30, 56, 'toe30k')]
_ADS = {q['name']: q for q in load(D + 'adamantineShin.json')['legs']['poses']}
NEW_A += [copy.deepcopy(_ADS[k]) for k in ('ms-wide-lead', 'ms-wide-rear')]   # wide horse squat (approved), Ushiro-Goshi sink
def _borrow(base, srcs):
    have = {q['name']: q for q in base['legs']['poses']}; out = []
    for src in srcs:
        for q in src['legs']['poses']:
            if q['name'] not in have: have[q['name']] = q; out.append(copy.deepcopy(q))
            else: assert have[q['name']] == q or q['name'] in [x['name'] for x in out], ('pose clash', q['name'])
    return out
FXPAL = HB0['fx']['palette']; PAT = copy.deepcopy(HB0['fx']['patterns'])
LAY = HT0['pair']['layering']

def T(k, **o): d = fr(HT0, k); d['root'] = (0, 0); d['flip'] = bool(HT0['faceFlip'][k]); d.update(o); return d
def U(k, **o): d = fr(HB0, k); d['root'] = tuple(HB0['rootMotion']['E'][k]); d['flip'] = False; d.update(o); return d
def F(f, **o): d = copy.deepcopy(f); d.update(o); return d
LIE = (270, 10, 0, True)

def fxrec(d, rule):
    return {'rule': rule, 'frames': [{'frame': k, 'splash': [{'pattern': p, 'at': list(at)} for p, at in v]} for k, v in sorted(d.items()) if v],
            'palette': FXPAL, 'patterns': PAT}
def land_fx(k, x=18):
    return fxrec({k: [('dustBig', (x, 63)), ('lines', (x + 6, 45))], k + 1: [('puff', (x - 10, 62)), ('puff', (x + 30, 62))],
                  k + 2: [('speck', (x - 13, 60)), ('speck', (x + 36, 60))]}, 'the landing throws a dust cloud with impact lines, which breaks into two puffs and specks')
def events(n, act, move, effect):
    e = [{'frame': i, 'type': 'startup' if i < act else 'active' if i == act else 'recovery'} for i in range(n)]
    e[act].update({'move': move, 'damage': 'throw', 'effect': effect})
    return {'rule': 'per-frame gameplay data per facing; the active frame is the landing', 'E': e, 'W': copy.deepcopy(e)}
def flips(spec, frames):
    ff = [bool(f.get('flip')) for f in frames]
    if any(ff): spec['faceFlip'] = ff
    else: spec.pop('faceFlip', None)
def nolag(spec, frames):
    rot = [bool(f.get('rot') and f['rot'][0]) for f in frames]
    nl = [k for k in range(len(frames)) if k >= 1 and not rot[k] and (rot[k - 1] or (k >= 2 and rot[k - 2]))]
    if nl: spec.setdefault('overlays', {})['noLagFrames'] = nl

# ---------------------------------------------------------------------------------------------------------------------
def uchimata():
    """the deep turn-in, the reaping leg up between his legs to a scorpion line, head low; he cartwheels over and lands
    flat on the far side (Prone); the hold breaks and the thrower lowers the leg and rises into the guard"""
    sup = dict(lf='sup-far')
    a = [T(0), T(1),
         T(2),                                                                                        # 2 turn in
         T(3, ln='um-knee', **sup, bob=(4, 6, 4), lean=(0, 9)),                                       # 3 load: knee between his legs
         T(4, ln='um-reap', **sup, bob=(4, 8, 4), lean=(0, 10)),                                      # 4 the reap (smear)
         T(5, ln='um-high', **sup, bob=(4, 9, 4), lean=(0, 10)),                                      # 5 scorpion line, he is over the top
         T(6, ln='um-reap', **sup, bob=(4, 8, 4), lean=(0, 10)),                                      # 6 IMPACT: he lands, the leg already coming down (held)
         T(6, ln='um-reap', **sup, bob=(4, 8, 4), lean=(0, 10)),                                      # 7 held (a vertical leg over an upright torso reads unnatural, Christopher 2026-12-14)
         T(7, ln='um-knee', **sup, bob=(4, 7, 4), lean=(0, 9)),                                       # 8 leg comes down
         T(9), T(10), T(11), T(12)]
    b = [U(0), U(1), U(2),
         U(3, ln='split-near'),                                                                        # 3 lifted by the inner thigh, across (90)
         U(4, ln='split-near', rot=(180, 0, -21, False)),                                             # 4 upside down, high over the thrower
         U(5, ln='split-near'),                                                                        # 5 coming down flat (blur)
         U(6), U(7), U(8), U(9), U(10), U(11), U(12)]
    return a, b, 6, 'Uchi-Mata', 'Prone', {4: [('puff', (36, 61))]}, []

def ushirogoshi():
    """a counter: he turns in for a hip throw; the thrower sinks behind him, locks the waist, thrusts the hips and lifts
    him clear, leaning back; steps back and drops him straight down on his back in front (Prone)"""
    waist = dict(an=band(-45, -95), af=band(-50, -100))
    sink = dict(ln='ms-wide-lead', lf='ms-wide-rear')
    t0 = T(0)
    a = [t0, t0,                                                                                     # 0-1 he turns in (no reaction before it)
         F(t0, **sink, bob=(3, 3, 3), lean=(0, 2), **waist),                                          # 2 sinks, arms round the waist
         F(t0, **sink, bob=(3, 3, 3), lean=(-1, 0), an=band(-35, -85), af=band(-40, -90)),            # 3 deeper, hips under him
         F(t0, bob=(1, 0, 1), lean=(-1, -4), an=band(-60, -100), af=band(-65, -105)),                 # 4 the lift: hips thrust, leaning back
         F(t0, bob=(0, -1, 0), lean=(-1, -5), an=band(-65, -100), af=band(-70, -105)),                # 5 peak (held)
         F(t0, **sink, bob=(4, 6, 4), lean=(0, 7), an=band(-55, -60), af=band(-60, -65), root=(-10, 0)),  # 6 steps back, drops him
         F(t0, **sink, bob=(4, 6, 4), lean=(0, 7), an=band(-20, -30), af=band(-25, -35)),  # 7 IMPACT (held)
         F(t0, **sink, bob=(4, 6, 4), lean=(0, 7), an=band(-20, -30), af=band(-25, -35)),  # 8 held
         F(t0, bob=(3, 4, 3), lean=(0, 4), an=band(-50, -90), af=band(-55, -95)),                     # 9 rises
         F(t0, bob=(2, 2, 2), lean=(0, 3)), T(11, flip=False), T(12, flip=False)]
    u0 = U(0)
    turned = dict(flip=True)
    b = [u0,
         F(u0, **turned, root=(8, 0), bob=(1, 2, 1), lean=(0, 3), expr=None),                                    # 1 turns in for his own hip throw
         F(u0, **turned, root=(3, 0), bob=(2, 3, 2), lean=(0, 4), expr=None),                                    # 2 hip in
         F(u0, **turned, root=(0, 0), bob=(2, 3, 2), lean=(0, 4), expr='squint'),                     # 3 caught
         F(u0, **turned, root=(0, -8), ln='dangle-near', lf='dangle-far', lean=(0, -2), expr='squint'),  # 4 lifted clear
         F(u0, **turned, root=(-4, -2), ln='dangle-near', lf='dangle-far', lean=(0, -2), expr='pain'),  # 5 carried out in front (no tip yet: a quarter turn here puts his head through the thrower)
         F(U(6), **turned, root=(-18, 6), rot=(ROT_BACK, ROT_DX, 0, False), expr='pain'),                    # 6 dropping (onion)
         F(U(6), **turned, root=(-2, 4), rot=(ROT_BACK, ROT_DX, 0, True), expr='pain'),                     # 7 IMPACT: flat on his back
         F(U(7), **turned, root=(0, 0), rot=(ROT_BACK, ROT_DX, 0, True)), F(U(8), **turned, root=(0, 0), rot=(ROT_BACK, ROT_DX, 0, True)),
         F(U(9), **turned, root=(0, 0), rot=(ROT_BACK, ROT_DX, 0, True)), F(U(10), **turned, root=(0, 0), rot=(ROT_BACK, ROT_DX, 0, True)),
         F(U(11), **turned, root=(0, 0), rot=(ROT_BACK, ROT_DX, 0, True))]
    return a, b, 7, 'Ushiro-Goshi', 'Prone', {}, [6]
ROT_BACK = 90
ROT_DX = -8   # keeps the lying head inside the 64 px cell (dx 4 cut it flat, Christopher 2026-12-14)
MLAY = SS0['pair']['mountLayering']['order']

NEW_A += _borrow(HT0, [SS0, MT0]); NEW_B += _borrow(HB0, [MB0, SSB0])
def S(k, **o): d = fr(SS0, k); d['root'] = (0, 0); d['flip'] = False; d.update(o); return d
def MTOP(k): d = fr(MT0, k); d['root'] = (0, 0); d['flip'] = False; return d
def SB(k, **o): d = fr(SSB0, k); d['root'] = (0, 0); d['flip'] = False; d.update(o); return d
# the target's bare arms must not cross the kneeling thrower's seat/thighs (skin over the gi reads as his exposed buttock,
# Christopher 2026-12-14): on the drop frames they are thrown back past his head, clear of the thrower
ARMS_BACK = dict(an=band(165, 175), af=band(155, 170))
def MBOT(k): d = fr(MB0, k); d['root'] = (0, 0); d['flip'] = False; return d
def mount_follow(step=-10, settle=4):
    """after the landing (thrower turned in, facing him): step over to his hips, turn back and drop onto them (Sweeping
    Shoulder 6-7), settle in mountTop. Three steps of 10 px: he lands 28 px past the thrower's start, the mount spacing is 2."""
    return [T(7, root=(step, 0)), S(6, root=(step, 0)), S(7, root=(step, 0))] + [MTOP(k) for k in range(settle)]

def haraigoshi():
    """turn in, hip loaded across his front; the straight leg sweeps back across the front of his thighs at hip height
    while the arms wheel him over; he lands on his back on the far side and the thrower steps over into Mount"""
    sup = dict(lf='sup-far')
    a = [T(0), T(1), T(2),
         T(3, ln='hg-load', **sup, lean=(0, 6)),                                                     # 3 load: hip across, leg swinging back
         T(4, ln='hg-sweep', **sup, bob=(3, 5, 3), lean=(0, 9)),                                     # 4 the sweep (smear)
         T(5, ln='hg-high', **sup, bob=(3, 6, 3), lean=(0, 10)),                                     # 5 follow-through, he is over
         T(6, ln='hg-high', **sup, bob=(3, 6, 3), lean=(0, 10)),                                     # 6 IMPACT (held)
         T(6, ln='hg-load', **sup, bob=(2, 4, 2), lean=(0, 7))] + mount_follow()                     # 7 leg returns
    b = [U(k) for k in range(7)] + [U(7, root=(2, 0)), U(8), SB(6, **ARMS_BACK), SB(7, **ARMS_BACK)] + [MBOT(k) for k in range(4)]   # 9-10 under the approved Sweeping Shoulder drop: his legs cover the thrower's seat
    return a, b, 6, 'Harai Goshi', 'Mount', {4: [('puff', (36, 61))]}, []

def utsurigoshi():
    """a counter: he turns in for a hip throw; the thrower sinks, locks the waist and lifts him clear, then shifts his hips
    under him in the air (turns in) and drops him over the hip onto his back; follows into Mount"""
    waist = dict(an=band(-45, -95), af=band(-50, -100))
    sink = dict(ln='ms-wide-lead', lf='ms-wide-rear')
    t0 = T(0); u0 = U(0); turned = dict(flip=True)
    a = [t0, t0,
         F(t0, **sink, bob=(3, 3, 3), lean=(0, 2), **waist),                                          # 2 sinks, arms round the waist
         F(t0, **sink, bob=(3, 3, 3), lean=(-1, 0), an=band(-35, -85), af=band(-40, -90)),            # 3 hips under him
         F(t0, bob=(1, 0, 1), lean=(-1, -4), an=band(-60, -100), af=band(-65, -105)),                 # 4 the lift
         F(t0, bob=(0, -1, 0), lean=(-1, -5), an=band(-65, -100), af=band(-70, -105)),                # 5 peak
         T(3, bob=(2, 3, 2)),                                                                          # 6 the shift: turns in under him (onion)
         T(5), T(6), T(6),                                                                             # 7 over the hip, 8 IMPACT, 9 held
         ] + mount_follow(settle=3)
    b = [u0,
         F(u0, **turned, root=(8, 0), bob=(1, 2, 1), lean=(0, 3), expr=None),                        # 1 turns in for his own hip throw
         F(u0, **turned, root=(3, 0), bob=(2, 3, 2), lean=(0, 4), expr=None),                         # 2 hip in
         F(u0, **turned, root=(0, 0), bob=(2, 3, 2), lean=(0, 4), expr='squint'),                     # 3 caught
         F(u0, **turned, root=(0, -8), ln='dangle-near', lf='dangle-far', lean=(0, -2), expr='squint'),  # 4 lifted clear
         F(u0, **turned, root=(0, 0), ln='dangle-near', lf='dangle-far', lean=(0, -2), expr='squint'),   # 5 held up
         U(4, root=(26, 0)), U(5), U(6, root=(6, 8)), U(7, root=(2, 0)), U(8), SB(6, **ARMS_BACK), SB(7, **ARMS_BACK)] + [MBOT(k) for k in range(3)]
    return a, b, 8, 'Utsuri Goshi', 'Mount', {}, [6]

LAYFROM = {}   # rows whose Mount layering starts earlier than act + 3
OVER = {'IpponSeoiNage': [3], 'MoroteSeoiNage': [3], 'ArmThrow': [3]}   # thrower drawn over the man on his back (pair.throwerOverFrames)

def seoi(two_hands):
    """Ippon (one arm hooked up under his armpit, deep squat, high flight) / Morote (both grips in front, elbows low,
    half squat, one frame quicker); over the shoulder, flat in front, thrower follows into Mount"""
    squat = dict(ln='ms-wide-lead', lf='ms-wide-rear')
    if two_hands:
        load = dict(an=band(-60, -165), af=band(-70, -170))                                       # both fists at his chin, elbows down
        pull = dict(an=band(-15, -70), af=band(-20, -75))                                         # both fists yanked to the hip
        a = [T(0), T(1), T(2),
             T(3, **squat, bob=(2, 3, 2), lean=(0, 5), **load),                                    # 3 load: half squat, two-hand grip
             T(4, bob=(1, 2, 1), lean=(0, 10), **pull),                                            # 4 snap: sharp bow, fists to the hip
             T(6, lean=(0, 10), **pull), T(6, lean=(0, 10), **pull)] + mount_follow()                # 5 IMPACT (held), 6 held
        b = [U(0), U(1), U(2), U(3, root=(4, -8), **ARMS_BACK), F(U(4, root=(44, 4)), **ARMS_BACK), U(6, root=(-2, 4)),
             U(7, root=(2, 0)), U(8), SB(6, **ARMS_BACK), SB(7, **ARMS_BACK)] + [MBOT(k) for k in range(4)]
        return a, b, 5, 'Morote Seoi Nage', 'Mount', {3: [('puff', (36, 61))]}, [4]
    arms = dict(an=band(-170, 100), af=band(-20, -60))   # near elbow up beside his head (the hook), far hand pulls the sleeve to the hip
    a = [T(0), T(1), T(2),
         T(3, **squat, bob=(6, 7, 6), lean=(0, 6), **arms),                                        # 3 load: deep squat, arm hooked up
         T(4, **squat, bob=(4, 6, 4), lean=(0, 8), **arms),                                        # 4 he is on the back
         T(5, bob=(1, 3, 1), lean=(0, 10), **arms),                                                # 5 drive: legs straight, bow (onion on him)
         T(6, lean=(0, 10)), T(6, lean=(0, 10))] + mount_follow()                                   # 6 IMPACT (held), 7 held
    # over the shoulder: chest on his back, head beyond the far shoulder and above the thrower's head (no head clipping),
    # then carried past him before turning over
    b = [U(0), U(1), U(2), U(3, root=(8, -28), an=band(-80, -85)), U(4, root=(40, 0), an=band(-80, -85)), U(5, root=(-4, 14)), U(6, root=(6, 14)), U(7, root=(2, 0)), U(8),
         SB(6, **ARMS_BACK), SB(7, **ARMS_BACK)] + [MBOT(k) for k in range(4)]
    return a, b, 6, 'Ippon Seoi Nage', 'Mount', {3: [('puff', (36, 61))]}, [5]
def ipponseoinage(): return seoi(False)
def moroteseoinage(): return seoi(True)
ipponseoinage.__doc__ = moroteseoinage.__doc__ = seoi.__doc__

def taiotoshi():
    """hand throw, no hip contact: turns in with a gap at the hips, the near leg barred straight across his shin to the
    mat; the hands wheel him forward over the bar, low and close to the mat; flat in front (Prone); rises to guard"""
    bar = dict(ln='to-bar', lf='to-sup')
    a = [T(0), T(1), T(2, root=(-3, 0)),
         T(3, **bar, bob=(3, 4, 3), lean=(0, 3), an=band(-70, -90), af=band(-80, -100)),           # 3 the bar: leg straight to the mat, leaning away
         T(4, **bar, bob=(3, 5, 3), lean=(0, 6), an=band(-20, -40), af=band(-30, -50)),            # 4 the wheel: hands drive down
         T(5, **bar, bob=(3, 5, 3), lean=(0, 7), an=band(-10, -20), af=band(-15, -25)),            # 5 he tips over the bar
         T(6, **bar, bob=(3, 5, 3), lean=(0, 7)), T(7, root=(3, 0))] + [T(k) for k in range(8, 13)]  # 6 IMPACT (held), 7 draws in
    low = lambda k, ang, dy: U(k, rot=(ang, 0, dy, False))
    b = [U(0), U(1), U(2), low(3, 90, -6), F(low(4, 180, -4), root=(48, 0)), U(5, root=(-18, 0))] + [U(k) for k in range(6, 13)]
    return a, b, 6, 'Tai-Otoshi', 'Prone', {3: [('puff', (22, 61))]}, []

def armthrow():
    """Greco-Roman: overhooks his near arm and clamps it, turns hip to hip and drops to a knee pulling the arm over; he
    cartwheels over the thrower's back and the thrower rolls after him, landing kneeling at his hips: straight into Mount"""
    wrap = dict(an=band(-110, 60), af=band(-60, -150))
    a = [T(0), T(1, **wrap), T(2, **wrap),
         T(3, ln='kneel-near', lf='sup-far', bob=(6, 7, 6), lean=(0, 6), **wrap),                  # 3 drops to a knee, arm over the shoulder
         T(4, ln='kneel-near', lf='sup-far', bob=(6, 9, 6), lean=(0, 10), **wrap, root=(-10, 0)),   # 4 he goes over, thrower rolls after (onion)
         T(5, ln='kneel-near', lf='sup-far', bob=(8, 10, 8), lean=(0, 10), root=(-10, 0)),
         S(7, root=(-10, 0)), S(7)] + [MTOP(k) for k in range(4)]                                    # 6 IMPACT: kneeling at his hips (held)
    b = [U(0), U(1), U(2), U(3, root=(4, -14)), U(4, root=(40, 0)), U(5, root=(-4, 0)), U(6, root=(6, 14))] + [SB(7, **ARMS_BACK, root=(2, 0))] + [MBOT(k) for k in range(4)]
    LAYFROM['ArmThrow'] = 6
    return a, b, 6, 'Arm Throw', 'Mount', {}, [4]

ROWS = {'UchiMata': uchimata, 'UshiroGoshi': ushirogoshi, 'HaraiGoshi': haraigoshi, 'UtsuriGoshi': utsurigoshi,
        'IpponSeoiNage': ipponseoinage, 'MoroteSeoiNage': moroteseoinage, 'TaiOtoshi': taiotoshi, 'ArmThrow': armthrow}
INTENT = {k: v.__doc__ for k, v in ROWS.items()}
ONION = {}

def emit(row):
    a, b, act, name_, land, afx, onion = ROWS[row]()
    n = len(a); assert len(b) == n, (row, len(a), len(b))
    name = 'throw' + row
    dy = sum(f['root'][1] for f in b)
    if dy: b[-1] = F(b[-1], root=(b[-1]['root'][0], b[-1]['root'][1] - dy))
    pair = lambda other: {'rule': 'paired throw from the clinch (clinchHold / clinchHeld, partnerDx 27)', 'partner': other, 'partnerDx': 27,
                          'layering': LAY, 'layeringRule': 'the clinch layers until the Mount layering starts' if land == 'Mount' else 'the clinch layers throughout', 'landing': land,
                          **({'mountLayering': {'fromFrame': LAYFROM.get(row, act + 3), 'order': MLAY}} if land == 'Mount' else {}),
                          **({'throwerOverFrames': OVER[row], 'throwerOverRule': 'on these frames the thrower (turned in, the receiver on his back) is drawn over the receiver: held far arm, holder far arm, held body, holder body, holder arms, held arms'} if row in OVER else {})}
    nxt = ('guard', 'prone') if land == 'Prone' else ('mountTop', 'mountBottom')
    eff = 'prone 1rd; breaks the hold' if land == 'Prone' else 'takedown to Mount (user Mounting, target Mounted)'
    s = build(HT, name, a, newPoses=NEW_A, status=CAND.format(name_ + ', thrower'), intent=name_ + ' (thrower): ' + INTENT[row].strip(),
              pair=pair(name + 'Hit'), clips={'rule': f'plays from clinchHold; the partner plays {name}Hit (next: {nxt[0]})', name: {'frames': list(range(n)), 'fps': 12, 'next': nxt[0]}},
              events=events(n, act, name, eff), fx=fxrec(afx, 'dust where the feet drive') if afx else None,
              rmRule='per-frame step (screen px)', bobRule='per frame (see intent)')
    s.pop('approved', None); s['sheetRow'] = name_; flips(s, a); save(s, D + name + '.json')
    t = build(HB, name + 'Hit', b, newPoses=NEW_B, status=CAND.format(name_ + ', receiver'), intent=name_ + ' (receiver): ' + INTENT[row].strip(),
              pair=pair(name), clips={'rule': f'plays on the held fighter; ends {nxt[1]}', name + 'Hit': {'frames': list(range(n)), 'fps': 12, 'next': nxt[1]}},
              fx=land_fx(act), rmRule='per-frame step (screen px)', bobRule='per frame (see intent)')
    t.pop('approved', None); flips(t, b); nolag(t, b); save(t, D + name + 'Hit.json')
    ONION[name + 'Hit'] = onion
    return name, n

if __name__ == '__main__':
    for r in sys.argv[1:] or list(ROWS): print(*emit(r), 'onion', ONION['throw' + r + 'Hit'])
