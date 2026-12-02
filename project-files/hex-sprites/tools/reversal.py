"""Wrestler Reversal from the bottom of the Mount (Christopher 2026-10-16: kept, bottom animation).
The bottom traps the arm, bridges, tips the top fighter back onto his back and follows him over into the Mount.
End state is the mirror of the Mount pair: the user tops facing W, the old top lies E with the head W, same pivots."""
import json, copy, sys
sys.path.insert(0, '/mnt/project-files/hex-sprites/tools')
from gen import build, save, load
D = '/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
CAND = 'E/W candidate 2026-10-16 ({}), awaiting user approval; S/N to author'
band = lambda a, e: {'construction': 'band', 'angle': a, 'elbow': {'at': 8, 'angle': e}}
HE, HEH, MT, MB, SS = (load(D + n + '.json') for n in ['mountHipEscape', 'mountHipEscapeHit', 'mountTop', 'mountBottom', 'clinchSweepingShoulder'])
HEH['expressions'] = copy.deepcopy(MB['expressions'])
P = lambda s, *names: [p for p in s['legs']['poses'] if p['name'] in names]
SWAP = 5
LYING = (270, 10, 0, True)
ML = {'fromFrame': 0, 'topSwapFrom': SWAP, 'order': ['mountBottom body, clothing, hair, eyes', 'mountTop body, clothing, hair, eyes, far arm', 'mountBottom arms', 'mountTop arms'],
      'note': 'from topSwapFrom the user is the top fighter (the roles in the order swap)'}
mtb = MT['bob']
# user (bottom -> top), facing W in the pair; Christopher 2026-10-16: smoother than the first draft, so the roll-over has in-betweens
U0 = lambda **k: dict(dict(bob=(0, 0, 0), lean=(0, 0), ln='lying-near', lf='lying-far', an=band(-70, -150), af=band(-60, -140), rot=LYING), **k)
UP = (0, 0, 0, False)
U = [
    U0(),
    U0(lean=(0, 1), an=band(-45, -115), af=band(-40, -105)),
    U0(lean=(2, 1), ln='bridge-near', lf='bridge-far', an=band(-35, -120), af=band(-30, -110)),
    U0(lean=(4, 3), ln='bridge-near', lf='bridge-far', an=band(-20, -100), af=band(-15, -95), expr='squint'),
    U0(lean=(4, 4), ln='bridge-near', lf='bridge-far', an=band(-5, -60), af=band(-5, -50), expr='squint'),
    dict(bob=(14, 14, 14), lean=(0, 8), ln='half-near', lf='half-far', an=band(-60, -40), af=band(-65, -45), rot=UP),
    dict(bob=(12, 13, 12), lean=(0, 8), ln='half-near', lf='half-far', an=band(-50, -30), af=band(-55, -35), rot=UP),
    dict(bob=(11, 12, 11), lean=(0, 8), ln='kneel-near', lf='kneel-far', an=band(-45, -30), af=band(-50, -30), rot=UP),
    dict(bob=(11, 12, 11), lean=(0, 7), ln='kneel-near', lf='kneel-far', an=band(-35, -50), af=band(-45, -30), rot=UP),
    dict(bob=(11, 11, 11), lean=(0, 6), ln='kneel-near', lf='kneel-far', an=band(-28, -80), af=band(-42, -28), rot=UP),
    dict(bob=(10, 10, 11), lean=(0, 5), ln='kneel-near', lf='kneel-far', an=band(-20, -120), af=band(-40, -25), rot=UP),
] + [dict(bob=(mtb['dy'][k], mtb['head'][k], mtb['arms'][k]), lean=(0, 4), ln='kneel-near', lf='kneel-far', an=band(-15, -150), af=band(-40, -25), rot=UP) for k in range(4)]
# old top (top -> bottom), facing E: lifted by the bridge, tipped back, falls flat (one airborne frame just off the ground), lands
KN = lambda **k: dict(dict(bob=(10, 10, 11), lean=(0, 4), ln='kneel-near', lf='kneel-far', an=band(-15, -150), af=band(-40, -25), rot=(0, 0, 0, False)), **k)
LY = lambda **k: dict(dict(bob=(0, 0, 0), lean=(0, 1), ln='lying-near', lf='lying-far', an=band(-70, -150), af=band(-60, -140), rot=LYING), **k)
T = [
    KN(),
    KN(an=band(-30, -140)),
    KN(lean=(0, 3), an=band(-40, -130), af=band(-25, -10), rot=(0, 0, -3, False), expr='squint'),
    KN(bob=(10, 9, 10), lean=(0, 0), an=band(-50, -120), af=band(10, 30), rot=(0, -1, -5, False), expr='squint'),
    KN(bob=(9, 8, 9), lean=(-1, -3), an=band(-70, -110), af=band(30, 60), rot=(0, -2, -6, False), expr='squint'),
    LY(lean=(0, 0), an=band(-95, -175), af=band(-85, -165), rot=(270, 10, -3, True), expr='squint'),
    LY(an=band(-85, -165), af=band(-75, -155), expr='pain'),
    LY(an=band(-78, -158), af=band(-68, -148), expr='pain'),
    LY(expr='pain'), LY(expr='squint'), LY(expr='squint'),
] + [LY(lean=(0, MB['lean']['dx']['head'][k])) for k in range(4)]
n = len(U)
pair = lambda partner, top: {'rule': 'paired Mount move; partnerDx 2 as in the Mount; the user starts as the bottom and ends as the top, so the end state is the mirrored Mount pair on the same pivots',
                             'partner': partner, 'partnerDx': 2, 'top': top, 'mountLayering': ML}
e = [{'frame': i, 'type': 'startup' if i < SWAP else 'active' if i == SWAP else 'recovery'} for i in range(n)]
e[SWAP].update({'move': 'Reversal', 'damage': 'none', 'effect': 'Mount reverses: user Mounting, target Mounted'})
ev = {'rule': 'per-frame gameplay data per facing; the active frame is the roll-over (provisional)', 'E': e, 'W': copy.deepcopy(e)}
ex = copy.deepcopy(MB['expressions'])
u = build(HE, 'mountReversal', U, status=CAND.format('Wrestler Reversal from the bottom of the Mount'),
          intent='Wrestler Reversal (Mounted only; ruling 2026-10-16: kept, bottom animation): from the mountBottom idle the user traps the top fighter\'s arm with both hands, bridges the hips hard, tips the mounter backward off the hips and follows him over, coming up to kneel astride; ends Mounting (mountTop) facing the other way.',
          newPoses=P(MT, 'kneel-near', 'kneel-far') + P(SS, 'half-near', 'half-far'), pair=pair('mountReversalHit', 'partner'),
          clips={'rule': 'plays from mountBottom; the top fighter plays mountReversalHit on the same frames; ends Mounting (next: mountTop; the user keeps its facing, the partner now lies head toward it)',
                 'mountReversal': {'frames': list(range(n)), 'fps': 12, 'next': 'mountTop'}},
          events=ev, rmRule='in place (both pivots stay; the roles swap)', rotRule='quarter turns only: lying (270) until the roll-over, then upright (0) kneeling astride')
t = build(HEH, 'mountReversalHit', T, status=CAND.format('top side of the Wrestler Reversal'),
          intent='The top fighter\'s side of the Reversal: one arm trapped, lifted by the bridge, tipped backward off the hips and landing flat on the back (quarter turn to 270, head to the back side) under the user; ends Mounted (mountBottom).',
          newPoses=P(MB, 'lying-near', 'lying-far'), pair=pair('mountReversal', 'self'),
          clips={'rule': 'plays on the top fighter when the mounted fighter plays mountReversal; ends Mounted (next: mountBottom, same facing)',
                 'mountReversalHit': {'frames': list(range(n)), 'fps': 12, 'next': 'mountBottom'}},
          rmRule='in place', rotRule='quarter turns only: upright, lifted by the bridge, then a quarter turn flat on the back (270 clockwise in E: the head goes to the back side), airborne one frame, then resting on the ground',
          extra={'expressions': dict(ex, frames={'E': [f.get('expr') for f in T]})}, airborne=[3, 4, 5])
for s in (u, t): s.pop('approved', None); s.pop('fx', None)
u['overlays']['noLagFrames'] = [SWAP, SWAP + 1]
u['overlays']['noLagRule'] = 'the first upright frames after lying: the hair falls follow the head with no lag (Christopher 2026-10-16: the lagged falls detached)'
u['expressions'] = dict(ex, frames={'E': [f.get('expr') for f in U]})
SSH = load(D + 'clinchSweepingShoulderHit.json'); fx = copy.deepcopy(SSH['fx'])
fx['rule'] = 'a light dust puff where the back meets the ground'
fx['frames'] = [{'frame': 6, 'splash': [{'pattern': 'puff', 'at': [8, 62]}, {'pattern': 'puff', 'at': [48, 62]}]}, {'frame': 7, 'splash': [{'pattern': 'speck', 'at': [5, 60]}, {'pattern': 'speck', 'at': [54, 60]}]}]
t['fx'] = fx
save(u, D + 'mountReversal.json'); save(t, D + 'mountReversalHit.json'); print('ok', n)
