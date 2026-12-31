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
OVER = {'IpponSeoiNage': [3], 'MoroteSeoiNage': [3], 'ArmThrow': [3], 'OSotoGari': [2, 3, 4, 5], 'KoUchiGari': [2, 3], 'OUchiGari': [2, 3, 4, 5], 'FiremansCarry': [2], 'KataGuruma': [2]}   # thrower drawn over the man on his back (pair.throwerOverFrames)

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

# ---------------- reaps and trips (2026-12-14) ----------------------------------------------------------------------
# Back-fall reaps reuse the approved Sweeping Shoulder pair (S thrower facing him, SB receiver falling 0 -> 270 straight back)
# and end on the guard idle (guardTop / guardBottom, partnerDx 12: thrower + receiver root sum = 15). Trips end Prone.
GT0, GB0 = load(D + 'guardTop.json'), load(D + 'guardBottom.json')
NEW_B += _borrow(HB0, [GB0])
BCB0 = load(D + 'backControlBottom.json'); NEW_B += _borrow(HB0, [BCB0]); SEATB = dict(fr(BCB0, 0), root=(0, 0), flip=False); SEAT_DX = -12   # seated, legs out (approved Back Control bottom)
def GTOP(k): d = fr(GT0, k); d['root'] = (0, 0); d['flip'] = False; return d
def GBOT(k): d = fr(GB0, k); d['root'] = (0, 0); d['flip'] = False; return d
GLAY = GT0['pair']['layering']
NEW_A += [P('os-swing', 33, 43, 39, 47, 35, 53, 'toe30k'),    # O Soto: reaping leg swung forward past his leg, knee bent (shin folds back)
          P('ou-hook', 33, 44, 39, 49, 44, 54, 'toe30k'),     # O Uchi: lead leg hooked in between his legs, heel at his calf
          P('ou-sweep', 33, 45, 40, 45, 47, 46, 'pointFwd'),  # O Uchi: leg swept forward and up in the circle, knee height
          P('ku-sweep', 33, 43, 38, 50, 44, 55, 'blade'),     # Ko Uchi: sole sweeping his heel at ankle height
          P('da-sweep', 33, 44, 39, 50, 46, 55, 'blade'),     # Deashi: straight leg, sole sweeping the advancing ankle
          P('sa-prop', 33, 44, 39, 50, 45, 53, 'blade'),      # Sasae: sole propped on the front of his ankle
          P('hz-prop', 33, 45, 39, 47, 45, 48, 'blade'),      # Hiza Guruma: sole on his knee
          P('lean-sup', 31, 42, 29, 49, 28, 56, 'levelR'),
          P('os-reach', 33, 43, 40, 46, 45, 51, 'toe30k'),    # O Soto: leg swung past his leg (nearly straight, foot behind his knee)
          P('os-contact', 31, 44, 30, 50, 27, 55, 'toe30k')]  # O Soto contact: straight leg driving down and back through his thigh    # support leg slightly behind: leaning back on it
NEW_B += [P('ku-out', 32, 42, 37, 48, 42, 53, 'toe30k'),       # Ko Uchi: heel swept out from under him
          P('da-step', 32, 42, 36, 49, 39, 56, 'levelR')]      # Deashi: his own advancing step (not a reaction)
def guard_end(a, b, kneel_from):
    """thrower kneels (half, kneel) into guardTop, receiver closes the guard; appended in place"""
    a += [F(GTOP(0), bob=(10, 10, 11), lean=(0, 4)), GTOP(1), GTOP(2), GTOP(3)]
    b += [F(GBOT(0), an=band(-30, -110), af=band(-26, -100), expr='squint'), GBOT(1), GBOT(2), GBOT(3)]
    LAYFROM[CUR[0]] = kneel_from
CUR = ['']
pull = dict(an=band(-40, -70), af=band(-45, -75))

def osotogari():
    """major outer reap: deep step beside him, chest drives him back onto his heels, the reaping leg swings past his leg and
    reaps back through his thigh while the head bows down (see-saw); he falls straight back, the thrower follows into his guard"""
    a = [S(0), S(1, root=(4, 0)),
         S(2, ln='os-reach', lf='sup-far', lean=(1, 6), root=(4, 0)),                                  # 2 step in, leg swung past his leg
         S(3, ln='os-contact', lf='sup-far', bob=(2, 3, 2), lean=(1, 8), root=(2, 0), **pull),         # 3 IMPACT: reaps back through his thigh (held)
         S(3, ln='os-contact', lf='sup-far', bob=(2, 3, 2), lean=(1, 8), **pull),                       # 4 held
         S(3, ln='um-reap', lf='sup-far', bob=(3, 4, 3), lean=(1, 10), root=(1, 0), **pull),            # 5 see-saw: leg high behind, head down
         S(4, root=(3, 0)), S(5, root=(3, 0))]                                                           # 6-7 follows him down
    b = [SB(0), SB(1, root=(-1, 0)), SB(1),
         SB(2, lean=(0, -2), expr='squint'), SB(2, lean=(0, -3), expr='squint'),                        # 3 IMPACT: leg taken from under him
         SB(3, ln='reaped-high', lean=(0, -3)),                                                         # 5 leg flung up, falling back
         SB(4, root=(-3, 0)), SB(5)]
    a.append(S(6)); b.append(SB(6)); guard_end(a, b, 9)
    return a, b, 7, 'O Soto Gari', 'Guard', {2: [('puff', (40, 61))]}, [6]

def ouchigari():
    """major inner reap: chest to chest, the lead leg hooks in between his legs and sweeps his leg forward and out in a circle at
    knee height while the chest drives him back; the thrower falls with him, straight into the guard"""
    a = [S(0), S(1, root=(4, 0)),
         S(1, ln='stance-lead', lean=(1, 7), root=(2, 0)),                                              # 2 steps in close
         S(2, ln='ou-hook', lf='sup-far', lean=(1, 8), root=(2, 0)),                                     # 3 the hook
         S(2, ln='ou-sweep', lf='sup-far', bob=(2, 3, 2), lean=(1, 10), root=(2, 0)),                   # 4 IMPACT: sweep (held)
         S(2, ln='ou-sweep', lf='sup-far', bob=(2, 3, 2), lean=(1, 10)),                                # 5 held
         S(4, lean=(1, 10), root=(5, 0)), F(GTOP(0), lean=(1, 10), bob=(12, 12, 13), root=(4, 0))]       # 6-7 falls with him, chest on chest
    b = [SB(0), SB(1, root=(-1, 0)), SB(1), SB(1),
         SB(2, lean=(0, -3)), SB(2, lean=(0, -4)),                                                      # 4 IMPACT: leg swept out
         SB(4, root=(-3, 0)), SB(5)]
    guard_end(a, b, 8)
    return a, b, 7, 'O Uchi Gari', 'Guard', {}, [6]

def kouchigari():
    """minor inner reap: a push, then the sole sweeps his heel forward at ankle height; the thrower stays upright, the foot shoots
    out and he sits down backwards; the thrower steps over and kneels into the guard"""
    a = [S(0), S(1, root=(4, 0), lean=(1, 3)),
         S(1, ln='ku-sweep', lf='sup-far', lean=(0, 2), root=(2, 0)),                                   # 2 IMPACT: sole on his heel (held)
         S(1, ln='ku-sweep', lf='sup-far', lean=(0, 2)),                                                # 3 held
         S(4, root=(4, 0)), S(5, root=(3, 0))]                                                           # 4-5 steps over, kneels
    b = [SB(0), SB(1, root=(-1, 0)),
         SB(1, ln='ku-out', lean=(0, -3), expr='squint'), SB(1, ln='ku-out', lean=(0, -6), expr='squint'),             # 2 IMPACT: heel swept out
         F(SEATB, expr='pain', root=(SEAT_DX, 0)), SB(5, root=(-2 - SEAT_DX, 0))]                         # 4 sits down hard, 5 rolls back
    guard_end(a, b, 6)
    return a, b, 5, 'Ko Uchi Gari', 'Guard', {}, []

def deashiharai():
    """advancing foot sweep: as he steps forward, the sole sweeps the foot before the weight lands, the hands lift; both feet
    leave the mat and he drops flat in place (Prone); the thrower stays standing"""
    lift = dict(an=band(-100, -150), af=band(-95, -145))
    a = [S(0), S(1), S(1, root=(-2, 0)),                                                                 # 2 gives ground: he steps in
         S(1, ln='da-sweep', lf='lean-sup', lean=(0, -2), **lift),                                       # 3 IMPACT: the sweep (held)
         S(1, ln='da-sweep', lf='lean-sup', lean=(0, -2), **lift),
         S(1, lean=(0, 2), an=band(-40, -60), af=band(-45, -70)),                                        # 5 lets go, hands come down
         F(T(9), flip=False), F(T(10), flip=False), F(T(11), flip=False), F(T(12), flip=False), F(T(12), flip=False)]   # back to guard (no grip on nothing, Christopher 2026-12-15)
    b = [SB(0), SB(1), SB(1, ln='da-step', root=(2, 0)),                                                 # 2 his own step forward
         SB(3, ln='reaped-high', lf='reaped-near', lean=(0, -9), root=(0, 4)),                                        # 3 IMPACT: both feet out
         F(SB(4), rot=(270, 10, -4, False), root=(0, -4)), SB(5), SB(6), SB(7), SB(8), SB(9), SB(10)]                  # 4 in the air at hip height, 5 flat
    return a, b, 5, 'Deashi Harai', 'Prone', {}, [4]

def _trip(high):
    """forward trip over a propped foot (ankle: Sasae, knee: Hiza Guruma); thrower stands tall leaning back, pulls up and
    round; he pitches forward over the foot, through the quarter turns, and lands flat beside him (Prone)"""
    prop = 'hz-prop' if high else 'sa-prop'
    up = dict(an=band(-100, -150), af=band(-95, -145)) if not high else dict(an=band(-120, -170), af=band(-60, -30))   # Hiza: wheel (one up, one down)
    down = dict(an=band(-30, -60), af=band(-35, -65)) if not high else dict(an=band(-60, -100), af=band(-150, -190))
    a = [S(0), S(1), S(1, lean=(0, -1), **up),
         S(1, ln=prop, lf='lean-sup', lean=(0, -3), **up),                                               # 3 IMPACT: the prop (held)
         S(1, ln=prop, lf='lean-sup', lean=(0, -4), **down),                               # 4 draws him over
         F(S(1, lean=(0, 4), **down), flip=True),                                                        # 5 pivots to face the throw (after Christopher 2026-12-15)
         F(T(9), lean=(0, 3), root=(6, 0)), T(10), T(11), T(12), T(12)]          # 6 steps away so he lands clear
    hi = -10 if high else 0
    b = [SB(0), SB(1), SB(1),
         SB(1, ln='reaped-near', lean=(0, 8), expr='squint'),                                            # 3 IMPACT: foot blocked, pitching
         F(SB(3), rot=(90, 0, -4 + hi // 2, False), root=(14, 0)),                                       # 4 head first over the foot
         F(SB(3), rot=(180, 0, -6 + hi, False), root=(32 if high else 30, 0)),                                          # 5 over the top
         F(SB(4), rot=(270, 10, -3, False), root=(8 if high else 6, 0)), SB(5, root=(4, 0)), SB(6), SB(7), SB(8)]                    # 6 coming down, 7 flat (Prone)
    return a, b, 7, 'Hiza Guruma' if high else 'Sasae Tsurikomi Ashi', 'Prone', {}, [5]
def sasae(): return _trip(False)
def hizaguruma(): return _trip(True)
sasae.__doc__ = hizaguruma.__doc__ = _trip.__doc__

ROWS.update({'OSotoGari': osotogari, 'OUchiGari': ouchigari, 'KoUchiGari': kouchigari, 'DeashiHarai': deashiharai,
             'SasaeTsurikomiAshi': sasae, 'HizaGuruma': hizaguruma})
INTENT.update({k: v.__doc__ for k, v in ROWS.items()})

# ---------------- carries (2026-12-15): both land Side Control top (sideControlTop / sideControlBottom, partnerDx 4) ------
SCT0, SCB0 = load(D + 'sideControlTop.json'), load(D + 'sideControlBottom.json')
NEW_A += _borrow(HT0, [SS0, MT0, SCT0]); NEW_B += _borrow(HB0, [MB0, SSB0, GB0, BCB0, SCB0])
def SCTOP(k): d = fr(SCT0, k); d['root'] = (0, 0); d['flip'] = False; return d
def SCBOT(k): d = fr(SCB0, k); d['root'] = (0, 0); d['flip'] = False; return d
SCLAY = SCT0['pair']['layering']
CARRY = dict(lift=(10, -14), liftStand=(10, -18), hi=-8, slide=(-16, 0), land=0, dx=0)   # receiver root on the load, extra rise on the stand-up, slide off the front

def carry(stand):
    """Fireman's Carry (wrestling) / Kata Guruma (judo shoulder wheel): pulls his near arm, ducks the head under it, near arm
    round his thigh; he is loaded belly-down across the back of the shoulders, belt behind the thrower's head, head hanging on
    the front side. Fireman's: from the knees, tips him off the front. Kata Guruma: from a deep upright squat (back straight,
    legs do the work), STANDS UP with him, then bows and wheels him over the shoulder to the front. Both land Side Control top."""
    duck = dict(an=band(-25, -45), af=band(-70, -30))         # near arm reaching between his legs, far hand pulling his sleeve down
    wrap = dict(an=band(-170, -80), af=band(-60, -20))        # near arm up round his thigh over the shoulder, far hand pulls his arm down in front
    legs = dict(ln='ms-wide-lead', lf='ms-wide-rear') if stand else dict(ln='kneel-near', lf='kneel-far')
    sq = (5, 6, 5) if stand else None
    def low(**o):
        return S(5, **legs, **({'bob': sq} if sq else {}), **o)
    a = [S(0), S(1, root=(4, 0)),
         low(lean=(1, 7), root=(8, 0), **duck),                                                          # 2 ducks under the arm
         low(lean=(0, 1), root=(2, 0), **wrap),                                                          # 3 IMPACT: loaded, back upright (held)
         low(lean=(0, 1), **wrap)]                                                                       # 4 held
    lx, ly = CARRY['liftStand' if stand else 'lift']; sx, sy = CARRY['slide']
    DRAPE = lambda **o: F(SB(4), flip=True, rot=(270, CARRY['dx'], 0, False), an=band(-90, -95), af=band(-85, -90), expr='squint', **o)
    b = [SB(0), SB(1, root=(-1, 0)), SB(1), DRAPE(root=(lx, ly)), DRAPE()]                              # 3 IMPACT: belly down across the shoulders
    up = 0
    if stand:
        a += [S(1, lean=(0, 1), **wrap), S(1, lean=(0, 1), **wrap),                                     # 5 stands up with him (held)
              S(1, lean=(1, 10), root=(4, 0), **wrap)]                                                   # 7 bows: the wheel
        b += [DRAPE(root=(0, CARRY['hi'])), DRAPE()]; up = CARRY['hi']
    else:
        a += [S(5, ln='kneel-near', lf='kneel-far', lean=(1, 10), root=(4, 0), **wrap)]                   # 5 tips forward from the knees
    b += [F(SB(3), rot=(180, 0, -4, False), root=(sx, sy - ly - up), expr='pain')]                      # wheeling over the front, head first
    a += [F(SCTOP(0), root=(5, 0))]; b += [F(SCBOT(0), expr='pain', root=(10, CARRY['land']))]           # IMPACT: flat on his back; drops across him
    a += [SCTOP(k) for k in range(4)]; b += [SCBOT(k) for k in range(4)]
    land_at = len(a) - 5
    LAYFROM[CUR[0]] = land_at
    return a, b, land_at, 'Kata Guruma' if stand else "Fireman's Carry", 'SideControl', {2: [('puff', (40, 61))]}, [len(a) - 6]
def firemanscarry(): return carry(False)
def kataguruma(): return carry(True)
firemanscarry.__doc__ = kataguruma.__doc__ = carry.__doc__
ROWS.update({'FiremansCarry': firemanscarry, 'KataGuruma': kataguruma})
INTENT.update({k: v.__doc__ for k, v in ROWS.items()})

# ---------------- sacrifice throws (2026-12-15) ------------------------------------------------------------------------
# The thrower goes to the mat: lying frames are the approved quarter turn (rot 270 in E: on his back, head behind him, front
# up), built on the mountBottom / guardBottom frame so the body sits on the ground; in upright leg/arm coordinates "forward"
# turns into "up" when he lies back. Seated = backControlBottom frame 0 (SEATB).
NEW_A += _borrow(HT0, [MB0, GB0, BCB0]) + [
    P('tn-up', 33, 44, 40, 44, 47, 44, 'blade'),         # Tomoe: straight leg forward (lying: straight up, sole in his belly)
    P('tn-chamber', 33, 44, 39, 40, 44, 45, 'blade'),    # Tomoe: knee drawn in, sole coming to the belly (lying: knee to chest)
    P('tn-low', 32, 44, 37, 48, 42, 51, 'toe30k')]       # foot reaching in low as he sinks
LIEA = lambda **o: F(MBOT(0), **o)   # thrower on his back (rot 270, head behind him)
SEATA = lambda **o: F(SEATB, **o)
RISE = [T(9), T(10), T(11), T(12)]   # rising into the guard, turned toward where he landed (Hip Toss recovery)
GRIP_UP = dict(an=band(-85, -110), af=band(-80, -105))   # lying: hands up holding his lapels
for _n in ('tn-up', 'tn-chamber'): pass

def tomoenage():
    """circle throw: pulls him forward, steps in under his hips and sits back to his heel, sole in the belly; rolls back
    and lifts him overhead on the straight leg while the hands pull him over; he lands flat on his back beyond the
    thrower's head (Prone); the thrower sits up and rises facing him"""
    a = [S(0), S(1, root=(3, 0), **pull),
         S(1, ln='tn-low', lf='ms-wide-rear', bob=(6, 7, 6), lean=(-1, -6), root=(10, 0), **pull),         # 2 steps in under him, leaning back
         LIEA(ln='tn-chamber', root=(10, 0), **GRIP_UP),                                                    # 3 sits at his feet and rolls back, sole on the belly
         LIEA(ln='tn-up', **GRIP_UP),                                                                       # 4 the lift: leg straight up
         LIEA(ln='tn-up', an=band(-150, -160), af=band(-145, -155)),                                        # 5 hands carry him over the head
         LIEA(), LIEA(),                                                                                     # 6 IMPACT (held)
         SEATA()] + [F(r, root=(-6, 0)) for r in RISE]                                                       # 8 sits up, rises toward him
    b = [U(0), U(1, root=(0, 0)),
         U(2, lean=(0, 8), root=(2, 0), expr='squint'),                                                     # 2 pulled forward onto his toes
         F(U(3), rot=(90, 0, TN['on'], False), root=(-18, 0)),                                                # 3 belly on the sole, horizontal
         F(U(3), rot=(90, 0, TN['hi'], False), root=(0, 0)),                                                # 4 lifted high on the straight leg
         F(U(4), rot=(180, 0, TN['over'], False), root=(62, 0)),                                            # 5 upside down over the thrower's head
         U(6, root=(31, 0)), U(7, root=(0, 0)), U(8), U(9), U(10), U(11), U(12)]                           # 6 IMPACT: flat beyond his head
    return a, b, 6, 'Tomoe Nage', 'Prone', {3: [('puff', (20, 62))]}, [5]
TN = dict(on=-8, hi=-15, over=-30)

ROWS.update({'TomoeNage': tomoenage})
INTENT.update({k: v.__doc__ for k, v in ROWS.items()})

def yokowakare():
    """side separation: pulls him forward and throws his own body down across his front, legs sliding flat past his feet; he
    trips over the body and tumbles forward, low, over the thrower's head side; flat on his back; the thrower rolls up onto
    his knees and drops onto his hips into Mount"""
    a = [S(0), S(1, root=(3, 0), **pull),
         S(1, ln='tn-low', lf='ms-wide-rear', bob=(6, 7, 6), lean=(-1, -6), root=(6, 0), **pull),          # 2 drops across his front
         LIEA(root=(14, 0), **GRIP_UP), LIEA(**GRIP_UP),                                                    # 3 lying across his feet, 4 he trips
         LIEA(an=band(-150, -160), af=band(-145, -155)), LIEA(),                                            # 5 pulls him over, 6 IMPACT (held)
         F(S(5), root=(-15, 0)), S(6, root=(-19, 0)), S(7, root=(-19, 0))] + [MTOP(k) for k in range(3)]     # 7 up on the knees, 8-9 onto his hips
    b = [U(0), U(1, root=(0, 0)), U(2, lean=(0, 8), root=(2, 0), expr='squint'),
         F(U(3), rot=(90, 0, -6, False), root=(-10, 0)),                                                      # 3 pitches over the body, low
         F(U(4), rot=(180, 0, -24, False), root=(66, 0)),                                                    # 4 tumbles over beyond his head
         F(U(5), root=(-1, 0)), U(6, root=(0, 0)), U(7, root=(-2, 0)), SB(6, **ARMS_BACK), SB(7, **ARMS_BACK)] + [MBOT(k) for k in range(3)]
    return a, b, 6, 'Yoko Wakare', 'Mount', {2: [('puff', (40, 61))]}, []

def taniotoshi():
    """valley drop: steps in at his side, drops onto his back beside him with the leg sliding behind his heels and pulls
    him straight back over it; he falls BACKWARD where he stood (Prone); the thrower sits up and rises"""
    a = [S(0), S(1, root=(6, 0)),
         S(1, ln='tn-low', lf='ms-wide-rear', bob=(6, 7, 6), lean=(-1, -6), root=(-6, 0), **pull),         # 2 drops beside him, leg behind his heels
         LIEA(root=(-6, 0), **GRIP_UP), LIEA(an=band(-60, -90), af=band(-65, -95)),                          # 3 on the mat, 4 pulls him back
         LIEA(), LIEA(), SEATA()] + [F(r, flip=False, root=(2, 0)) for r in RISE]                           # 6 IMPACT (held), 7 sits up
    b = [SB(0), SB(1), SB(1, lean=(0, -3)),
         SB(2, lean=(0, -4), expr='squint'),                                                               # 3 heels blocked
         SB(3, ln='reaped-high', lean=(0, -3), root=(-6, 0)),                                                            # 4 tipping back over the leg
         SB(4, root=(-8, 0)), SB(5), SB(6), SB(7), SB(8), SB(9), SB(10)]                                                 # 5 IMPACT flat on his back
    return a, b, 6, 'Tani-Otoshi', 'Prone', {2: [('puff', (40, 61))]}, []

BENT = dict(lean=(-1, 10), bob=(4, 8, 6))   # in the front headlock: bent over, head low under the thrower's chest
def tawaragaeshi():
    """rice bale reversal (from the front headlock): he is bent over; both arms wrap over his back round the belly, the
    thrower sits straight back and rolls, carrying him upside down over his own chest and head; flat beyond the head (Prone);
    the thrower rolls back up"""
    wrap = dict(an=band(-40, -120), af=band(-45, -125))
    a = [S(0), S(1, lean=(0, 5), **wrap),                                                                  # 1 arms over his back
         SEATA(root=(4, 0), **wrap),                                                                       # 2 sits straight back with him
         LIEA(root=(2, 0), an=band(-140, -160), af=band(-135, -155)),                                      # 3 rolls back: he goes over upside down
         LIEA(an=band(-160, -170), af=band(-155, -165)), LIEA(), LIEA(),                                   # 5 IMPACT (held)
         SEATA()] + [F(r, root=(-2, 0)) for r in RISE]
    b = [U(0), U(0, root=(2, 0), **BENT), U(0, root=(4, 0), lean=(-1, 10), bob=(8, 12, 9), expr='squint'),
         F(U(4), rot=(180, 0, -28, False), root=(25, 0)),                                                  # 3 upside down over his chest
         F(U(5), rot=(270, 10, -6, False), root=(30, 0)),                                                  # 4 coming down beyond the head
         U(6, root=(20, 0)), U(7, root=(0, 0)), U(8), U(9), U(10), U(11), U(12)]
    return a, b, 5, 'Tawara Gaeshi', 'Prone', {2: [('puff', (24, 62))]}, [3]

def gatorroll():
    """gator roll (from the front headlock): the head and an arm locked under his armpit, the thrower drops to his hip and
    rolls through; the receiver's legs whip over in a tight low arc, the head never leaves the lock; the thrower comes out on
    top on his knees and drops onto his hips into Mount"""
    lock = dict(an=band(-60, -140), af=band(-50, -130))
    a = [S(0), S(1, lean=(0, 6), **lock),                                                                  # 1 the lock: arm round the head
         SEATA(root=(-6, 0), **lock),                                                                      # 2 drops to the hip
         LIEA(root=(-6, 0), an=band(-110, -150), af=band(-100, -140)),                                     # 3 rolls through, head clamped
         LIEA(root=(-6, 0), an=band(-130, -160), af=band(-120, -150)),
         S(6, root=(-6, 0)), S(7, root=(-6, 0))] + [MTOP(k % 4) for k in range(5)]                         # 5 IMPACT: on top, knees down
    b = [U(0), U(0, root=(2, 0), **BENT), U(0, root=(4, 0), lean=(-1, 10), bob=(10, 14, 10), expr='squint'),
         F(U(3), rot=(90, 0, -4, False), root=(8, 0)),                                                    # 3 legs whip over, low
         F(U(4), rot=(180, 0, -24, False), root=(46, 0)),
         U(6, root=(-5, 0)), U(7, root=(0, 0)), SB(6, **ARMS_BACK), SB(7, **ARMS_BACK)] + [MBOT(k) for k in range(3)]
    LAYFROM['GatorRoll'] = 6
    return a, b, 5, 'Gator Roll', 'Mount', {}, [4]

ROWS.update({'YokoWakare': yokowakare, 'TaniOtoshi': taniotoshi, 'TawaraGaeshi': tawaragaeshi, 'GatorRoll': gatorroll})
INTENT.update({k: v.__doc__ for k, v in ROWS.items()})

# ======================= sacrifice throws v2 (2026-12-15, after "sub par ... understand the anatomy") ====================
# Study: /mnt/project-files/balance-sheet/sacrifice-throws-study-v2.md. Every grip and foot contact is solved with
# tools/contact.py (pair space: thrower A at 0, receiver B at 27, plus cumulative root); poses are purpose-made per frame.
import contact as CT
PDX = {}        # row -> starting partnerDx when the throw does not start from the clinch (27)
CONTACTS = {}   # row -> [(frame, (x, y) pair space, label)] for the debug overlay and the numeric check
# receiver / thrower body points in their own upright frame (E coordinates; the front is +x)
LAPEL, SLEEVE, BELT, CHEST, NAPE, ANKLES = (36, 27), (39, 33), (37, 41), (37, 31), (29, 21), (33, 57)

class Pair:
    """builds the two frame lists in step, keeping each actor's pair-space origin (cumulative root) for contact solving"""
    def __init__(s, row):
        s.row, s.a, s.b, s.oa, s.ob, s.n = row, [], [], (0, 0), (PDX.get(row, 27), 0), 0
        CONTACTS[row] = []
    def pose_name(s, who, tag): return 'v2-%s-%s-%d-%s' % (s.row, who, len(s.a), tag)
    def leg(s, who, tag, hip, ankle, foot='toe30k', bend=1):
        q = CT.leg_to(s.pose_name(who, tag), hip, ankle, foot, bend); (NEW_A if who == 'a' else NEW_B).append(q); return q['name']
    def add(s, fa, fb):
        """fa / fb carry 'root' as pair-space steps for A, and for B the receiver's E-row step (pair x step = -E)."""
        ra, rb = fa.get('root', (0, 0)), fb.get('root', (0, 0))
        s.oa = (s.oa[0] + ra[0], s.oa[1] + ra[1]); s.ob = (s.ob[0] - rb[0], s.ob[1] + rb[1])
        s.a.append(fa); s.b.append(fb)
    # --- contact helpers on the frame being added (call after add(), they edit the last frame in place) ---
    def hand(s, who, arm, target_who, pt, bend=1, label=''):
        fr = (s.a if who == 'a' else s.b)[-1]; to = (s.b if who == 'a' else s.a)[-1]
        org, torg = (s.oa, s.ob) if who == 'a' else (s.ob, s.oa)
        P = CT.to_pair(to, pt, 'B' if who == 'a' else 'A', torg)
        loc = CT.to_local(fr, P, 'A' if who == 'a' else 'B', org)
        fr[arm] = CT.arm_to(fr, loc, bend)
        CONTACTS[s.row].append((len(s.a) - 1, P, label or arm))
    def foot(s, who, side, target_who, pt, hip, foot='blade', bend=1, short=3, label='foot'):
        fr = (s.a if who == 'a' else s.b)[-1]; to = (s.b if who == 'a' else s.a)[-1]
        org, torg = (s.oa, s.ob) if who == 'a' else (s.ob, s.oa)
        P = CT.to_pair(to, pt, 'B' if who == 'a' else 'A', torg)
        loc = CT.to_local(fr, P, 'A' if who == 'a' else 'B', org)
        dx, dy = loc[0] - hip[0], loc[1] - hip[1]; L = max(1e-6, (dx * dx + dy * dy) ** .5)
        ank = (loc[0] - dx / L * short, loc[1] - dy / L * short)      # the ankle sits short of the contact by the foot
        fr[side] = s.leg(who, side, hip, ank, foot, bend)
        CONTACTS[s.row].append((len(s.a) - 1, P, label))
    def place_b(s, local_pt, target_pair):
        """move the receiver (the last frame's root) so his local point lands on a pair-space point"""
        fb = s.b[-1]; P = CT.to_pair(fb, local_pt, 'B', s.ob)
        ddx, ddy = round(target_pair[0] - P[0]), round(target_pair[1] - P[1])
        r = fb.get('root', (0, 0)); fb['root'] = (r[0] - ddx, r[1] + ddy); s.ob = (s.ob[0] + ddx, s.ob[1] + ddy)
    def pt_a(s, local): return CT.to_pair(s.a[-1], local, 'A', s.oa)
    def pt_b(s, local): return CT.to_pair(s.b[-1], local, 'B', s.ob)
    def place_a(s, local_pt, target_pair):
        """move the thrower (the last frame's root x) so his local point lands on a pair-space x"""
        fa = s.a[-1]; P = CT.to_pair(fa, local_pt, 'A', s.oa); ddx = round(target_pair[0] - P[0])
        r = fa.get('root', (0, 0)); fa['root'] = (r[0] + ddx, r[1]); s.oa = (s.oa[0] + ddx, s.oa[1])

def LIE(**o):        # on the back, not snapped (dy 8 puts the back on row 63): head behind, front up
    d = F(MBOT(0)); d['rot'] = (270, 0, 8, False); d.update(o); return d
def SEATED(**o):     # sitting on the mat, legs forward (approved Back Control bottom frame 0)
    d = F(SEATB); d.update(o); return d
def DIVE(base, ang, dy, **o):   # receiver turned a quarter in flight, not snapped
    d = F(base); d['rot'] = (ang, 0, dy, False); d.update(o); return d

def tomoenage_v2():
    """circle throw (tomoe nage): high grips pull him onto his toes; the thrower steps in between his feet and sits close to
    his own heel, the sole meets the belt as he falls forward; the thrower rolls back, the leg straightens and the arms pull
    him over the head: he pikes over the foot, legs trailing, turns over and breakfalls flat on his back beyond the
    thrower's head (both end head to head, Prone); the thrower sits up, turns onto a knee and rises facing him"""
    p = Pair('TomoeNage')
    # 0 the clinch
    p.add(T(0), U(0, root=(0, 0)))
    # 1 kuzushi: pulls up and back, he comes onto his toes
    p.add(F(T(0), lean=(-1, -3), root=(0, 0)),
          F(U(0), lean=(0, 6), root=(2, 0), ln=p.leg('b', 'toe-n', (32, 42), (35, 56), 'toe30k'), lf=p.leg('b', 'toe-f', (31, 42), (29, 56), 'toe30k')))
    p.hand('a', 'an', 'b', LAPEL, label='lapel'); p.hand('a', 'af', 'b', SLEEVE, label='sleeve')
    # 2 entry: steps in between his feet, knees bending; he falls forward onto a stepping foot
    p.add(F(T(0), bob=(4, 5, 4), lean=(-1, -4), root=(4, 0), ln=p.leg('a', 'step', (33, 46), (40, 56), 'levelR', -1), lf=p.leg('a', 'back', (31, 46), (27, 56), 'levelR', -1)),
          F(U(0), lean=(0, 9), bob=(1, 2, 1), root=(3, 0), ln=p.leg('b', 'lunge', (32, 42), (40, 55), 'levelR', -1), lf=p.leg('b', 'trail', (31, 42), (24, 56), 'toe30k')))
    p.hand('a', 'an', 'b', LAPEL); p.hand('a', 'af', 'b', SLEEVE)
    # 3 sits close to his heel, near knee drawn up, sole rising to the belt; he pitches over, feet still on the mat
    p.add(SEATED(root=(6, 0), expr='squint'), F(U(0), lean=(1, 10), bob=(3, 4, 3), root=(-2, 0), expr='squint',
          ln=p.leg('b', 'fall-st', (32, 42), (38, 56), 'levelR', -1), lf=p.leg('b', 'fall-tr', (31, 42), (25, 57), 'toe30k')))
    p.foot('a', 'ln', 'b', BELT, (33, 52), 'blade', bend=-1, short=4, label='sole to belt')
    p.hand('a', 'an', 'b', LAPEL, bend=-1); p.hand('a', 'af', 'b', SLEEVE, bend=-1)
    # 4 rolls onto his back, the bent leg under the belt takes his weight
    p.add(LIE(root=(-2, 0)), DIVE(U(0), 90, 0, root=(0, 0), expr='squint'))
    p.place_b(BELT, (lambda q: (q[0] + 3, q[1] - 16))(p.pt_a((33, 44))))
    p.foot('a', 'ln', 'b', BELT, (33, 44), 'blade', bend=-1, short=4, label='sole on belt')
    p.hand('a', 'an', 'b', LAPEL, bend=-1); p.hand('a', 'af', 'b', SLEEVE, bend=-1)
    p.b[-1]['ln'] = p.leg('b', 'trail-n', (32, 42), (37, 55), 'toe30k'); p.b[-1]['lf'] = p.leg('b', 'trail-f', (31, 42), (35, 56), 'toe30k')
    # 5 the lift: leg straight up, he rides over the foot, legs swinging up behind
    p.add(LIE(), DIVE(U(0), 90, 0, root=(0, 0), expr='pain'))
    p.place_b(BELT, (lambda q: (q[0] - 2, q[1] - 21))(p.pt_a((33, 44))))
    p.foot('a', 'ln', 'b', BELT, (33, 44), 'blade', short=4, label='sole on belt')
    p.hand('a', 'an', 'b', LAPEL, bend=-1); p.hand('a', 'af', 'b', SLEEVE, bend=-1)
    p.b[-1]['ln'] = p.leg('b', 'swing-n', (32, 42), (25, 53), 'toe30k', bend=-1); p.b[-1]['lf'] = p.leg('b', 'swing-f', (31, 42), (23, 52), 'toe30k', bend=-1)
    p.b[-1]['an'] = band(-170, -175); p.b[-1]['af'] = band(-165, -170)                # arms reaching past the head for the mat
    # 6 over the top: upside down above and beyond the thrower's head, knees tucked; the hands pull overhead
    p.add(LIE(ln='lying-near'), DIVE(U(0), 180, -24, root=(0, 0), expr='pain'))
    p.place_b((32, 30), (lambda q: (q[0] - 22, q[1] - 22))(p.pt_a((32, 14))))       # his chest over the thrower's crown, well clear
    p.hand('a', 'an', 'b', LAPEL, bend=-1, label='pull over'); p.hand('a', 'af', 'b', SLEEVE, bend=-1)
    p.b[-1]['ln'] = p.leg('b', 'tuck-n', (32, 42), (38, 48), 'toe30k', bend=-1); p.b[-1]['lf'] = p.leg('b', 'tuck-f', (31, 42), (36, 49), 'toe30k', bend=-1)
    p.b[-1]['an'] = band(-150, -160); p.b[-1]['af'] = band(-140, -150)
    # 7 turning down onto his back, slapping arm out, legs following
    p.add(LIE(ln='lying-near', an=band(-160, -170), af=band(-150, -165)), DIVE(U(0), 270, 2, root=(0, 0), expr='pain'))
    p.place_b((32, 44), (lambda q: (q[0] - 80, q[1] + 2))(p.pt_a((32, 44))))
    p.b[-1]['an'] = band(40, 40); p.b[-1]['ln'] = p.leg('b', 'fall-n', (32, 42), (38, 52), 'toe30k', bend=-1); p.b[-1]['lf'] = p.leg('b', 'fall-f', (31, 42), (37, 53), 'toe30k', bend=-1)
    # 8 IMPACT: flat on his back, the arm slaps the mat at 45 degrees, chin tucked, legs coming down
    p.add(LIE(ln='lying-near'), F(U(8), root=(0, 0), an=band(45, 45), expr='pain'))
    p.b[-1]['root'] = (p.b[-1]['root'][0], -p.ob[1]); p.ob = (p.ob[0], 0)
    # 9 held: legs down
    p.add(LIE(ln='lying-near', an=band(-10, -10), af=band(-20, -20)), F(U(8), root=(0, 0), an=band(30, 30)))
    # 10 sits up (Back Control bottom seat), 11 turns onto the near knee facing him, hand posting, 12 rises into the guard
    p.add(F(T(0), flip=True, bob=(14, 15, 14), lean=(-1, -4), ln='kneel-near', lf='kneel-far', an=band(-30, -20), af=band(20, 10), root=(-2, 0)), F(U(9), root=(0, 0)))   # rolls up onto the knees, hands posting
    p.add(F(T(0), flip=True, bob=(10, 11, 10), lean=(0, 4), ln='kneel-near', lf='kneel-far', an=band(-20, -10), af=band(-60, -80), root=(-2, 0)), F(U(10), root=(0, 0)))
    p.add(F(T(10), root=(-4, 0)), F(U(11), root=(0, 0)))
    p.add(F(T(12), root=(-2, 0)), F(U(12), root=(0, 0)))
    return p.a, p.b, 8, 'Tomoe Nage', 'Prone', {3: [('puff', (22, 62))], 4: [('dustBig', (18, 63))]}, []

OVER['TomoeNage'] = [3]
ROWS['TomoeNage'] = tomoenage_v2; INTENT['TomoeNage'] = tomoenage_v2.__doc__

def _tail(p, v1, frm):
    """append v1's frames from index frm on (the proven Mount / get-up tail), steps unchanged"""
    a, b = v1()[:2]
    for i in range(frm, len(a)): p.add(F(a[i]), F(b[i]))

def _at(p, cum_a, cum_bE):
    """root steps that bring A to pair x cum_a and B to E-row cumulative cum_bE"""
    return (cum_a - p.oa[0], 0), (cum_bE - (PDX.get(p.row, 27) - p.ob[0]), 0)

def yokowakare_v2():
    """side separation (yoko wakare): pulls him forward onto his toes; the thrower throws his own body down across his front,
    legs shooting past his feet, so his feet are blocked; he pitches forward over the body, belly down, the pull carrying
    him low over the thrower's chest and head (a flat forward somersault, never upside down); he turns onto his back in
    the air and lands beyond the thrower's head; both stay down head to head (both prone; the thrower may chain the
    Arm bar)"""
    p = Pair('YokoWakare')
    p.add(T(0), U(0, root=(0, 0)))
    # 1 kuzushi: pulls him forward, he rises onto his toes
    p.add(F(T(0), lean=(-1, -4), root=(-2, 0)),
          F(U(0), lean=(0, 7), root=(2, 0), ln=p.leg('b', 'toe-n', (32, 42), (36, 56), 'toe30k'), lf=p.leg('b', 'toe-f', (31, 42), (28, 56), 'toe30k')))
    p.hand('a', 'an', 'b', LAPEL, label='lapel'); p.hand('a', 'af', 'b', SLEEVE, label='sleeve')
    # 2 throws the body down: seat hits the mat in front of his feet, legs shooting past them; he falls forward
    p.add(SEATED(root=(8, 0), expr='squint'), F(U(0), lean=(1, 10), bob=(3, 4, 3), root=(0, 0), expr='squint',
          ln=p.leg('b', 'blk-n', (32, 42), (37, 56), 'levelR', -1), lf=p.leg('b', 'blk-f', (31, 42), (26, 57), 'toe30k')))
    p.hand('a', 'an', 'b', LAPEL, bend=-1); p.hand('a', 'af', 'b', SLEEVE, bend=-1)
    # 3 lying across his front, legs past his feet; his feet are blocked and he pitches over belly down
    p.add(LIE(root=(8, 0)), DIVE(U(0), 90, 0, root=(0, 0), expr='pain'))
    p.place_b(BELT, (lambda q: (q[0] + 4, q[1] - 14))(p.pt_a((32, 44))))
    p.hand('a', 'an', 'b', LAPEL, bend=-1, label='pull'); p.hand('a', 'af', 'b', SLEEVE, bend=-1)
    p.b[-1]['ln'] = p.leg('b', 'trip-n', (32, 42), (26, 54), 'toe30k', bend=-1); p.b[-1]['lf'] = p.leg('b', 'trip-f', (31, 42), (24, 53), 'toe30k', bend=-1)
    p.b[-1]['an'] = band(-160, -170); p.b[-1]['af'] = band(-150, -165)
    # 4 low over the chest and head, still belly down, legs whipping up behind
    p.add(LIE(), DIVE(U(0), 90, 0, root=(0, 0), expr='pain'))
    p.place_b(BELT, (lambda q: (q[0] - 6, q[1] - 20))(p.pt_a((32, 30))))
    p.hand('a', 'an', 'b', LAPEL, bend=-1, label='pull over'); p.hand('a', 'af', 'b', SLEEVE, bend=-1)
    p.b[-1]['ln'] = p.leg('b', 'whip-n', (32, 42), (22, 47), 'toe30k', bend=-1); p.b[-1]['lf'] = p.leg('b', 'whip-f', (31, 42), (21, 45), 'toe30k', bend=-1)
    p.b[-1]['an'] = band(-170, -175); p.b[-1]['af'] = band(-165, -170)
    # 5 turned onto his back just above the mat beyond the head, arm out for the breakfall, legs coming over
    p.add(LIE(an=band(-160, -170), af=band(-150, -165)), DIVE(U(0), 270, 0, root=(0, 0), expr='pain'))
    p.place_b((32, 44), (lambda q: (q[0] - 64, q[1] - 4))(p.pt_a((32, 44))))
    p.b[-1]['an'] = band(40, 40); p.b[-1]['ln'] = p.leg('b', 'over-n', (32, 42), (38, 50), 'toe30k', bend=-1); p.b[-1]['lf'] = p.leg('b', 'over-f', (31, 42), (37, 51), 'toe30k', bend=-1)
    # 6 IMPACT (v1 landing spot), then the v1 Mount tail
    ra, rb = _at(p, 23, 57); rb = (rb[0], -p.ob[1]); p.ob = (p.ob[0], 0)
    p.add(LIE(root=ra, an=band(-20, -20), af=band(-10, -10)), F(yokowakare()[1][6], root=rb))
    # 7-8 both stay down, head to head (BothProne: the thrower may chain the Arm bar from here)
    imp = F(p.b[-1]); imp['root'] = (0, 0)
    p.add(LIE(an=band(-10, -10), af=band(-20, -20)), F(imp, root=(8, 0)))   # the impact frame sits 8 px further left in the sheet (lag)
    p.add(LIE(an=band(-10, -10), af=band(-20, -20)), F(imp))
    return p.a, p.b, 6, 'Yoko Wakare', 'BothProne', {2: [('puff', (40, 61))], 3: [('dustBig', (44, 63))]}, []

ROWS['YokoWakare'] = yokowakare_v2; INTENT['YokoWakare'] = yokowakare_v2.__doc__

def taniotoshi_v2():
    """valley drop (tani otoshi): he is upright or pushing back; the thrower steps deep to his side, beside his hip, the near
    hand across his chest, and throws himself down onto his side and back right beside him, the near leg sliding along
    the mat behind both his heels; the arms pull him straight back, his heels are blocked and he topples backward over
    the leg, flat on his back where he stood; the thrower comes up on his knees beside him and drops chest-down across him into
    Side Control"""
    p = Pair('TaniOtoshi')
    p.add(T(0), U(0, root=(0, 0)))
    # 1 steps deep to his side, chest to his shoulder; he straightens, weight on the heels
    p.add(F(T(0), lean=(0, 2), root=(9, 0), ln=p.leg('a', 'deep', (33, 42), (37, 56), 'levelR', -1), lf=p.leg('a', 'push', (31, 42), (24, 56), 'levelR', -1)),
          F(U(0), lean=(-1, -3), root=(0, 0)))
    p.hand('a', 'an', 'b', CHEST, label='across chest'); p.hand('a', 'af', 'b', SLEEVE, label='sleeve')
    # 2 drops: sits down beside him, the near leg shooting along the mat behind his heels
    p.add(SEATED(root=(0, 0), expr='squint'), F(U(0), lean=(-1, -6), root=(0, 0), expr='squint'))
    p.place_a((33, 52), (p.pt_b((30, 60))[0] - 18, 0))
    p.foot('a', 'ln', 'b', (22, 61), (33, 52), 'levelR', bend=-1, short=3, label='leg behind heels')
    p.hand('a', 'an', 'b', CHEST, bend=-1); p.hand('a', 'af', 'b', SLEEVE, bend=-1)
    # 3 on his back beside him, pulling straight back: the heels are blocked, he tips back, a foot leaving the mat
    p.add(LIE(root=(0, 0)), F(U(0), lean=(-1, -10), bob=(2, 3, 2), root=(-3, 0), expr='pain',
          ln=p.leg('b', 'tip-n', (32, 42), (40, 52), 'levelR', -1), lf=p.leg('b', 'tip-f', (31, 42), (31, 57), 'toe30k')))
    p.place_a((32, 44), (p.pt_b((30, 60))[0] - 15, 0))
    p.foot('a', 'ln', 'b', (25, 61), (33, 44), 'levelR', bend=-1, short=3, label='leg behind heels')
    p.hand('a', 'an', 'b', CHEST, bend=-1, label='pull back'); p.hand('a', 'af', 'b', SLEEVE, bend=-1)
    # 4 falling back over the leg, on his back in the air, chin tucked, arm out for the breakfall
    p.add(LIE(an=band(-60, -90), af=band(-70, -100)), DIVE(U(0), 270, -2, root=(2, 0), expr='pain', an=band(40, 40), af=band(30, 30),
          ln=p.leg('b', 'up-n', (32, 42), (40, 50), 'toe30k', -1), lf=p.leg('b', 'up-f', (31, 42), (39, 51), 'toe30k', -1)))
    # 5 IMPACT flat on his back where he stood, the arm slapping the mat
    p.add(LIE(an=band(-40, -60), af=band(-50, -70)), F(U(8), root=(-2, 0), an=band(45, 45), expr='pain'))
    p.add(LIE(an=band(-10, -10), af=band(-20, -20)), F(U(8), root=(0, 0), an=band(30, 30)))
    # 7 rolls up onto the knees beside his hips, facing him (then drops across his chest)
    hip = (p.pt_b((32, 44))[0] - 10, 0)
    p.add(F(T(0), flip=False, bob=(14, 15, 14), lean=(-1, -4), ln='kneel-near', lf='kneel-far', an=band(-30, -20), af=band(20, 10), root=(0, 0)), F(U(9), root=(0, 0)))
    p.place_a((32, 50), hip)
    # 8 drops chest-down across him from the side: Side Control (same spacing as the carries: thrower 1 px behind his origin)
    p.add(F(SCTOP(0), root=(p.ob[0] - 1 - p.oa[0], 0)), F(SCBOT(0), expr='pain', root=(0, 0)))
    for k in range(4): p.add(SCTOP(k), SCBOT(k))
    LAYFROM['TaniOtoshi'] = 8
    return p.a, p.b, 5, 'Tani-Otoshi', 'SideControl', {2: [('puff', (40, 61))], 5: [('dustBig', (60, 63))]}, []

ROWS['TaniOtoshi'] = taniotoshi_v2; INTENT['TaniOtoshi'] = taniotoshi_v2.__doc__

BACKBELT, CHIN = (28, 40), (39, 21)
SDL0, SDLH0 = load(D + 'shotDoubleLeg.json'), load(D + 'shotDoubleLegHit.json')
NEW_A += _borrow(HT0, [SDLH0]); NEW_B += _borrow(HB0, [SDL0])
PDX['TawaraGaeshi'] = 47
COUNTER = {'TawaraGaeshi': 'counter to the Double Leg / Single Leg shot (shotDoubleLeg entry frames 0-3, partnerDx 47): the defender throws the shooter'}   # the small of his back (from above, when he is bent over), the chin / throat

def tawaragaeshi_v2():
    """rice bale reversal (tawara gaeshi), a COUNTER to the Double Leg / Single Leg: he shoots low for the legs; the thrower sprawls over his back and locks both arms
    round his waist from above; keeping the lock he sits straight down and rolls onto his back, the bent-over man comes
    with him, lifted off his feet across the lap, carried upside down over the thrower's chest and head and thrown
    flat beyond it (both end head to head, Prone); the thrower rolls up onto his knees and rises facing him"""
    p = Pair('TawaraGaeshi')
    # 0-3 COUNTER: he shoots the double leg from range (the approved shotDoubleLeg entry); the thrower in his guard
    for k in range(4):
        p.add(dict(fr(SDLH0, k), root=(0, 0), flip=False), dict(fr(SDL0, k), root=tuple(SDL0['rootMotion']['E'][k]), flip=False))
    # 4 his head reaches the hips: the thrower sprawls over his back, head at the thrower's belly; the thrower sprawls over him, arms over the back to the waist
    p.add(F(T(0), lean=(0, 6), root=(-2, 0)), F(U(0), lean=(-1, 10), bob=(10, 17, 13), root=(8, 0), expr='squint'))
    p.hand('a', 'an', 'b', BACKBELT, bend=-1, label='body lock'); p.hand('a', 'af', 'b', (30, 38), bend=-1)
    # 2 sits straight down with the lock: he is pulled across the lap, feet leaving the mat
    p.add(SEATED(root=(2, 0), expr='squint'), DIVE(U(0), 90, 0, root=(0, 0), expr='pain'))
    p.place_b((36, 14), (lambda q: (q[0] + 3, q[1]))(p.pt_a((38, 30))))      # his head at the thrower's belly, body across the thighs
    p.hand('a', 'an', 'b', BACKBELT, bend=-1, label='body lock'); p.hand('a', 'af', 'b', (30, 38), bend=-1)
    p.b[-1]['ln'] = p.leg('b', 'lift-n', (32, 42), (25, 55), 'toe30k', bend=-1); p.b[-1]['lf'] = p.leg('b', 'lift-f', (31, 42), (23, 54), 'toe30k', bend=-1)
    p.b[-1]['an'] = band(-120, -140); p.b[-1]['af'] = band(-110, -130)
    # 3 rolls back: carried upside down over the chest and head, legs over the top
    p.add(LIE(ln='lying-near', root=(-2, 0)), DIVE(U(0), 180, -24, root=(0, 0), expr='pain'))
    p.place_b((32, 30), (lambda q: (q[0] - 12, q[1] - 22))(p.pt_a((32, 14))))
    p.hand('a', 'an', 'b', BACKBELT, bend=-1, label='body lock'); p.hand('a', 'af', 'b', (30, 38), bend=-1)
    p.b[-1]['ln'] = p.leg('b', 'top-n', (32, 42), (38, 49), 'toe30k', bend=-1); p.b[-1]['lf'] = p.leg('b', 'top-f', (31, 42), (37, 50), 'toe30k', bend=-1)
    p.b[-1]['an'] = band(-160, -170); p.b[-1]['af'] = band(-150, -165)
    # 4 released: comes down on his back beyond the head, slapping arm out
    p.add(LIE(ln='lying-near', an=band(-160, -170), af=band(-150, -165)), DIVE(U(0), 270, 2, root=(0, 0), expr='pain'))
    p.place_b((32, 44), (lambda q: (q[0] - 70, q[1] + 2))(p.pt_a((32, 44))))
    p.b[-1]['an'] = band(40, 40); p.b[-1]['ln'] = p.leg('b', 'fall-n', (32, 42), (38, 52), 'toe30k', bend=-1); p.b[-1]['lf'] = p.leg('b', 'fall-f', (31, 42), (37, 53), 'toe30k', bend=-1)
    # 5 IMPACT flat on his back, head to head
    p.add(LIE(ln='lying-near', an=band(-120, -140), af=band(-110, -130)), F(U(8), root=(0, 0), an=band(45, 45), expr='pain'))
    p.b[-1]['root'] = (p.b[-1]['root'][0], -p.ob[1]); p.ob = (p.ob[0], 0)
    p.add(LIE(an=band(-10, -10), af=band(-20, -20)), F(U(8), root=(0, 0), an=band(30, 30)))
    p.add(F(T(0), flip=True, bob=(14, 15, 14), lean=(-1, -4), ln='kneel-near', lf='kneel-far', an=band(-30, -20), af=band(20, 10), root=(-2, 0)), F(U(9), root=(0, 0)))
    p.add(F(T(0), flip=True, bob=(10, 11, 10), lean=(0, 4), ln='kneel-near', lf='kneel-far', an=band(-20, -10), af=band(-60, -80), root=(-2, 0)), F(U(10), root=(0, 0)))
    p.add(F(T(10), root=(-4, 0)), F(U(11), root=(0, 0)))
    p.add(F(T(12), root=(-2, 0)), F(U(12), root=(0, 0)))
    return p.a, p.b, 8, 'Tawara Gaeshi', 'Prone', {4: [('puff', (24, 62))], 5: [('dustBig', (30, 63))]}, []

def gatorroll_v2():
    """gator roll (from the front headlock): he is bent over; the near arm wraps under his chin and the far hand traps his
    arm to the thrower's chest; the thrower sits through onto his hip and rolls onto his back, the head never leaving the
    clamp: the man's legs whip up and over in a tight low arc and he lands flat on his back on the far side; the thrower
    keeps rolling, a shoulder roll that brings him up on his knees over him, and drops onto his hips into Mount"""
    p = Pair('GatorRoll')
    p.add(T(0), U(0, root=(0, 0)))
    # 1 the lock: he is bent over, the near arm under the chin, the far hand trapping his arm
    p.add(F(T(0), lean=(0, 6), bob=(2, 4, 3), root=(0, 0)), F(U(0), lean=(-1, 10), bob=(10, 17, 13), root=(4, 0), expr='squint'))
    p.hand('a', 'an', 'b', CHIN, bend=-1, label='chin'); p.hand('a', 'af', 'b', SLEEVE, bend=-1, label='arm trap')
    # 2 sits through onto the hip, clamping the head to the chest: he is dragged down, belly down, head at the chest
    p.add(SEATED(root=(4, 0), expr='squint'), DIVE(U(0), 90, 0, root=(0, 0), expr='pain'))
    p.place_b((36, 14), (lambda q: (q[0] + 4, q[1] - 2))(p.pt_a((36, 32))))
    p.hand('a', 'an', 'b', CHIN, bend=-1, label='chin'); p.hand('a', 'af', 'b', SLEEVE, bend=-1)
    p.b[-1]['ln'] = p.leg('b', 'drag-n', (32, 42), (25, 55), 'toe30k', bend=-1); p.b[-1]['lf'] = p.leg('b', 'drag-f', (31, 42), (23, 56), 'toe30k', bend=-1)
    # 3 rolls onto his back: the head stays clamped on the chest, the legs whip up and over (upside down, low)
    p.add(LIE(ln='lying-near', root=(6, 0)), DIVE(U(0), 180, -30, root=(0, 0), expr='pain'))
    p.place_b((34, 9), (lambda q: (q[0] - 4, q[1] - 3))(p.pt_a((37, 30))))
    p.hand('a', 'an', 'b', CHIN, bend=-1, label='chin'); p.hand('a', 'af', 'b', SLEEVE, bend=-1)
    p.b[-1]['ln'] = p.leg('b', 'whip-n', (32, 42), (39, 50), 'toe30k', bend=-1); p.b[-1]['lf'] = p.leg('b', 'whip-f', (31, 42), (38, 51), 'toe30k', bend=-1)
    p.b[-1]['an'] = band(-150, -160)
    # 4 he comes down on his back on the far side, head still clamped at the chest
    ra, rb = _at(p, 10, 54); rb = (rb[0], -p.ob[1]); p.ob = (p.ob[0], 0)
    p.add(LIE(ln='lying-near', root=ra), DIVE(U(0), 270, 2, root=rb, expr='pain', an=band(40, 40),
          ln=p.leg('b', 'down-n', (32, 42), (38, 52), 'toe30k', -1), lf=p.leg('b', 'down-f', (31, 42), (37, 53), 'toe30k', -1)))
    p.hand('a', 'an', 'b', CHIN, bend=-1, label='chin'); p.hand('a', 'af', 'b', SLEEVE, bend=-1)
    a1, b1 = gatorroll()[:2]
    # 5 IMPACT: flat on his back; the thrower keeps rolling, back over his shoulder toward him, knees tucked
    ra, rb = _at(p, -8, 55)
    p.add(F(T(0), ln=p.leg('a', 'roll-n', (33, 44), (42, 46), 'toe30k', bend=-1), lf=p.leg('a', 'roll-f', (31, 44), (40, 47), 'toe30k', bend=-1),
            an=band(-150, -170), af=band(-140, -160), expr='squint', rot=(180, 0, 0, True), root=ra), F(b1[5], root=rb))
    # 6 up on his knees over him, then the v1 tail into Mount
    ra, rb = _at(p, -24, 55)
    p.add(F(a1[5], root=ra), F(b1[5], root=rb))
    for i in range(6, len(a1)): p.add(F(a1[i]), F(b1[i]))
    LAYFROM['GatorRoll'] = 7
    return p.a, p.b, 5, 'Gator Roll', 'Mount', {2: [('puff', (24, 62))]}, []

ROWS.update({'TawaraGaeshi': tawaragaeshi_v2, 'GatorRoll': gatorroll_v2})
INTENT.update({'TawaraGaeshi': tawaragaeshi_v2.__doc__, 'GatorRoll': gatorroll_v2.__doc__})

def yokowakare_armbar():
    """Arm bar chained from Yoko Wakare (juji gatame): both are down head to head; the thrower rolls up onto his knees
    beside the man's head and catches the near arm with both hands, steps the far leg over the head and sits down
    tight to the shoulder, then falls back: lying the other way, the legs across the chest and face, the arm straight
    between the thighs, the wrist pulled to his chest and the hips lifting into the elbow; the man's pain eyes and strain
    on each crank (frames 6-9 loop while the submission is maintained)"""
    p = Pair('YokoWakareArmbar')
    lie = lambda **o: LIE(an=band(-10, -10), af=band(-20, -20), **o)
    imp = lambda **o: F(yokowakare()[1][6], **o)
    p.add(lie(root=(23, 0)), imp(root=(65, 0)))                                   # 0 the end of the throw: both down
    sh = p.pt_b((32, 23))                                                          # his near shoulder, pair space
    # 1 rolls up onto the knees beside his head, facing him, reaching for the near arm
    p.add(F(T(0), flip=True, bob=(14, 15, 14), lean=(0, 6), ln='kneel-near', lf='kneel-far', root=(0, 0)), imp(root=(0, 0), expr='squint'))
    p.place_a((32, 50), (sh[0] + 22, 0))
    p.b[-1]['an'] = band(-90, -90)                                                # his arm up to push
    # 2 both hands on the wrist; posts the far leg over his head (half kneeling)
    p.add(F(T(0), flip=True, bob=(10, 11, 10), lean=(0, 8), ln='kneel-near', lf=p.leg('a', 'post', (31, 50), (22, 57), 'levelL', -1), root=(0, 0)), imp(root=(0, 0), expr='squint'))
    p.place_a((32, 50), (sh[0] + 18, 0)); p.b[-1]['an'] = band(-130, -130)
    p.a[-1]['an'] = band(-35, -25); p.a[-1]['af'] = band(-45, -30)                 # both hands down on his raised wrist
    # 3 sits down tight to the shoulder, the arm hugged to the chest
    p.add(SEATED(flip=True, root=(0, 0), expr='squint'), imp(root=(0, 0), expr='pain'))
    p.place_a((32, 52), (sh[0] + 12, 0)); p.b[-1]['an'] = band(-150, -150)
    # 4 falls back the other way: legs across the chest, the arm straight between the thighs
    flat = lambda **o: F(LIE(**o), flip=True, rot=(90, 0, 10, False))   # mirrored + quarter turn: on the back, head toward his head
    for k, (lift, ex) in enumerate([(0, 'pain'), (2, 'pain'), (3, 'pain'), (2, 'pain'), (3, 'pain'), (2, 'pain')]):
        p.add(flat(root=(0, 0)), imp(root=(0, 0), expr=ex))
        if k == 0: p.place_a((32, 44), (sh[0] + 2, 0))
        fa = p.a[-1]; fb = p.b[-1]
        if lift: fa['root'] = (fa['root'][0], -lift if k % 2 else 0)
        # legs lie straight along his torso (the receiver's lying frame is ground-snapped, so these are set in the thrower's own frame)
        fa['ln'] = p.leg('a', 'jj-n', (33, 44), (36, 57), 'levelR', 1); fa['lf'] = p.leg('a', 'jj-f', (31, 44), (35, 56), 'levelR', 1)
        fb['an'] = band(-160, -160)                                                # his arm straight overhead, between the thighs
        fa['an'] = CT.arm_to(fa, (38, 30), -1); fa['af'] = CT.arm_to(fa, (39, 31), -1)
    # hip lifts alternate (0 / -lift): root y must sum to 0
    ys = sum(f['root'][1] for f in p.a)
    if ys: p.a[-1]['root'] = (p.a[-1]['root'][0], p.a[-1]['root'][1] - ys)
    LAYFROM['YokoWakareArmbar'] = 4
    return p.a, p.b, 5, 'Yoko Wakare Arm bar', 'ArmbarChain', {}, []

OVER['YokoWakareArmbar'] = [4, 5, 6, 7, 8, 9]
ROWS['YokoWakareArmbar'] = yokowakare_armbar; INTENT['YokoWakareArmbar'] = yokowakare_armbar.__doc__

# thrown and lying fighters draw in a 96 px cell (Christopher 2026-12-15); throws_pipeline.sh ends with tools/widen.py
# ======================= lifts (2026-12-16): Greco Suplex, Reverse Lift, Ura-Nage, Lateral Drop ==========================
# Study: /mnt/project-files/balance-sheet/lifts-study-v1.md. Separators from the approved Suplex (lift, turn him over and
# slam him in FRONT, follow into Mount): the Greco Suplex arches BACK and throws him over the thrower's own head; the Reverse
# Lift takes him from behind (back to chest) and twists him over; Ura-Nage is a sacrifice: the thrower falls flat and stays
# down; the Lateral Drop throws him over the hip to the side and lands chest to chest across him (Side Control).
BACKW = (27, 39)      # the small of his back (body lock: both hands meet here)
BACKC = (28, 31)      # between the shoulder blades
HIPB = (28, 45)       # the back of the hip / seat
UPLIFT = lambda: dict(ln='dangle-near', lf='dangle-far')
KNEE_DROP = dict(ln='ms-wide-lead', lf='ms-wide-rear')

def _lock(p, bend=-1, pt=BACKW, label='body lock'):
    p.hand('a', 'an', 'b', pt, bend=bend, label=label); p.hand('a', 'af', 'b', (pt[0] + 1, pt[1] + 1), bend=bend)

def _mount_tail(p, cum_a, cum_b):
    """after the landing: the thrower comes up on his knees over him and drops onto the hips (the approved Gator Roll
    tail: kneel, sit, mountTop); the receiver under it lies flat and settles into mountBottom"""
    a1, b1 = gatorroll()[:2]
    ra, rb = _at(p, cum_a, cum_b)
    p.add(F(a1[5], root=ra), F(b1[5], root=rb))
    for i in range(6, len(a1)): p.add(F(a1[i]), F(b1[i]))

def grecosuplex():
    """Greco Suplex (belly to belly): both arms locked round his body under the arms, chest to chest; the thrower drops
    his level and steps his hips in under him, then explodes up and back: legs drive, he arches so hard his feet leave the
    mat and he flies back horizontal, the man carried over the top of his own head; the man lands upside down on his
    shoulders behind the thrower's head and goes flat on his back; the thrower keeps the arch going over his shoulder,
    comes up on his knees over him and drops onto the hips into Mount"""
    p = Pair('GrecoSuplex')
    p.add(T(0), U(0, root=(0, 0)))
    # 1 level change: knees bend, hips under him, both arms slip under his arms round the body
    p.add(F(T(0), **KNEE_DROP, bob=(5, 6, 5), lean=(0, 3), root=(5, 0)), F(U(0), lean=(0, 2), root=(0, 0)))
    _lock(p)
    # 2 hips in: chest to chest, the lock tight, his weight comes onto the thrower's chest
    p.add(F(T(0), **KNEE_DROP, bob=(6, 7, 6), lean=(-1, -1), root=(3, 0)), F(U(0), lean=(0, 4), root=(1, 0), expr='squint'))
    _lock(p)
    # 3 the lift: legs drive straight, chest up, his feet leave the mat
    p.add(F(T(0), bob=(0, -1, 0), lean=(-1, -6), root=(0, 0)), F(U(0), **UPLIFT(), lean=(0, 3), root=(2, -12), expr='squint'))
    _lock(p)
    # 4 the arch: the thrower throws his head back, the man tips back over him, legs swinging up (onion)
    p.add(F(T(0), bob=(0, -2, 0), lean=(-1, -10), root=(-2, 0)), F(U(0), **UPLIFT(), lean=(1, 10), root=(2, -8), expr='pain'))
    _lock(p)
    # 5 airborne: the thrower horizontal in the air (on his back, head behind him), the man belly down on top of him, head first
    p.add(F(LIE(), rot=(270, 0, -10, False), ln='lying-near', root=(-6, 0)), DIVE(U(0), 90, 0, root=(0, 0), expr='pain', **UPLIFT()))
    p.place_b(CHEST, (lambda q: (q[0] - 10, q[1] - 9))(p.pt_a(CHEST)))
    _lock(p, pt=BACKC)
    # 6 the man's shoulders hit first behind the thrower's head (upside down); the thrower lands on his upper back, arched
    bridge = {}   # the approved mountBottom legs: knees up, feet planted, hips off the mat (the bridge)
    p.add(F(LIE(), rot=(270, 0, 4, False), **bridge, root=(-4, 0)), DIVE(U(0), 180, -24, root=(0, 0), expr='pain', an=band(-160, -170), af=band(-150, -165)))
    p.place_b((32, 22), (lambda q: (q[0] - 6, 58))(p.pt_a((32, 14))))
    _lock(p, pt=BACKC, label='still locked')
    # 7 IMPACT: flat on his back beyond the thrower's head; the thrower rolls back over his shoulder, knees tucked
    ra, rb = _at(p, -16, 57)
    p.add(F(T(0), ln=p.leg('a', 'roll-n', (33, 44), (42, 46), 'toe30k', bend=-1), lf=p.leg('a', 'roll-f', (31, 44), (40, 47), 'toe30k', bend=-1),
            an=band(-150, -170), af=band(-140, -160), expr='squint', rot=(180, 0, 0, True), root=ra),
          F(U(6), root=(rb[0], -p.ob[1]), expr='pain')); p.ob = (p.ob[0], 0)
    _mount_tail(p, -28, 57)
    LAYFROM['GrecoSuplex'] = 8
    return p.a, p.b, 7, 'Greco Suplex', 'Mount', {1: [('puff', (36, 62))], 6: [('dustBig', (10, 63))]}, [4]

ROWS['GrecoSuplex'] = grecosuplex; INTENT['GrecoSuplex'] = grecosuplex.__doc__

def uranage():
    """Ura-Nage (back throw, a counter): he steps in to attack; the thrower drops his hips well below the man's belt, the
    near arm wraps round the small of his back and the far palm goes flat on his belly; legs and hips drive up and through
    as the thrower throws himself straight backward: the man is scooped up over the thrower's near shoulder, upside down,
    and slammed flat on his back beyond the thrower's head. The thrower lands flat on his own back (a sacrifice: no bridge,
    no turn), then sits up, posts and rises facing him (Prone)"""
    p = Pair('UraNage')
    p.add(T(0), U(0, root=(0, 0)))
    # 1 he steps in to attack, weight coming forward onto the lead foot
    p.add(F(T(0), lean=(0, 1), root=(0, 0)), F(U(0), lean=(0, 6), bob=(1, 2, 1), root=(3, 0)))
    # 2 drops the hips well under his belt: near arm round the small of his back, far palm flat on his belly
    p.add(F(T(0), **KNEE_DROP, bob=(8, 10, 8), lean=(0, 4), root=(5, 0)), F(U(0), lean=(0, 5), root=(0, 0), expr='squint'))
    p.hand('a', 'an', 'b', BACKW, bend=-1, label='arm round the back'); p.hand('a', 'af', 'b', BELT, bend=1, label='palm on the belly')
    # 3 the scoop: legs drive, hips thrust up and forward under him, he is lifted off the mat and tipped back onto the shoulder
    p.add(F(T(0), bob=(1, 1, 1), lean=(-1, -7), root=(0, 0)), F(U(0), **UPLIFT(), lean=(0, -6), root=(0, -12), expr='squint'))
    p.place_b(BELT, (lambda q: (q[0] + 3, q[1] + 2))(p.pt_a((37, 34))))          # his belly on the thrower's chest, lifted
    p.hand('a', 'an', 'b', BACKW, bend=-1); p.hand('a', 'af', 'b', BELT, bend=1)
    # 4 falling straight back: the thrower horizontal, the man over his near shoulder, head first behind him (onion)
    p.add(F(LIE(), rot=(270, 0, -2, False), ln='lying-near', root=(-6, 0), expr='squint'), DIVE(U(0), 90, 0, root=(0, 0), expr='pain', **UPLIFT()))
    p.place_b(BELT, (lambda q: (q[0] - 2, q[1] - 10))(p.pt_a((32, 30))))
    p.hand('a', 'an', 'b', BACKW, bend=-1); p.hand('a', 'af', 'b', BELT, bend=1)
    # 5 the thrower's back hits; the man upside down above the thrower's head, the palm still driving him over
    p.add(F(LIE(), ln='lying-near', root=(-2, 0)), DIVE(U(0), 180, -24, root=(0, 0), expr='pain', an=band(-160, -170), af=band(-150, -165)))
    p.place_b((32, 22), (lambda q: (q[0] - 8, 56))(p.pt_a((32, 14))))          # his shoulders just past the thrower's head
    p.hand('a', 'af', 'b', BELT, bend=-1, label='palm drives him over')
    # 6 IMPACT: flat on his back beyond the thrower's head, arm slapping the mat
    ra, rb = _at(p, -8, 83)   # head to head: his pivot ~48 px behind the thrower's
    p.add(F(LIE(), ln='lying-near', an=band(-150, -165), af=band(-140, -160), root=ra), F(U(8), root=(rb[0], -p.ob[1]), an=band(45, 45), expr='pain')); p.ob = (p.ob[0], 0)
    # 7 held
    p.add(F(LIE(), ln='lying-near', an=band(-10, -10), af=band(-20, -20)), F(U(8), root=(0, 0), an=band(30, 30)))
    # 8 sits up, 9 onto the near knee facing him, posting, 10-11 rises into the guard
    p.add(F(T(0), flip=True, bob=(14, 15, 14), lean=(-1, -4), ln='kneel-near', lf='kneel-far', an=band(-30, -20), af=band(20, 10), root=(-2, 0)), F(U(9), root=(0, 0)))
    p.add(F(T(0), flip=True, bob=(10, 11, 10), lean=(0, 4), ln='kneel-near', lf='kneel-far', an=band(-20, -10), af=band(-60, -80), root=(-2, 0)), F(U(10), root=(0, 0)))
    p.add(F(T(10), root=(-4, 0)), F(U(11), root=(0, 0)))
    p.add(F(T(12), root=(-2, 0)), F(U(12), root=(0, 0)))
    return p.a, p.b, 6, 'Ura-Nage', 'Prone', {2: [('puff', (36, 62))], 5: [('dustBig', (20, 63))]}, [4]

ROWS['UraNage'] = uranage; INTENT['UraNage'] = uranage.__doc__

BCT0 = load(D + 'backControlTop.json'); NEW_A += _borrow(HT0, [BCT0])
def BCT(k, **o): d = fr(BCT0, k); d['root'] = (0, 0); d['flip'] = False; d.update(o); return d
def BCB(k, **o): d = fr(BCB0, k); d['root'] = (0, 0); d['flip'] = True; d.update(o); return d   # faces away from the taker
BC_DX = BCT0['pair']['partnerDx']
NST0 = load(D + 'northSouthTop.json'); NEW_A += _borrow(HT0, [NST0]); NSB0 = load(D + 'northSouthBottom.json'); NEW_B += _borrow(HB0, [NSB0])
def NST(k, **o): d = fr(NST0, k); d['root'] = (0, 0); d['flip'] = True; d.update(o); return d    # chest down, head the other way
def NSB(k, **o): d = fr(NSB0, k); d['root'] = (0, 0); d['flip'] = False; d.update(o); return d
NS_DX = NST0['pair']['partnerDx']

def reverselift():
    """Reverse Lift (Greco, from behind; v1.3, RULED Christopher 2026-12-16 11:58: a clean reverse lift ends with the
    attacker on top chest to chest, North-South): he turns his back to step in for a hip throw; the thrower sinks in behind
    him, chest to his back, and locks both hands round his belly; hips thrust up under his seat and lift him clear, his feet
    dangling; then the reverse: the thrower arches backward and takes him back over his own head, the man upside down;
    the waist lock never opens, so both invert in the air: the man is stacked on his shoulders and upper back with his
    hips up inside the lock while the thrower rolls over the top of him; they come down together, the man flat on his
    back, the thrower's torso stacked chest to chest over his, head over his hips, legs sprawled past his head: the slam
    (held impact, dust) lands straight in North-South"""
    p = Pair('ReverseLift')
    t0 = T(0); u0 = U(0); turned = dict(flip=True)
    sink = dict(ln='ms-wide-lead', lf='ms-wide-rear')
    p.add(t0, F(u0, root=(0, 0)))
    # 1 he turns in for his own hip throw, his back coming to the thrower's chest
    p.add(F(t0), F(u0, **turned, root=(8, 0), bob=(1, 2, 1), lean=(0, 3), expr=None))
    # 2 hip in; the thrower sinks behind him, chest to his back, both hands locking round his belly
    p.add(F(t0, **sink, bob=(4, 5, 4), lean=(0, 3), root=(3, 0)), F(u0, **turned, root=(3, 0), bob=(2, 3, 2), lean=(0, 4), expr='squint'))
    _lock(p, bend=1, pt=BELT, label='hands locked round the belly')
    # 3 the lift: hips thrust up under his seat, he comes off the mat, legs dangling
    p.add(F(t0, bob=(1, 0, 1), lean=(-1, -5), root=(0, 0)), F(u0, **turned, **UPLIFT(), root=(0, -12), lean=(0, -2), expr='squint'))
    p.place_b(HIPB, (lambda q: (q[0] + 2, q[1] - 2))(p.pt_a((37, 42))))           # his seat on the thrower's hips
    _lock(p, bend=1, pt=BELT)
    # 4 the reverse: the thrower throws his head back, the man tipping back over him, feet swinging up (onion)
    p.add(F(t0, bob=(0, -2, 0), lean=(-1, -10), root=(-2, 0)), F(u0, **turned, **UPLIFT(), root=(0, -6), lean=(1, -10), expr='pain'))
    _lock(p, bend=1, pt=BELT)
    # 5 airborne: the thrower horizontal, the man on his back on top of him (back to chest), head first over the head
    p.add(F(LIE(), rot=(270, 0, -10, False), ln='lying-near', root=(-6, 0)), DIVE(u0, 90, 0, **turned, root=(0, 0), expr='pain', **UPLIFT()))
    p.place_b(BACKC, (lambda q: (q[0] - 10, q[1] - 3))(p.pt_a(CHEST)))           # his back on the thrower's chest
    _lock(p, pt=BELT)
    # 6 over the top, upside down, shoulders to the mat behind the thrower's head; the thrower arched on his upper back
    p.add(F(LIE(), rot=(270, 0, 4, False), root=(-4, 0)), DIVE(u0, 180, -24, **turned, root=(0, 0), expr='pain', an=band(-160, -170), af=band(-150, -165)))
    p.place_b((32, 22), (lambda q: (q[0] - 6, 58))(p.pt_a((32, 14))))
    #   v1.4: the thrower does not land on his back: still in the air he goes on over, upside down, chest against the back
    #   of the man's hips, legs high, the lock tight (both inverted mid-air)
    p.a[-1] = F(T(0), rot=(180, 0, RL_INV_DY, False), lean=(0, 3), root=(-4 + RL_INV_X, 0), expr='squint',
                ln=RL_TRAIL[0], lf=RL_TRAIL[1]); p.oa = (p.oa[0] + RL_INV_X, p.oa[1])
    _lock(p, pt=BELT, label='still locked')
    # 7 both inverted: the man stacked on his shoulders, hips up inside the lock; the thrower comes over the top of him in
    #   the air, chest down across his upturned hips, head past them, legs still trailing high: the lock never opens
    stack = dict(ln=p.leg('b', 'stack-n', (33, 44), (40, 47), 'toe30k', bend=-1), lf=p.leg('b', 'stack-f', (31, 44), (38, 48), 'toe30k', bend=-1))
    ra, _ = _at(p, RL_ROLL, 0)
    p.add(NST(0, rot=(270, 10, RL_ROLL_DY, False), lean=(0, 0), ln=RL_TRAIL[0], lf=RL_TRAIL[1], root=ra, expr='squint'),
          DIVE(u0, 180, -24, **turned, root=(0, 0), expr='pain', an=band(-160, -170), af=band(-150, -165), **stack))   # knees folded to his chest
    # 8 coming down together: his legs fold on over, the thrower's chest dropping onto his hips, knees swinging down
    ra, _ = _at(p, RL_ROLL - 3, 0)
    p.add(NST(0, rot=(270, 10, RL_ROLL_DY // 2, False), lean=(0, 3), ln=RL_TRAIL[0], lf=RL_TRAIL[1], root=ra, expr='squint'),
          DIVE(u0, 180, -24, **turned, root=(0, 0), expr='pain', an=band(-160, -170), af=band(-150, -165), **RL_FOLD))
    # 9 IMPACT (the slam): his shoulders and back hit flat, hips still up in the lock, legs in the air (stacked); the thrower's
    #   chest crashes onto his, knees not yet down
    ra, rb = _at(p, RL_NS, 27 - (RL_NS + NS_DX))
    p.add(NST(0, root=ra, lean=(0, 4), rot=(270, 10, -1, False), expr='squint'),   # knees hit the mat with him
          NSB(0, root=(rb[0], -p.ob[1]), expr='pain', **RL_UP)); p.ob = (p.ob[0], 0)
    # 10 the weight settles: his legs come down, knees up; the thrower's knees reach the mat behind his head
    p.add(NST(0, lean=(0, 5)), NSB(0, expr='pain'))
    # 11-14 chest pressure, the lock tight round his hips: North-South (the idle)
    for k in range(4): p.add(NST(k), NSB(k))
    LAYFROM['ReverseLift'] = 7
    return p.a, p.b, 9, 'Reverse Lift', 'NorthSouth', {2: [('puff', (36, 62))], 9: [('dustBig', (RL_DUST, 63))]}, [4]

RL_ROLL, RL_ROLL_DY, RL_NS, RL_DUST = -41, -12, -46, 0   # tuned on the preview
RL_INV_X, RL_INV_DY = -20, -18
def _rl_legs():   # thrower trailing / swinging legs, receiver folded / tabletop legs (band legs solved by contact.leg_to)
    import contact as _ct
    def L(name, hip, ank, foot='toe30k', bend=1, who='a'):
        q = _ct.leg_to(name, hip, ank, foot, bend); (NEW_A if who == 'a' else NEW_B).append(q); return name
    trail = (L('rl-trail-n', (33, 42), (36, 61), 'levelR'), L('rl-trail-f', (31, 42), (34, 61), 'levelR'))              # legs straight back, in the air
    swing = (L('rl-swing-n', (33, 42), (40, 57), 'levelR', -1), L('rl-swing-f', (31, 42), (38, 58), 'levelR', -1))     # knees dropping toward the mat
    fold = dict(ln=L('rl-fold-n', (33, 44), (44, 45), 'toe30k', -1, 'b'), lf=L('rl-fold-f', (31, 44), (42, 46), 'toe30k', -1, 'b'))   # knees past his chest
    def K(name, hx, hr, kx, kr, ax, ar, foot):
        NEW_B.append({'name': name, 'construction': 'band', 'hipX': hx, 'hipRow': hr, 'kneeX': kx, 'kneeRow': kr, 'ankle': [ax, ar], 'foot': foot}); return name
    up = dict(ln=K('rl-up-n', 32, 42, 43, 42, 44, 52, 'pointDL'), lf=K('rl-up-f', 31, 42, 42, 43, 43, 53, 'pointDL'))   # supine: thighs straight up, shins level over his chest (stacked, hips in the lock)
    half = dict(ln=L('rl-half-n', (32, 42), (40, 55), 'pointDL', 1, 'b'), lf=L('rl-half-f', (31, 42), (39, 56), 'pointDL', 1, 'b'))  # coming down to knees up
    return trail, swing, fold, up, half
RL_TRAIL, RL_SWING, RL_FOLD, RL_UP, RL_HALF = _rl_legs()

ROWS['ReverseLift'] = reverselift; INTENT['ReverseLift'] = reverselift.__doc__

def lateraldrop():
    """Lateral Drop (Greco, over-under): an underhook round his back and an overhook trapping his arm, chest to chest;
    the thrower steps his near foot deep in past the man's feet and drops his hips under the man's hips, lifting him onto
    the hip; then he twists and throws his whole body down with him, still chest to chest: the man is taken off his feet
    and driven over backward in a low flat arc (no lift overhead, never upside down) onto his back, and the thrower lands
    on top of him, chest across his chest, in Side Control"""
    p = Pair('LateralDrop')
    p.add(T(0), U(0, root=(0, 0)))
    # 1 over-under, the near foot steps deep in past his feet, knees bending
    p.add(F(T(0), **KNEE_DROP, bob=(5, 6, 5), lean=(0, 4), root=(7, 0)), F(U(0), lean=(0, 2), root=(0, 0)))
    p.hand('a', 'an', 'b', BACKC, bend=-1, label='underhook'); p.hand('a', 'af', 'b', SLEEVE, bend=1, label='overhook')
    # 2 hips under his hips: he is lifted onto the thrower's hip, bent back over it
    p.add(F(T(0), **KNEE_DROP, bob=(6, 7, 6), lean=(0, 2), root=(2, 0)), F(U(0), **UPLIFT(), lean=(0, -6), root=(0, -8), expr='squint'))
    p.place_b(BELT, (lambda q: (q[0] + 3, q[1] - 1))(p.pt_a((36, 40))))
    p.hand('a', 'an', 'b', BACKC, bend=-1); p.hand('a', 'af', 'b', SLEEVE, bend=1)
    # 3 the drop: the thrower twists and dives down with him, both flat in the air, chest on chest (onion)
    p.add(F(T(0), rot=(90, 0, -14, False), ln='lying-near', root=(14, 0), expr='squint'), DIVE(U(0), 270, -6, root=(-4, 0), expr='pain', **UPLIFT()))
    p.place_b(CHEST, (lambda q: (q[0] + 2, q[1] + 6))(p.pt_a(CHEST)))
    p.hand('a', 'an', 'b', BACKC, bend=-1); p.hand('a', 'af', 'b', SLEEVE, bend=-1)
    # 4 IMPACT: flat on his back, the thrower chest across his chest (Side Control)
    ra, rb = _at(p, 30, -7)
    p.add(F(SCTOP(0), root=ra), F(SCBOT(0), expr='pain', root=(rb[0], -p.ob[1]))); p.ob = (p.ob[0], 0)
    for k in range(4): p.add(SCTOP(k), SCBOT(k))
    LAYFROM['LateralDrop'] = 4
    return p.a, p.b, 4, 'Lateral Drop', 'SideControl', {1: [('puff', (40, 62))], 4: [('dustBig', (40, 63))]}, [3]

OVER['LateralDrop'] = [3]
ROWS['LateralDrop'] = lateraldrop; INTENT['LateralDrop'] = lateraldrop.__doc__

# ======================= picks and snaps (2026-12-16): Ankle Pick, Snap Down, Arm Spin (Duck Under = approved clinchDuckUnder) =====
# Study: /mnt/project-files/balance-sheet/picks-snaps-study-v1.md
HEADF = (35, 14)      # the front of his face / forehead (the collar-tie hand drives it back)
NAPE2 = (30, 19)      # the back of the neck (collar tie)
WRIST = (44, 34)      # his near wrist, arm hanging forward in the tie
UPARM = (36, 27)      # his upper arm (two-on-one)

def anklepick():
    """Ankle Pick (Wrestling): the collar-tie hand snaps his head down and forward, so he steps forward and his weight lands
    on the lead foot; the attacker changes level, steps outside that foot and drops onto his near knee, the far hand cupping
    behind the heel; the pick: the heel is pulled up toward the attacker's hip while the collar-tie hand drives the head
    back; on one leg with his head pushed back he sits straight down and rolls onto his back, the picked leg still held;
    the attacker comes up on his knees between the legs into the guard (Guard top)"""
    p = Pair('AnklePick')
    p.add(T(0), U(0, root=(0, 0)))
    # 1 the snap: collar tie pulls his head down and forward, he steps forward onto the lead foot
    p.add(F(T(0), lean=(1, 6), root=(-2, 0)),
          F(U(0), lean=(0, 9), bob=(2, 3, 2), root=(4, 0), ln=p.leg('b', 'step', (32, 42), (39, 56), 'levelR', -1)))
    p.hand('a', 'an', 'b', NAPE2, label='collar tie')
    # 2 level change: steps outside the foot and drops onto the near knee, the far hand reaching behind the heel
    p.add(F(T(0), ln='kneel-near', lf='sup-far', bob=(8, 9, 8), lean=(0, 6), root=(6, 0)),
          F(U(0), lean=(0, 7), bob=(2, 3, 2), root=(0, 0), ln=p.b[-1]['ln']))
    p.hand('a', 'an', 'b', NAPE2); p.hand('a', 'af', 'b', (38, 56), bend=-1, label='cups the heel')
    # 3 the pick: heel pulled up to the attacker's belly, the far hand driving his knee back (pull the heel, push the
    # knee); he hangs on the post leg, knee bent with the shin hanging from the held heel
    reach = dict(an=band(-55, -75), af=band(-45, -60))                                # his hands grabbing at the attacker's shoulders
    def pick(lean_b, arms_b, rx, ra):
        p.add(F(T(0), ln='kneel-near', lf='sup-far', bob=(8, 9, 8), lean=(-1, -2), root=(ra, 0), expr='squint'),
              F(U(0), lean=lean_b, bob=(2, 2, 2), root=(rx, 0), expr='squint', **arms_b,
                lf=p.leg('b', 'post', (31, 44), (28, 57), 'toe30k')))
        fb = p.b[-1]; ank = [round(v) for v in CT.to_local(fb, p.pt_a(AP_HEEL), 'B', p.ob)]
        fb['ln'] = p.leg('b', 'picked', (32, 44), ank, 'pointFwd', -1)
        q = next(x for x in NEW_B if x['name'] == fb['ln'])
        p.hand('a', 'an', 'b', (ank[0], ank[1] - 2), bend=-1, label='heel pulled up')
        kx, ky = q['kneeX'] * .3 + ank[0] * .7, q['kneeRow'] * .3 + ank[1] * .7 - 2      # the lower calf, above the heel hand
        p.hand('a', 'af', 'b', (round(kx), round(ky)), bend=1, label='far hand under the calf')
    pick((0, -7), reach, -1, -2)
    # 4 held: he tips further back on the post leg, arms flung back for balance
    pick((0, -11), dict(an=band(-80, -110), af=band(-70, -100)), -1, 0)
    ra, rb = _at(p, 6, 15 - 6)
    # 5 IMPACT: on one leg with the heel pulled from under him he drops flat on his back (the rig's arm cannot hold the
    # heel of a seated man, so the pick lets go as he lands); the attacker comes up on both knees between the legs
    p.add(F(T(0), ln='kneel-near', lf='kneel-far', bob=(10, 11, 10), lean=(0, 6), root=ra),
          F(SB(5), root=rb, expr='pain'))
    a, b = p.a, p.b
    guard_end(a, b, 5)
    return a, b, 5, 'Ankle Pick', 'Guard', {2: [('puff', (40, 62))]}, []

AP_SEAT = (46, 34)   # the heel on the seated frame (he has sat down, the heel stays at the attacker's belt)
AP_HEEL = (40, 32)   # where the attacker pulls the heel: in front of his belly (kneeling frame, pre-bob; reach 14 from the shoulder)
ROWS['AnklePick'] = anklepick; INTENT['AnklePick'] = anklepick.__doc__

# front headlock (the Snap Down's landing; engine FrontHeadlock / FrontHeadlocked): the top sprawled over him, the bottom on his knees
FH = dict(top_bob=(13, 16, 14), top_lean=(0, 11), pdx=52, bot_dx=0, bot_dy=9)
# v2 (Christopher 2026-12-16 16:54 ET "the character in the headlock looks like their torso has been deflated": v1 squashed
# the bottom's torso with head bob 24 over hip bob 10 plus a 20 px shear): the bottom is now a quarter turn forward (rot 90)
# on his knees, the torso full length and level like a man on all fours, no shear, no head bob
def FHTOP(**o):
    """sprawled over his head: hips low and back, the rear leg long behind on the toes, the front foot planted; chest on the
    back of his head, near arm round the neck, far hand on his far triceps"""
    d = F(T(0), bob=FH['top_bob'], lean=FH['top_lean'], ln='fh-sink-n', lf='fh-sink-f', expr='squint'); d.update(o); return d
# v3.2 (Christopher 2026-12-16 "legs posture looks strange": the hips sat level with the chest, so the legs dropped steeply
# with the knee above the hip-toe line): hips sunk 4 px, torso shear -10 rises to the chest on his head, both legs straight
# back on the toes in one line, the far foot 2 px further back so two legs read
FH3 = dict(tdy=6, lean=(0, -10), pdx=54)
def FHTOP3(**o):
    """v3 (Christopher 2026-12-16 17:17 ET "further development needed"): sprawled out flat over him, a quarter turn forward
    (rot 90): legs long behind on the toes, hips heavy and low, the torso rising a little to the chest (lean -6 lifts the
    shoulders once turned), the chest on the back of his head; near arm wrapped under his neck, far hand on his far triceps"""
    d = F(T(0), bob=(0, 0, 0), lean=FH3['lean'], ln='fht-n', lf='fht-f', expr='squint', rot=(90, 0, FH3['tdy'], False)); d.update(o); return d
NEW_A += [P('fht-n', 33, 44, 37, 51, 40, 58, 'levelR'),     # upright forward-down -> turned: straight leg back, toes tucked on the mat (levelR turns to a foot standing on its toes, sole back)
          P('fht-f', 31, 44, 35, 52, 38, 60, 'levelR')]
def FHBOT(**o):
    """on both knees, a quarter turn forward (rot 90): thighs down to the mat, shins along it, toes tucked; the torso level
    and full length like a man on all fours, the head low and trapped under the top's chest, hands posted on the mat"""
    d = F(U(0), bob=(0, 0, 0), lean=(0, 0), ln='fhb-near', lf='fhb-far', an=band(-80, -60), af=band(-86, -66), expr='pain', root=(0, 0),
          rot=(90, FH['bot_dx'], FH['bot_dy'], False)); d.update(o); return d
NEW_B += [P('fhb-near', 33, 42, 41, 43, 42, 54, 'levelR'),     # upright: thigh forward (hip flexed 90), shin down -> turned: thigh down to the knee, shin on the mat
          P('fhb-far', 31, 42, 39, 44, 40, 55, 'levelR')]
NEW_A += [P('fh-sprawl-n', 33, 48, 29, 53, 22, 57, 'toe30k'),    # v1 (Snap Down impact frame): rear leg long behind, toes on the mat
          P('fh-sprawl-f', 31, 48, 36, 53, 34, 58, 'levelR'),    # front foot planted under the hips
          P('fh-sink-n', 33, 55, 26, 57, 19, 57, 'toe30k'),      # v2 headlock: hips sunk in the sprawl, near leg long behind on the toes
          P('fh-sink-f', 31, 55, 34, 59, 27, 60, 'levelR')]      # far knee down on the mat, shin back
NECK_FH = (31, 18)    # the back of his neck (the top's near arm wraps here)
TRI_FH = (34, 27)     # his triceps

def snapdown():
    """Snap Down (Wrestling): from the collar tie and the inside elbow, a sharp downward jerk: the attacker steps back and
    throws his hips away as his hands drive the head to the mat; the man folds at the waist, his hands and knees hit the
    mat in front of the attacker and his head ends trapped under the attacker's chest; the attacker sprawls over him, chest
    on the back of his head, near arm round the neck: the front headlock (no throw, no flight)"""
    p = Pair('SnapDown')
    p.add(T(0), U(0, root=(0, 0)))
    # 1 he pushes into the tie (posture up); the attacker's hands set: collar tie on the neck, the other hand cupping the elbow
    p.add(F(T(0), lean=(0, 2), root=(0, 0)), F(U(0), lean=(0, 7), bob=(1, 2, 1), root=(1, 0)))
    p.hand('a', 'an', 'b', NAPE2, label='collar tie'); p.hand('a', 'af', 'b', (38, 33), label='inside elbow')
    # 2 IMPACT (the snap): steps back, hips thrown back, both hands yank down; his head snaps down past his own knees (held)
    p.add(F(T(0), bob=(4, 6, 5), lean=(0, 9), ln='fh-sprawl-n', lf='fh-sprawl-f', root=(-5, 0), expr='squint'),
          F(U(0), lean=(-1, 15), bob=(4, 10, 8), root=(-3, 0), expr='pain', an=band(-30, -40), af=band(-25, -35)))
    p.hand('a', 'an', 'b', NECK_FH, bend=1, label='snaps the head'); p.hand('a', 'af', 'b', TRI_FH, bend=1)
    # 3 held: his knees buckle
    p.add(F(p.a[-1]), F(U(0), lean=(-1, 15), bob=(7, 13, 11), root=(0, 0), expr='pain', ln='half-near', lf='kneel-far', an=band(-25, -30), af=band(-20, -25)))
    p.hand('a', 'an', 'b', NECK_FH, bend=1); p.hand('a', 'af', 'b', TRI_FH, bend=1)
    # 4 his knees and hands hit the mat; the attacker drops his hips and shoots his legs back (sunk, kneeling over him)
    p.add(FHTOP(root=(-1, 0)), FHBOT(root=(-1, 0)))
    p.hand('a', 'an', 'b', NECK_FH, bend=1, label='round the neck'); p.hand('a', 'af', 'b', TRI_FH, bend=1)
    ra, rb = _at(p, FH_X, 27 - FH_X - FH['pdx'])
    p.a[-1]['root'] = (p.a[-1]['root'][0] + ra[0], 0); p.oa = (p.oa[0] + ra[0], p.oa[1])
    p.b[-1]['root'] = (p.b[-1]['root'][0] + rb[0], 0); p.ob = (p.ob[0] - rb[0], p.ob[1])
    # 5-8 the front headlock (idle): sprawled flat, chest on the back of his head; he hand-fights the wrapped wrist on 6-7
    for k in range(4):
        p.add(FHTOP3(bob=(0, 0, k % 2)), FHBOT(bob=(0, k % 2, 0)))
        if k == 0:
            ra, rb = _at(p, FH_X - 8, 27 - (FH_X - 8) - FH3['pdx'])
            p.a[-1]['root'] = (p.a[-1]['root'][0] + ra[0], 0); p.oa = (p.oa[0] + ra[0], p.oa[1])
            p.b[-1]['root'] = (p.b[-1]['root'][0] + rb[0], 0); p.ob = (p.ob[0] - rb[0], p.ob[1])
        fh_grips(p, k)
    return p.a, p.b, 2, 'Snap Down', 'FrontHeadlock', {2: [('puff', (30, 62))]}, []
FH_X = -6
THROAT_FH, FARTRI_FH = (37, 20), (29, 30)   # under his chin (the wrap), his far triceps
def fh_grips(p, k):
    """v3 headlock contacts: near arm under the neck, far hand on the far triceps; on idle frames 1-2 his near hand comes
    off the mat to pull at the wrapped wrist (hand fighting), frames 0 and 3 posted"""
    p.hand('a', 'an', 'b', THROAT_FH, bend=-1, label='wrap under the neck'); p.hand('a', 'af', 'b', FARTRI_FH, bend=1, label='far triceps')
    if k in (1, 2):
        P = CT.to_pair(p.b[-1], THROAT_FH, 'B', p.ob); P = (P[0] + 2, P[1] + 1)
        p.hand('b', 'an', 'a', CT.to_local(p.a[-1], P, 'A', p.oa), bend=1, label='pulls at the wrist')
OVER['SnapDown'] = [3, 5, 6, 7, 8]   # v3: frame 4 (kneeling over him) draws his head over the top; the sprawl (5-8) lays the top's chest over his head
ROWS['SnapDown'] = snapdown; INTENT['SnapDown'] = snapdown.__doc__

def emit_front_headlock():
    """frontHeadlockTop / frontHeadlockBottom: the Snap Down's last 4 frames as a paired position idle (engine FrontHeadlock /
    FrontHeadlocked; until now the testbed drew that position with the clinch idles)"""
    CUR[0] = 'SnapDown'
    a, b = snapdown()[:2]
    a, b = [F(f, root=(0, 0)) for f in a[-4:]], [F(f, root=(0, 0)) for f in b[-4:]]
    lay = ['frontHeadlockBottom far-arm, body (on his knees, head low)', 'frontHeadlockTop far-arm, body (sprawled over him, chest on his head)',
           'frontHeadlockBottom arms (posting on the mat)', 'frontHeadlockTop arms (round the neck, on the triceps)']
    pair = {'rule': 'paired position idle: frontHeadlockTop (E, the controlling fighter) with frontHeadlockBottom (W); the partner pivot sits partnerDx px ahead',
            'partnerDx': FH3['pdx'], 'layering': lay, 'throwerOverFrames': [0, 1, 2, 3]}
    cand = 'E/W candidate v1 2026-12-16 ({}), awaiting user approval'
    out = []
    for name, base, fr_, newp, other, who, intent in (
            ('frontHeadlockTop', HT, a, NEW_A, 'frontHeadlockBottom', 'self', FHTOP3.__doc__),
            ('frontHeadlockBottom', HB, b, NEW_B, 'frontHeadlockTop', 'partner', FHBOT.__doc__)):
        sp = build(base, name, fr_, newPoses=newp, status=cand.format(name), intent='Front Headlock: ' + intent.strip(),
                   pair=dict(pair, partner=other, top=who), clips={'rule': f'position idle loop; the partner plays {other}', name: {'frames': [0, 1, 2, 3], 'fps': 6, 'loop': True}},
                   rmRule='in place', bobRule='a slow breath')
        sp.pop('approved', None); sp['fps'] = 6; sp['cell'] = WIDE; flips(sp, fr_)
        if name.endswith('Bottom'): nolag(sp, fr_)
        save(sp, D + name + '.json'); out.append(name)
    return out

def armspin():
    """Arm Spin (Greco-Roman; the "slightly less aerial" cousin of the Arm Throw): a two-on-one on his near arm, both hands
    clamping wrist and upper arm; the attacker turns his back in under the arm and drops straight onto both knees, torquing
    the shoulders so the clamped arm wheels him over the attacker's shoulder in a low, tight arc close to the mat (never
    high over the back); he turns over and lands flat on his back beyond the attacker (Prone, behind, as the Hip Toss);
    the attacker, still on his knees and facing him, comes up into his guard"""
    two = dict(an=band(-75, -95), af=band(-70, -90))
    wrap = dict(an=band(-110, 60), af=band(-60, -150))
    knees = dict(ln='kneel-near', lf='kneel-far')
    a = [T(0), T(1, **two),
         T(2, **wrap, root=(4, 0)),                                                                   # 2 turns in under the arm
         T(3, **knees, **wrap, bob=(10, 11, 10), lean=(0, 7), root=(2, 0)),                           # 3 drops onto both knees
         T(3, **knees, **wrap, bob=(10, 12, 10), lean=(0, 11)),                                        # 4 the spin: shoulders torque down
         T(4, **knees, bob=(10, 12, 10), lean=(0, 12), an=band(-30, -10), af=band(-20, -40)),          # 5 he goes over low
         T(5, **knees, bob=(10, 11, 10), lean=(0, 10), an=band(-20, -30), af=band(-15, -35)),          # 6 IMPACT (held)
         T(5, **knees, bob=(10, 11, 10), lean=(0, 8), an=band(-20, -30), af=band(-15, -35))] + RISE   # 7 held, 8-11 rises facing him
    b = [U(0), U(1, an=band(-80, -85)), U(2, root=(4, 0)),
         U(3, rot=(90, 0, -AS_LOW[0], False), root=(6, 0)),                                            # 3 pulled over the shoulder, head down
         U(4, rot=(180, 0, -AS_LOW[1], False), root=(30, 0)),                                          # 4 upside down, low past the attacker (onion)
         U(5, root=(AS_FAR, 0)), U(6, root=(4, 0)), U(7, root=(0, 0)), U(8)] + [U(k) for k in range(9, 12)]  # 5 turning down, 6 IMPACT flat on his back
    return a, b, 6, 'Arm Spin', 'Prone', {3: [('puff', (30, 62))]}, [4]
AS_LOW = (8, 6)
AS_FAR = 28   # his flight past the kneeling attacker: the head must land clear of the attacker's knees   # rot dy of the over-the-shoulder frames: lower than the Hip Toss (16, 17), the attacker is on his knees
OVER['ArmSpin'] = [3, 4]
ROWS['ArmSpin'] = armspin; INTENT['ArmSpin'] = armspin.__doc__

# ---------------- back clinch (2026-12-17): Rear Drag (Mat Return reuses the approved backClinchMatReturn pair) ---------
# start: backClinchHold (E) / backClinchHeld (W row, faceFlip: both look E), partnerDx 12; study balance-sheet/back-clinch-study-v1.md
BKH0, BKD0 = load(D + 'backClinchHold.json'), load(D + 'backClinchHeld.json')
NEW_A += _borrow(HT0, [BKH0]); NEW_B += _borrow(HB0, [BKD0])
def BK(k, **o): d = fr(BKH0, k); d['root'] = (0, 0); d['flip'] = False; d.update(o); return d
def BKD(k, **o): d = fr(BKD0, k); d['root'] = (0, 0); d['flip'] = True; d.update(o); return d
PDX['RearDrag'] = 12
RD = dict(fall=(6, 40, 4), rdx=10)
GUARD_DX = 12   # guardTop / guardBottom partnerDx   # receiver E-row steps on frames 3-5; flipped receivers turn the other way: rot 90 = on his back, head behind him (W)
BELT_RD = (31, 40)   # the front of his belt (the locked hands), his own upright frame
B = lambda name, hx, hr, kx, kr, fx: {'name': name, 'construction': 'band', 'hipX': hx, 'hipRow': hr, 'kneeX': kx, 'kneeRow': kr, 'footX': fx, 'wrapRow': 56, 'foot': 'flat'}
NEW_A += [B('rd-back-n', 33, 43, 30, 50, 25),     # near foot stepped back, foot flat
          B('rd-brace-f', 30, 43, 33, 50, 31),    # far leg bent under him, braced
          B('rd-lunge-n', 33, 44, 38, 50, 37),    # low: near knee forward over the foot
          B('rd-out-f', 30, 44, 25, 51, 19)]      # far foot stepped back and out, long
def reardrag():
    """Rear Drag (rear body-lock drag-down): the holder sinks his hips under the man's and pulls the lock to his belt, chest
    up into the shoulder blades; steps back so the man's hips come back over his heels (posture broken, heels sliding);
    steps the far foot back and out, hips turned off the line, clearing the space behind him; drags him down past the near
    hip: he goes over backwards and lands flat on his back behind where the holder stood, head away from the holder; the
    holder, already turned to him, follows him down onto his knees between the legs: Guard (holder Guard top, man Guard bottom)"""
    p = Pair('RearDrag')
    p.add(BK(0), BKD(0))
    lock = lambda: (p.hand('a', 'an', 'b', BELT_RD, label='body lock'), p.hand('a', 'af', 'b', (BELT_RD[0] - 2, BELT_RD[1] + 1)))
    # 1 set: hips under his, lock pulled tight, chest up into his back
    p.add(BK(1, lean=(0, 1), root=(-1, 0)), BKD(1, lean=(-1, -2), root=(1, 0), expr='squint'))
    # 2 posture break: near foot back, he tips back over his heels, the feet sliding out in front
    p.add(BK(2, bob=(3, 3, 3), lean=(-1, -3), root=(-4, 0), ln='rd-back-n', lf='rd-brace-f'),
          BKD(2, bob=(3, 3, 3), lean=(-2, -8), root=(5, 0), expr='squint', ln=p.leg('b', 'slide-n', (32, 44), (37, 57), 'toe30k'), lf=p.leg('b', 'slide-f', (31, 44), (34, 57), 'toe30k'),
              an=band(25, -95), af=band(20, -100)))   # his hands fighting the locked hands at his belly
    lock()
    # 3 steps out: far foot back and out, hips turned off the line, low; he is past balance, a leg kicking up
    p.add(BK(3, bob=(6, 7, 6), lean=(-1, -5), root=(-3, 0), ln='rd-lunge-n', lf='rd-out-f'),
          F(SB(3), flip=True, root=(RD['fall'][0], 0), expr='pain'))
    lock()
    # 4 the drag: down past the near hip; he goes over backwards (the quarter-turn blur frame, still in the air)
    # the holder pivots with him (turns to face the fall), the lock still on, driving him down
    p.add(BK(0, flip=True, bob=(7, 8, 7), lean=(0, 4), root=(-16, 0), ln='rd-lunge-n', lf='rd-out-f', expr='squint'),
          F(SB(4), flip=True, rot=(90, RD['rdx'], -4, False), root=(RD['fall'][1], 0), expr='pain'))
    lock()
    # 5 IMPACT: flat on his back (held); the holder, turned to him, stays bent over him, hands following him down
    p.add(BK(0, flip=True, bob=(7, 8, 7), lean=(0, 6), root=(2, 0), ln='rd-lunge-n', lf='rd-out-f', an=band(-15, -35), af=band(-20, -40), expr='squint'),
          F(SB(5), flip=True, rot=(90, RD['rdx'], 0, True), root=(RD['fall'][2], 0), expr='pain'))
    p.add(F(p.a[-1], root=(0, 0)), F(SB(6), flip=True, rot=(90, RD['rdx'], 0, True)))
    # 7 v1.1 (Christopher 2026-12-17 "rear drag should end in guard"): steps in between his legs and drops a knee, his legs
    # coming up; 8 both knees down in his guard; 9-12 the guard idle (the guard pair mirrored: flipped guardBottom = rot 90)
    ra, _ = _at(p, p.ob[0] + GUARD_DX, PDX['RearDrag'] - p.ob[0])
    h = (ra[0] // 2, 0)
    p.add(F(GTOP(0), flip=True, bob=(7, 8, 8), lean=(0, 6), ln='rd-lunge-n', lf='kneel-far', root=h),
          F(GBOT(0), flip=True, rot=(90, RD['rdx'], 0, True), an=band(-30, -110), af=band(-26, -100), expr='squint'))
    p.add(F(GTOP(0), flip=True, bob=(10, 10, 11), lean=(0, 4), root=(ra[0] - h[0], 0)),
          F(GBOT(0), flip=True, rot=(90, RD['rdx'], 0, True), expr='squint'))
    for k in (1, 2, 3, 0):
        p.add(F(GTOP(k), flip=True), F(GBOT(k), flip=True, rot=(90, RD['rdx'], 0, True)))
    LAYFROM['RearDrag'] = 7
    return p.a, p.b, 5, 'Rear Drag', 'Guard', {2: [('puff', (24, 62))]}, []
ROWS['RearDrag'] = reardrag; INTENT['RearDrag'] = reardrag.__doc__

# ======================= Seoi-Otoshi (2026-12-30): the level-change shoulder drop, one pair for the Judo and the Karate row =====
# Starts at range like a shot (guard vs guard, partnerDx 47), not from the clinch.
NEW_A += [P('so-bar', 31, 52, 23, 54, 14, 57, 'toe30k')]       # Seoi-Otoshi: leg stretched back along the mat across his shins, below his knees
def seoiotoshi():
    """drop shoulder throw: a level change and a deep step in from range, both fists taking his sleeve and lapel; the
    thrower spins under him and falls onto one knee, the other leg stretched back along the mat as a bar across his
    shins; he is pulled DOWN over the shoulder (no lift), a low tight wheel past the thrower's head, flat on his back in
    front (Prone); the thrower, still on the knee, draws the leg in and rises"""
    p = Pair('SeoiOtoshi')
    G = lambda **o: F(dict(fr(SDLH0, 0), root=(0, 0), flip=False), **o)
    p.add(dict(fr(SDL0, 0), root=(0, 0), flip=False), G())
    p.add(dict(fr(SDL0, 1), root=(5, 0), flip=False), G())                                             # 1 level change
    p.add(F(T(1), flip=False, bob=(5, 6, 5), lean=(1, 6), root=(12, 0), ln='guard-low-rear', lf='guard-low-lead'), G())   # 2 deep step in, both grips
    p.hand('a', 'an', 'b', (36, 24), bend=1, label='lapel'); p.hand('a', 'af', 'b', (38, 28), bend=1, label='sleeve')
    # 3 spins under him, sinking; he is drawn up onto his toes over the shoulder
    p.add(F(T(3), bob=(5, 6, 5), lean=(0, 5), root=(7, 0), ln='to-bar', lf='to-sup', an=band(-60, -160), af=band(-70, -165)),
          G(lean=(1, 8), bob=(2, 4, 3), root=(3, 0), expr='squint', an=band(-60, -85), af=band(-55, -80)))
    # 4 on one knee, the other leg barring his shins; he tips over the shoulder
    p.add(F(T(3), bob=(10, 12, 11), lean=(0, 9), ln='kneel-near', lf='so-bar', an=band(-70, -115), af=band(-65, -110), expr='squint'),
          DIVE(U(3), 90, -18, root=(18, 0), an=band(-80, -85), af=band(-75, -80), expr='pain'))
    # 5 pulled down past the head, upside down and low (no ghost: it covered the thrower's face)
    p.add(F(T(4), bob=(10, 13, 11), lean=(0, 10), ln='kneel-near', lf='so-bar', an=band(-35, -60), af=band(-30, -55), expr='squint'),
          DIVE(U(4), 180, -23, root=(30, 0), expr='pain'))
    # 6 IMPACT (held): flat in front, both fists driven down to the mat over him
    p.add(F(T(6), bob=(10, 13, 11), lean=(0, 10), ln='kneel-near', lf='so-bar', an=band(-25, -35), af=band(-30, -40)), F(U(6), root=(0, 0), expr='pain'))
    want = p.oa[0] - 43; r = p.ob[0] - want; p.b[-1]['root'] = (r, 0); p.ob = (want, 0)
    p.add(F(T(6), bob=(10, 13, 11), lean=(0, 10), ln='kneel-near', lf='so-bar', an=band(-25, -35), af=band(-30, -40)), F(U(7), root=(0, 0), expr='pain'))
    p.add(F(T(8), bob=(10, 11, 11), lean=(0, 6), ln='kneel-near', lf='kneel-far', an=band(-25, -50), af=band(-35, -60)), F(U(8), root=(0, 0)))   # 8 draws the leg in
    p.add(F(T(9), bob=(6, 7, 6), lean=(0, 5), ln='kneel-near', lf='sup-far'), F(U(9), root=(0, 0)))               # 9 up off the knee
    for k in (10, 11, 12): p.add(T(k), F(U(k), root=(0, 0)))
    return p.a, p.b, 6, 'Seoi-Otoshi', 'Prone', {4: [('puff', (24, 62))]}, []
ROWS['SeoiOtoshi'] = seoiotoshi; INTENT['SeoiOtoshi'] = seoiotoshi.__doc__; PDX['SeoiOtoshi'] = 47; OVER['SeoiOtoshi'] = [4]
COUNTER['SeoiOtoshi'] = 'level-change throw from range (guard vs guard, partnerDx 47)'

# ---- carries v3 (2026-12-30, "Lets fix those"): the thrower turns side-on under the man, so he faces the camera (front view
# spliced in by tools/carry_front.py) and the man lies across his shoulders, belly down, belt behind the head, trunk and legs
# hanging. He rolls off over the front onto his back; the pair ends mirrored (the fighters have changed sides) in Side Control.
def _mir(f, **o):    # a Side Control frame seen from the other side: faceFlip, quarter turn the other way
    d = F(f); a, dx, dy, sn = d['rot']; d['rot'] = ((360 - a) % 360, -dx, dy, sn); d['flip'] = True; d.update(o); return d
CARRY3 = dict(ax=17, neck=dict(kneel=30, squat=27, stand=17), belt=3)

def carry3(stand):
    row = 'KataGuruma' if stand else 'FiremansCarry'
    p = Pair(row); sp = {'A': {0: ['clinchHold', 'E', 0]}, 'B': {0: ['clinchHeld', 'W', 0]}}; low = 'squat' if stand else 'kneel'; ax = CARRY3['ax']
    def front(h, kneel, fb, x=None):       # thrower from the front (helper frame h), centred at pair x ax + 32
        p.add(F(T(0), root=((ax if x is None else x) - p.oa[0], 0)), fb); sp['A'][len(p.a) - 1] = [h, kneel, 0]
    hang = lambda: dict(ln=p.leg('b', 'hang-n', (32, 42), (40, 54), 'toe30k', -1), lf=p.leg('b', 'hang-f', (31, 42), (38, 55), 'toe30k', -1))
    def drape(y, h, kneel, expr='squint'):
        front(h, kneel, DIVE(U(0), 90, 0, root=(0, 0), expr=expr, lean=(0, 6), an=band(-85, -80), af=band(-70, -75), **hang()))
        p.place_b((33, 40), (ax + 32 + CARRY3['belt'], y))
    neck = CARRY3['neck']
    p.add(T(0), U(0, root=(0, 0)))                                                                       # 0 the tie
    p.add(F(T(0), **KNEE_DROP, bob=(5, 6, 5), lean=(0, 5), root=(7, 0)), F(U(0), lean=(0, 5), root=(0, 0)))    # 1 level change, pulls the arm
    p.hand('a', 'af', 'b', SLEEVE, bend=1, label='sleeve'); p.hand('a', 'an', 'b', (33, 44), bend=1, label='thigh')
    front(1 if stand else 9, 0 if stand else 1, F(U(0), lean=(0, 9), bob=(2, 3, 2), root=(1, 0), an=band(-95, -80), af=band(-70, -60), expr='squint'))   # 2 turned in under him
    drape(neck[low], 2 if stand else 7, not stand); drape(neck[low] - 1, 3 if stand else 8, not stand)                                    # 3-4 loaded
    if stand: drape(neck['stand'], 0, False); drape(neck['stand'], 4, False)                          # 5-6 stands up with him
    k = len(p.a)                                                                                       # bows: he rolls off over the front, back to the camera
    front(10 if stand else 6, not stand, F(U(0), root=(0, 0))); sp['B'][k] = [32, 38 if stand else 47]
    p.place_b((32, 42), (ax + 34, 42)); p.b[-1]['root'] = (p.b[-1]['root'][0], -p.ob[1] + p.b[-1]['root'][1]); p.ob = (p.ob[0], 0)
    if stand:                                                                                          # falling, on his back
        front(5, False, F(U(0), flip=True, rot=(90, 0, 4, False), root=(0, 0), expr='pain', an=band(-120, -150), af=band(-130, -160), **hang())); p.place_b((32, 42), (ax + 30, 50))
    act = len(p.a); bx = CARRY3.get('bx', 14)
    def pin(k, **o): p.add(_mir(SCTOP(k)), _mir(SCBOT(k), **o))
    if stand:                                                                                          # IMPACT from standing height, held; then kneels to him
        front(5, False, _mir(SCBOT(0), expr='pain', root=(0, 0))); r = p.ob[0] - bx; p.b[-1]['root'] = (r, -p.ob[1]); p.ob = (bx, 0)
        front(5, False, _mir(SCBOT(0), root=(0, 0))); front(6, True, _mir(SCBOT(1), root=(0, 0)))
        LAYFROM[row] = len(p.a); pin(0); f = p.a[-1]; f['root'] = (bx + 4 - p.oa[0], 0); p.oa = (bx + 4, 0)
    else:
        LAYFROM[row] = act; pin(0, expr='pain'); p.a[-1]['root'] = (bx + 4 - p.oa[0], 0); p.oa = (bx + 4, 0)
        p.b[-1]['root'] = (p.ob[0] - bx, -p.ob[1]); p.ob = (bx, 0)
        pin(0)
    for k in range(1 if stand else 0, 4): pin(k)
    OVER[row] = [k for k in sp['A'] if 0 < k < act - (2 if stand else 1)]
    import json as _j, os as _o
    f = _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'carry_splice-%s.json' % row); open(f, 'w').write(_j.dumps(sp) + '\n')
    return p.a, p.b, act, 'Kata Guruma' if stand else "Fireman's Carry", 'SideControl', {2: [('puff', (22, 62)), ('puff', (44, 62))]}, []
CARRY_ROWS = ('FiremansCarry', 'KataGuruma')
def _carry_fx(k):   # dust driven out at his head and his feet: a cloud over the body hid him
    return fxrec({k: [('puff', (5, 62)), ('puff', (58, 62)), ('lines', (10, 40))], k + 1: [('speck', (5, 57)), ('speck', (59, 57))]}, 'the landing drives dust out at his head and feet, which breaks up')
def firemanscarry_v3():
    """Fireman's Carry (wrestling): pulls the near arm, drops onto both knees side-on under him, head under the armpit, one hand
    keeping the arm down on the chest, the other round the thigh; he lies across the shoulders, belly down, belt behind the
    thrower's head, trunk and legs hanging; the thrower bows and rolls him over the front, back to the viewer, flat onto the
    mat, going down with him chest on chest into Side Control. Never stands up"""
    return carry3(False)
def kataguruma_v3():
    """Kata Guruma (judo shoulder wheel): side-on under him in a deep squat, back straight; stands up with him across the
    shoulders, belt behind the head (held); bows and wheels him off the shoulders; he falls from standing height flat on his
    back while the thrower stays on his feet over him, then the thrower kneels down across him into Side Control"""
    return carry3(True)
ROWS.update({'FiremansCarry': firemanscarry_v3, 'KataGuruma': kataguruma_v3})
INTENT.update({'FiremansCarry': firemanscarry_v3.__doc__, 'KataGuruma': kataguruma_v3.__doc__})

WIDE = {'size': 96}
LANDX = {}   # row -> receiver landing dust x (frame-local) where the default 18 misses his body

def emit(row):
    CUR[0] = row
    a, b, act, name_, land, afx, onion = ROWS[row]()
    n = len(a); assert len(b) == n, (row, len(a), len(b))
    name = 'throw' + row
    dy = sum(f['root'][1] for f in b)
    if dy: b[-1] = F(b[-1], root=(b[-1]['root'][0], b[-1]['root'][1] - dy))
    pdx = PDX.get(row, 27)
    pair = lambda other: {'rule': COUNTER.get(row, 'paired throw from the clinch (clinchHold / clinchHeld, partnerDx 27)'), 'partner': other, 'partnerDx': pdx,
                          'layering': LAY, 'layeringRule': 'the clinch layers until the Mount/Guard layering starts' if land in ('Mount', 'Guard', 'SideControl', 'BackControl', 'NorthSouth') else 'the clinch layers throughout', 'landing': land,
                          **({'mountLayering': {'fromFrame': LAYFROM.get(row, act + 3), 'order': MLAY}} if land == 'Mount' else {}),
                          **({'mountLayering': {'fromFrame': LAYFROM.get(row, act + 2), 'order': GLAY, 'bottomOver': True}} if land == 'Guard' else {}),
                          **({'mountLayering': {'fromFrame': LAYFROM.get(row, act), 'order': SCLAY, 'bottomOver': True}} if land == 'SideControl' else {}),
                          **({'mountLayering': {'fromFrame': LAYFROM.get(row, act), 'order': NST0['pair']['layering']}} if land == 'NorthSouth' else {}),
                          **({'legsOver': dict(BCT0['pair']['legsOver'], fromFrame=LAYFROM.get(row, act)), 'backControlLayering': BCT0['pair']['layering']} if land == 'BackControl' else {}),
                          **({'throwerOverFrames': OVER[row], 'throwerOverRule': 'on these frames the thrower (turned in, the receiver on his back) is drawn over the receiver: held far arm, holder far arm, held body, holder body, holder arms, held arms'} if row in OVER else {})}
    nxt = {'Prone': ('guard', 'prone'), 'BothProne': ('prone', 'prone'), 'ArmbarChain': ('prone', 'prone'), 'Mount': ('mountTop', 'mountBottom'), 'Guard': ('guardTop', 'guardBottom'), 'SideControl': ('sideControlTop', 'sideControlBottom'), 'BackControl': ('backControlTop', 'backControlBottom'), 'NorthSouth': ('northSouthTop', 'northSouthBottom'), 'FrontHeadlock': ('frontHeadlockTop', 'frontHeadlockBottom')}[land]
    eff = {'Prone': 'prone 1rd; breaks the hold', 'ArmbarChain': 'Arm bar chained from Yoko Wakare: Maintained Submission (frames 6-9 loop), Cripple', 'BothProne': 'both prone 1rd; breaks the hold; the thrower may chain Arm bar (throwYokoWakareArmbar)', 'Mount': 'takedown to Mount (user Mounting, target Mounted)', 'Guard': 'takedown to Guard (user Guard top, target Guard bottom)', 'SideControl': 'takedown to Side Control (user Side Control top, target Side Control bottom)', 'BackControl': 'lift to Back Control (user Back Control top, target Back Control bottom)', 'NorthSouth': 'lift to North-South (user North-South top, target North-South bottom)', 'FrontHeadlock': 'snap down to the Front Headlock (user FrontHeadlock, target FrontHeadlocked)'}[land]
    s = build(HT, name, a, newPoses=NEW_A, status=CAND.format(name_ + ', thrower'), intent=name_ + ' (thrower): ' + INTENT[row].strip(),
              pair=pair(name + 'Hit'), clips={'rule': ('plays from the guard at range; ' if row == 'SeoiOtoshi' else 'plays as a counter to the shot; ' if row in COUNTER else 'plays from clinchHold; ') + f'the partner plays {name}Hit (next: {nxt[0]})', name: {'frames': list(range(n)), 'fps': 12, 'next': nxt[0]}},
              events=events(n, act, name, eff), fx=fxrec(afx, 'dust where the feet drive') if afx else None,
              rmRule='per-frame step (screen px)', bobRule='per frame (see intent)')
    s.pop('approved', None); s['sheetRow'] = name_; flips(s, a); s['cell'] = WIDE
    if row in CARRY_ROWS: s['lean'].update(bend='hip', pelvisUpright=True)      # rigid trunk, no sheared torso
    save(s, D + name + '.json')
    t = build(HB, name + 'Hit', b, newPoses=NEW_B, status=CAND.format(name_ + ', receiver'), intent=name_ + ' (receiver): ' + INTENT[row].strip(),
              pair=pair(name), clips={'rule': f'plays on the held fighter; ends {nxt[1]}', name + 'Hit': {'frames': list(range(n)), 'fps': 12, 'next': nxt[1]}},
              fx=_carry_fx(act) if row in CARRY_ROWS else land_fx(act, LANDX.get(row, 18)), rmRule='per-frame step (screen px)', bobRule='per frame (see intent)')
    t.pop('approved', None); flips(t, b); nolag(t, b); t['cell'] = WIDE
    if row in CARRY_ROWS: t['lean'].update(bend='hip', pelvisUpright=True)
    save(t, D + name + 'Hit.json')
    ONION[name + 'Hit'] = onion
    return name, n

if __name__ == '__main__':
    if sys.argv[1:] == ['FrontHeadlock']: print(*emit_front_headlock()); sys.exit()
    for r in sys.argv[1:] or list(ROWS): print(*emit(r), 'onion', ONION['throw' + r + 'Hit'])
