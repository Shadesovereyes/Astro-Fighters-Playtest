import sys, os, copy
sys.path.insert(0, os.path.dirname(__file__))
from gen import load, build, save, events_for
D = '/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
A = load(D + 'clinchSweepingShoulder.json'); B = load(D + 'clinchSweepingShoulderHit.json')
band = lambda a, e: {'construction': 'band', 'angle': a, 'elbow': {'at': 8, 'angle': e}}

# ---- holder (user): sits under, hoists, slams forward and lands astride (Mounting) ----
newA = [
    {'name': 'squat-lead', 'construction': 'band', 'hipX': 33, 'hipRow': 48, 'kneeX': 39, 'kneeRow': 51, 'footX': 36, 'wrapRow': 56, 'foot': 'flat'},
    {'name': 'squat-rear', 'construction': 'band', 'hipX': 31, 'hipRow': 48, 'kneeX': 34, 'kneeRow': 52, 'footX': 27, 'wrapRow': 56, 'foot': 'flat'},
    {'name': 'hoist-lead', 'construction': 'band', 'hipX': 32, 'hipRow': 43, 'kneeX': 35, 'kneeRow': 50, 'footX': 36, 'wrapRow': 56, 'foot': 'flat'},
    {'name': 'hoist-rear', 'construction': 'band', 'hipX': 31, 'hipRow': 43, 'kneeX': 29, 'kneeRow': 50, 'footX': 26, 'wrapRow': 56, 'foot': 'flat'},
]
fa = [
    dict(src=0),
    dict(src=1, root=(0, 0), bob=(3, 3, 3), lean=(1, 6), ln='guard-low-lead', lf='guard-low-rear', an=band(-70, -100), af=band(-78, -108)),
    dict(src=1, bob=(6, 6, 6), lean=(1, 7), ln='squat-lead', lf='squat-rear', an=band(-60, -80), af=band(-66, -86), root=(1, 0)),
    dict(src=1, bob=(1, 1, 0), lean=(0, 2), ln='hoist-lead', lf='hoist-rear', an=band(-110, -150), af=band(-118, -156), root=(2, 0)),
    dict(src=1, bob=(0, 0, -1), lean=(0, 0), ln='stance-lead', lf='stance-rear', an=band(-140, -165), af=band(-146, -170), root=(4, 0)),
    dict(src=4, bob=(3, 3, 3), lean=(1, 8), ln='stance-lead', lf='drive-rear', an=band(-90, -60), af=band(-96, -66), root=(7, 0)),
    dict(src=5, root=(6, 0)),
    dict(src=6, root=(5, 0)),
    dict(src=7, root=(3, 0)),
    dict(src=7, root=(0, 0)),
    dict(src=8), dict(src=9), dict(src=10), dict(src=11),
]
pair = {'rule': 'paired clip: the holder sits under the held fighter, hoists them off the ground, turns them over and slams them flat on the back in front, then lands astride in Mount; the partner pivot sits partnerDx px ahead along the facing at the start (the clinch gap)',
        'partner': 'clinchSuplexHit', 'partnerDx': 27, 'layering': A['pair']['layering'],
        'mountLayering': {'fromFrame': 7, 'order': A['pair']['mountLayering']['order']}}
sa = build(A, 'clinchSuplex', fa,
           status='E/W candidate 2026-10-15 (paired with clinchSuplexHit; ends in Mount), awaiting user approval; S/N to author',
           intent='Wrestling Suplex from the clinch (abilities sheet: standing grapple transition that creates Mount, user gains Mount on the target): from the approved clinchHold idle the holder drops the level, sits under the held fighter, hoists them overhead, turns them over and slams them flat on the back in front, follows them down and lands astride, settling into the mountTop idle (its last four frames are mountTop frames 0-3).',
           newPoses=newA, pair=pair,
           clips={'rule': 'plays from clinchHold; the held fighter plays clinchSuplexHit on the same frames; ends Mounting (next: mountTop, same facing)', 'clinchSuplex': {'frames': list(range(14)), 'fps': 12, 'next': 'mountTop'}},
           events=events_for(14, 6, 'clinchSuplex', 'Mount: holder Mounting, slammed fighter Mounted', 'no displacement: both fighters keep their cells; the Mount is drawn between them'),
           bobRule='drops the level, rises with the hoist, then drops to the knees after the slam and sits in Mount',
           leanRule='bent under the tie, upright through the hoist, driven forward into the slam, upright over the Mount',
           rmRule='per-frame step (screen px): steps in under the hoist, drives forward through the slam and lands astride the fallen fighter')
save(sa, D + 'clinchSuplex.json')

# ---- held fighter: hoisted off the ground, turned over in the air, slammed on the back ----
newB = [
    {'name': 'dangle-near', 'construction': 'band', 'hipX': 32, 'hipRow': 42, 'kneeX': 35, 'kneeRow': 49, 'ankle': [33, 55], 'foot': 'pointDL'},
    {'name': 'dangle-far', 'construction': 'band', 'hipX': 31, 'hipRow': 42, 'kneeX': 31, 'kneeRow': 50, 'ankle': [27, 55], 'foot': 'pointDL'},
    {'name': 'kick-near', 'construction': 'band', 'hipX': 32, 'hipRow': 42, 'kneeX': 37, 'kneeRow': 47, 'ankle': [40, 53], 'foot': 'toe30k'},
    {'name': 'kick-far', 'construction': 'band', 'hipX': 31, 'hipRow': 42, 'kneeX': 29, 'kneeRow': 50, 'ankle': [24, 54], 'foot': 'pointDL'},
]
fb = [
    dict(src=0),
    dict(src=0, bob=(3, 5, 3), lean=(0, 6)),
    dict(src=1, bob=(1, 2, 1), lean=(0, 4), root=(0, 0), expr='squint'),
    dict(src=2, bob=(0, 0, 0), lean=(0, 3), ln='dangle-near', lf='dangle-far', an=band(-60, -110), af=band(-56, -106), rot=(0, 8, -8, False), expr='squint', root=(-1, 0)),
    dict(src=3, bob=(0, 0, 0), lean=(0, 1), ln='kick-near', lf='kick-far', an=band(-120, -160), af=band(-110, -150), rot=(0, 7, -11, False), expr='pain', root=(-1, 0)),
    dict(src=4, ln='kick-near', lf='kick-far', an=band(30, -170), af=band(25, -160), rot=(270, 10, -12, False), expr='pain', root=(-1, 0)),
    dict(src=5), dict(src=6), dict(src=7), dict(src=7, expr='squint'),
    dict(src=8), dict(src=9), dict(src=10), dict(src=11),
]
fx = copy.deepcopy(B['fx'])
fx['rule'] = 'a smear trails the head as the hoisted fighter is turned over; the slam throws a dust cloud with impact lines, which breaks into two puffs and specks'
fx['frames'] = [
    {'frame': 5, 'smear': {'from': -20, 'to': 80, 'radii': [30, 29, 26, 25], 'tail': 'w', 'head': 'W'}},
    {'frame': 6, 'splash': [{'pattern': 'dustBig', 'at': [18, 63]}, {'pattern': 'lines', 'at': [24, 45]}]},
    {'frame': 7, 'splash': [{'pattern': 'dustBig', 'at': [16, 63]}, {'pattern': 'puff', 'at': [6, 62]}, {'pattern': 'puff', 'at': [50, 62]}]},
    {'frame': 8, 'splash': [{'pattern': 'puff', 'at': [4, 62]}, {'pattern': 'puff', 'at': [52, 62]}]},
    {'frame': 9, 'splash': [{'pattern': 'speck', 'at': [3, 60]}, {'pattern': 'speck', 'at': [56, 60]}]},
]
pairB = copy.deepcopy(pair); pairB['partner'] = 'clinchSuplex'
sb = build(B, 'clinchSuplexHit', fb,
           status='E/W candidate 2026-10-15 (paired with clinchSuplex; ends in Mount), awaiting user approval; S/N to author',
           intent="The held fighter's side of Suplex, frame for frame with clinchSuplex: pulled down as the holder sits under, hoisted clear of the ground with the legs kicking, turned over in the air (a quarter turn, blur frame) and slammed flat on the back with pain eyes and a heavy dust splash, then raises both forearms to frame the mounting fighter (its last four frames are mountBottom frames 0-3).",
           newPoses=newB, pair=pairB, fx=fx, airborne=(3, 4, 5),
           clips={'rule': 'plays on the held fighter when the holder plays clinchSuplex; ends Mounted (next: mountBottom)', 'clinchSuplexHit': {'frames': list(range(14)), 'fps': 12, 'next': 'mountBottom'}},
           bobRule='bent over the hoist, then the lift and the turns are carried by bodyRotation',
           rotRule='quarter turns only (user ruling 2026-10-15): lifted upright off the ground (dy) for two frames, frame 5 is a blur frame already turned flat on the back (270 clockwise in E: the head goes to the back side) still in the air, from the slam it rests on the ground as in prone',
           rmRule='per-frame step (screen px): carried back a little by the hoist')
save(sb, D + 'clinchSuplexHit.json')
print('ok')
