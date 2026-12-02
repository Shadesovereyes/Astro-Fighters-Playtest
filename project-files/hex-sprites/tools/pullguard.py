import sys, os, copy
sys.path.insert(0, os.path.dirname(__file__))
from gen import load, build, save, events_for
D = '/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
A = load(D + 'clinchSweepingShoulder.json'); B = load(D + 'clinchSweepingShoulderHit.json')
band = lambda a, e: {'construction': 'band', 'angle': a, 'elbow': {'at': 8, 'angle': e}}
LIE = (270, 10, 0, True)

# ---- user (holder, starts in clinchHold): sits down and pulls the opponent on top; ends Mounted (bottom) ----
# built on the held side's spec, which already lies on the back (mountBottom)
newU = [
    {'name': 'sit-near', 'construction': 'band', 'hipX': 33, 'hipRow': 52, 'kneeX': 40, 'kneeRow': 48, 'ankle': [43, 56], 'foot': 'toe30k'},
    {'name': 'sit-far', 'construction': 'band', 'hipX': 31, 'hipRow': 52, 'kneeX': 37, 'kneeRow': 49, 'ankle': [40, 57], 'foot': 'toe30k'},
    {'name': 'guard-near', 'construction': 'band', 'hipX': 32, 'hipRow': 42, 'kneeX': 39, 'kneeRow': 46, 'ankle': [45, 50], 'foot': 'levelR'},
    {'name': 'guard-far', 'construction': 'band', 'hipX': 31, 'hipRow': 42, 'kneeX': 37, 'kneeRow': 47, 'ankle': [43, 51], 'foot': 'levelR'},
]
holdArms = (band(-82, -118), band(-90, -126))
fu = [
    dict(src=0, bob=(1, 1, 2), lean=(1, 4), ln='stance-rear', lf='stance-lead', an=holdArms[0], af=holdArms[1], root=(0, 0), expr=None),
    dict(src=0, bob=(3, 3, 3), lean=(0, -1), ln='guard-low-lead', lf='guard-low-rear', an=band(-75, -125), af=band(-82, -130), root=(-1, 0), expr=None),
    dict(src=1, bob=(10, 10, 10), lean=(0, -3), ln='sit-near', lf='sit-far', an=band(-70, -130), af=band(-76, -134), root=(-3, 0), expr=None),
    dict(src=5, ln='guard-near', lf='guard-far', an=band(-100, -140), af=band(-96, -136), rot=LIE, root=(-4, 0), expr=None),
    dict(src=5, ln='guard-near', lf='guard-far', an=band(-90, -140), af=band(-86, -136), rot=LIE, root=(0, 0), expr=None),
    dict(src=6, ln='guard-near', lf='guard-far', an=band(-80, -140), af=band(-76, -136), rot=LIE, expr=None),
    dict(src=7, ln='guard-near', lf='guard-far', an=band(-70, -150), af=band(-66, -146), rot=LIE, expr=None),
    dict(src=7, an=band(-70, -150), af=band(-60, -140), rot=LIE, expr=None),
    dict(src=8, expr=None), dict(src=9, expr=None), dict(src=10, expr=None), dict(src=11, expr=None),
]
pair = {'rule': 'paired clip, voluntary bottom transition: the user (in the clinchHold role) sits down and falls on the back, pulling the opponent down on top with the legs up in guard; the opponent lands astride and the pair ends in Mount with the user Mounted (bottom) and the opponent Mounting (top); the partner pivot sits partnerDx px ahead along the facing at the start (the clinch gap)',
        'partner': 'clinchPullGuardHit', 'partnerDx': 27, 'top': 'partner', 'layering': A['pair']['layering'],
        'mountLayering': {'fromFrame': 3, 'order': A['pair']['mountLayering']['order']}}
fxU = copy.deepcopy(B['fx'])
fxU['rule'] = 'a light dust puff where the back meets the ground (a controlled fall, not a slam)'
fxU['frames'] = [{'frame': 3, 'splash': [{'pattern': 'puff', 'at': [8, 62]}, {'pattern': 'puff', 'at': [46, 62]}]},
                 {'frame': 4, 'splash': [{'pattern': 'speck', 'at': [5, 60]}, {'pattern': 'speck', 'at': [52, 60]}]}]
su = build(B, 'clinchPullGuard', fu,
           status='E/W candidate 2026-10-15 (paired with clinchPullGuardHit; ends in Mount with the user Mounted), awaiting user approval; S/N to author',
           intent='Jiu-Jitsu Pull Guard from the clinch (abilities sheet: standing-grapple voluntary-bottom transition; the user becomes Mounted, the opponent Mounting): from the approved clinchHold idle the user grips, sits down and falls on the back, legs up in guard, dragging the opponent down on top, then lays the legs flat into the mountBottom idle (its last four frames are mountBottom frames 0-3). No pain face: the fall is the user\'s choice.',
           newPoses=newU, pair=pair, fx=fxU,
           clips={'rule': 'plays from clinchHold; the opponent plays clinchPullGuardHit on the same frames; ends Mounted (next: mountBottom, same facing)', 'clinchPullGuard': {'frames': list(range(12)), 'fps': 12, 'next': 'mountBottom'}},
           events=events_for(12, 3, 'clinchPullGuard', 'Mount: user Mounted (Poise kept), opponent Mounting', 'no displacement: both fighters keep their cells; the Mount is drawn between them'),
           bobRule='sits straight down under the grip, then lies on the back (carried by bodyRotation)',
           leanRule='leans back on the grip as it sits down',
           rotRule='quarter turns only (user ruling 2026-10-15): upright while sitting down; from frame 3 a quarter turn flat on the back (270 clockwise in E: the head goes to the back side), resting on the ground as in mountBottom',
           rmRule='per-frame step (screen px): sits back from the clinch spot as it falls')
save(su, D + 'clinchPullGuard.json')

# ---- opponent (held, starts in clinchHeld): dragged forward and down, lands astride on the knees (Mounting) ----
# built on the holder side's spec, which already kneels astride (mountTop)
heldArms = (band(-62, -100), band(-58, -96))
fo = [
    dict(src=0, bob=(2, 4, 2), lean=(0, 5), ln='guard-low-rear', lf='guard-low-lead', an=heldArms[0], af=heldArms[1], root=(0, 0)),
    dict(src=0, bob=(3, 4, 3), lean=(1, 8), ln='stance-lead', lf='drive-rear', an=band(-70, -100), af=band(-66, -96), root=(3, 0)),
    dict(src=4, bob=(5, 6, 5), lean=(1, 9), ln='stance-lead', lf='drive-rear', an=band(-40, -40), af=band(-36, -36), root=(8, 0)),
    dict(src=5, an=band(-40, -30), af=band(-46, -36), root=(10, 0)),
    dict(src=6, root=(7, 0)),
    dict(src=7, root=(5, 0)),
    dict(src=7, root=(0, 0)), dict(src=7, root=(0, 0)),
    dict(src=8), dict(src=9), dict(src=10), dict(src=11),
]
pairO = copy.deepcopy(pair); pairO['partner'] = 'clinchPullGuard'
so = build(A, 'clinchPullGuardHit', fo,
           status='E/W candidate 2026-10-15 (paired with clinchPullGuard; ends in Mount on top), awaiting user approval; S/N to author',
           intent="The opponent's side of Pull Guard, frame for frame with clinchPullGuard: yanked forward off balance as the user sits down, stumbles in, drops to the knees and lands astride the user's hips, settling into the mountTop idle (its last four frames are mountTop frames 0-3).",
           pair=pairO,
           clips={'rule': 'plays on the opponent when the user plays clinchPullGuard; ends Mounting (next: mountTop)', 'clinchPullGuardHit': {'frames': list(range(12)), 'fps': 12, 'next': 'mountTop'}},
           bobRule='pulled down off balance, then drops to the knees and sits in Mount',
           leanRule='pitched forward by the pull, upright over the Mount',
           rmRule='per-frame step (screen px): dragged forward over the falling user and lands astride')
save(so, D + 'clinchPullGuardHit.json')
print('ok')
