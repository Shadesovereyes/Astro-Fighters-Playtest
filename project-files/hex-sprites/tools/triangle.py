import sys, os, copy
sys.path.insert(0, os.path.dirname(__file__))
from gen import load, build, save, events_for
D = '/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
A = load(D + 'clinchSweepingShoulder.json'); B = load(D + 'clinchSweepingShoulderHit.json')
band = lambda a, e: {'construction': 'band', 'angle': a, 'elbow': {'at': 8, 'angle': e}}
LIE = (270, 10, 0, True)

# ---- user: jumps from the clinch, locks the legs round the opponent's neck and arm, falls back pulling them down ----
newU = [
    {'name': 'load-lead', 'construction': 'band', 'hipX': 32, 'hipRow': 45, 'kneeX': 37, 'kneeRow': 51, 'footX': 36, 'wrapRow': 56, 'foot': 'flat'},
    {'name': 'load-rear', 'construction': 'band', 'hipX': 31, 'hipRow': 45, 'kneeX': 32, 'kneeRow': 51, 'footX': 26, 'wrapRow': 56, 'foot': 'flat'},
    {'name': 'leap-high', 'construction': 'band', 'hipX': 32, 'hipRow': 42, 'kneeX': 39, 'kneeRow': 36, 'ankle': [46, 33], 'foot': 'levelR'},
    {'name': 'leap-tuck', 'construction': 'band', 'hipX': 31, 'hipRow': 42, 'kneeX': 38, 'kneeRow': 45, 'ankle': [33, 51], 'foot': 'pointDL'},
    {'name': 'lock-over', 'construction': 'band', 'hipX': 32, 'hipRow': 42, 'kneeX': 41, 'kneeRow': 35, 'ankle': [46, 45], 'foot': 'pointDR'},
    {'name': 'lock-under', 'construction': 'band', 'hipX': 31, 'hipRow': 42, 'kneeX': 40, 'kneeRow': 44, 'ankle': [47, 39], 'foot': 'levelR'},
    {'name': 'tri-over', 'construction': 'band', 'hipX': 32, 'hipRow': 42, 'kneeX': 49, 'kneeRow': 39, 'ankle': [43, 47], 'foot': 'pointDL'},
    {'name': 'tri-under', 'construction': 'band', 'hipX': 31, 'hipRow': 42, 'kneeX': 47, 'kneeRow': 42, 'ankle': [42, 50], 'foot': 'pointDL'},
]
fu = [
    dict(src=0, bob=(1, 1, 2), lean=(1, 4), ln='stance-rear', lf='stance-lead', an=band(-82, -118), af=band(-90, -126), root=(0, 0), expr=None),
    dict(src=0, bob=(3, 3, 4), lean=(1, 5), ln='load-lead', lf='load-rear', an=band(-100, -140), af=band(-106, -146), root=(0, 0), expr=None),
    dict(src=0, bob=(0, 0, 0), lean=(0, 2), ln='leap-high', lf='leap-tuck', an=band(-110, -150), af=band(-116, -156), rot=(0, 3, -9, False), root=(2, 0), expr=None),
    dict(src=0, bob=(0, 0, 0), lean=(0, -4), ln='lock-over', lf='lock-under', an=band(-80, -120), af=band(-86, -126), rot=(0, 6, -9, False), root=(2, 0), expr=None),
    dict(src=4, ln='lock-over', lf='lock-under', an=band(-80, -130), af=band(-86, -136), rot=(270, 10, -8, False), root=(0, 0), expr=None),
    dict(src=5, lean=(0, 3), ln='tri-over', lf='tri-under', an=band(-24, -80), af=band(-20, -70), rot=LIE, root=(0, 0), expr='lookDown'),
    dict(src=6, lean=(0, 4), ln='tri-over', lf='tri-under', an=band(-20, -72), af=band(-16, -62), rot=LIE, expr='lookDown'),
    dict(src=7, lean=(0, 5), ln='tri-over', lf='tri-under', an=band(-18, -70), af=band(-14, -60), rot=LIE, expr='lookDown'),
    dict(src=8, lean=(0, 5), ln='tri-over', lf='tri-under', an=band(-18, -70), af=band(-14, -60), rot=LIE, expr='lookDown'),
    dict(src=9, lean=(0, 5), ln='tri-over', lf='tri-under', an=band(-18, -74), af=band(-14, -64), rot=LIE, expr='lookDown'),
    dict(src=10, lean=(0, 5), ln='tri-over', lf='tri-under', an=band(-18, -70), af=band(-14, -60), rot=LIE, expr='lookDown'),
    dict(src=11, lean=(0, 5), ln='tri-over', lf='tri-under', an=band(-18, -68), af=band(-14, -58), rot=LIE, expr='lookDown'),
]
pair = {'rule': 'paired clip: the user (in the clinchHold role) leaps, locks the legs in a triangle round the opponent\'s neck and arm and falls back, dragging the opponent down to the knees with the head trapped; the pair ends in Mount with the user Mounted (bottom) holding the choke as a Maintained Submission; the partner pivot sits partnerDx px ahead along the facing at the start (the clinch gap)',
        'partner': 'clinchFlyingTriangleHit', 'partnerDx': 27, 'top': 'partner', 'layering': A['pair']['layering'],
        'mountLayering': {'fromFrame': 3, 'order': ['mountTop body, clothing, hair, eyes, far arm', 'mountBottom body (the triangle legs over the trapped head), clothing, hair, eyes', 'mountTop arms', 'mountBottom arms'], 'bottomOver': True, 'note': 'for the triangle the bottom fighter is drawn over the top fighter so the locked legs cross in front of the trapped head'}}
fxU = copy.deepcopy(B['fx'])
fxU['rule'] = 'a smear trails the head as the user swings flat in the air; the landing throws a dust cloud'
fxU['frames'] = [{'frame': 4, 'smear': {'from': 10, 'to': 80, 'radii': [30, 29, 26, 25], 'tail': 'w', 'head': 'W'}},
                 {'frame': 5, 'splash': [{'pattern': 'dustBig', 'at': [10, 63]}]},
                 {'frame': 6, 'splash': [{'pattern': 'puff', 'at': [2, 62]}, {'pattern': 'puff', 'at': [40, 62]}]},
                 {'frame': 7, 'splash': [{'pattern': 'speck', 'at': [3, 60]}, {'pattern': 'speck', 'at': [46, 60]}]}]
exprU = copy.deepcopy(B['expressions'])
exprU['shapes']['lookDown'] = {'E': [[0, 0, '#000000'], [1, 0, '#000000'], [0, 1, '#000000'], [1, 1, '#000000'], [0, 2, '#ffffff'], [1, 2, '@1,2'], [0, 3, '#ffffff'], [1, 3, '#000000']]}
exprU['intent'] = 'once on the back the eyes look down the body (toward the trapped opponent): lid lowered, pupil at the bottom of the eye'
su = build(B, 'clinchFlyingTriangle', fu,
           status='E/W candidate 2026-10-15 (paired with clinchFlyingTriangleHit; ends in Mount with the user Mounted holding the choke), awaiting user approval; S/N to author',
           intent='Jiu-Jitsu Flying Triangle from the clinch (abilities sheet: standing-grapple transition into Mount, Maintained Submission after establishment): from the approved clinchHold idle the user crouches, leaps, throws one leg over the opponent\'s shoulder and the other under the arm, locks them round the neck, and falls flat on the back dragging the opponent down, then squeezes. Frames 8-11 are the triangleHold loop (choke maintained); when the submission ends the pair returns to mountBottom / mountTop.',
           newPoses=newU, pair=pair, fx=fxU, airborne=(2, 3, 4),
           clips={'rule': 'plays from clinchHold; the opponent plays clinchFlyingTriangleHit on the same frames; ends Mounted holding the choke (loops triangleHold while the Maintained Submission holds, then mountBottom)',
                  'clinchFlyingTriangle': {'frames': list(range(8)), 'fps': 12, 'next': 'triangleHold'},
                  'triangleHold': {'frames': [8, 9, 10, 11], 'fps': 6, 'loop': True, 'next': 'mountBottom'}},
           events=events_for(12, 5, 'clinchFlyingTriangle', 'Silence 2rd (STR or INT save DC13); Mount with the user Mounted; Maintained Submission', 'no displacement: both fighters keep their cells; the Mount is drawn between them'),
           bobRule='crouches to load the leap, then the jump, the turn and the lying hold are carried by bodyRotation',
           leanRule='leans in to load, back as the legs lock',
           rotRule='quarter turns only (user ruling 2026-10-15): upright through the leap (lifted by dy), frame 4 is a blur frame already turned flat on the back (270 clockwise in E: the head goes to the back side) still in the air; from frame 5 it rests on the ground as in mountBottom with the legs locked up round the trapped head',
           rmRule='per-frame step (screen px): springs forward into the opponent')
su['expressions']['shapes'] = exprU['shapes']; su['expressions']['intent'] = exprU['intent']
save(su, D + 'clinchFlyingTriangle.json')

# ---- opponent: leg locked round the neck, pulled forward and down to the knees, head trapped and choked ----
fo = [
    dict(src=0, bob=(2, 4, 2), lean=(0, 5), ln='guard-low-rear', lf='guard-low-lead', an=band(-62, -100), af=band(-58, -96), root=(0, 0)),
    dict(src=0, bob=(2, 4, 2), lean=(0, 5), ln='guard-low-rear', lf='guard-low-lead', an=band(-62, -100), af=band(-58, -96), root=(0, 0)),
    dict(src=0, bob=(2, 3, 2), lean=(0, 3), ln='guard-low-rear', lf='guard-low-lead', an=band(-120, -160), af=band(-60, -100), root=(0, 0)),
    dict(src=0, bob=(4, 7, 4), lean=(1, 8), ln='stance-lead', lf='drive-rear', an=band(-130, -170), af=band(-50, -60), root=(3, 0)),
    dict(src=5, bob=(8, 12, 8), lean=(1, 11), an=band(-120, -170), af=band(-40, -30), root=(0, 0)),
    dict(src=6, bob=(10, 17, 11), lean=(1, 11), an=band(-40, -40), af=band(-60, -90), root=(-1, 0)),
    dict(src=7, bob=(10, 19, 11), lean=(1, 12), an=band(-30, -30), af=band(-60, -90), root=(0, 0)),
    dict(src=7, bob=(11, 20, 12), lean=(1, 12), an=band(-30, -30), af=band(-60, -90), root=(0, 0)),
    dict(src=8, bob=(11, 20, 12), lean=(1, 12), an=band(-30, -30), af=band(-60, -90)),
    dict(src=9, bob=(11, 21, 12), lean=(1, 12), an=band(-34, -34), af=band(-60, -90)),
    dict(src=10, bob=(11, 20, 12), lean=(1, 12), an=band(-30, -30), af=band(-60, -90)),
    dict(src=11, bob=(11, 21, 12), lean=(1, 12), an=band(-34, -34), af=band(-60, -90)),
]
exprO = copy.deepcopy(B['expressions'])
exprO['frames'] = {'E': [None, None, 'squint', 'squint', 'pain', 'pain', 'pain', 'pain', 'pain', 'squint', 'pain', 'squint']}
exprO['intent'] = 'eyes squeeze as the legs lock, shut as the head is dragged down, strained under the choke'
pairO = copy.deepcopy(pair); pairO['partner'] = 'clinchFlyingTriangle'
so = build(A, 'clinchFlyingTriangleHit', fo,
           status='E/W candidate 2026-10-15 (paired with clinchFlyingTriangle; ends kneeling in Mount on top, head trapped in the choke), awaiting user approval; S/N to author',
           intent="The opponent's side of Flying Triangle, frame for frame with clinchFlyingTriangle: the far arm is trapped up inside the triangle as the user leaps, the locked legs drag the head forward and down, the opponent drops to the knees bent over the user, strained under the choke. Frames 8-11 are the triangleTrapped loop; when the submission ends the pair returns to mountTop.",
           pair=pairO, extra={'expressions': exprO},
           clips={'rule': 'plays on the opponent when the user plays clinchFlyingTriangle; ends Mounting with the head trapped (loops triangleTrapped while the Maintained Submission holds, then mountTop)',
                  'clinchFlyingTriangleHit': {'frames': list(range(8)), 'fps': 12, 'next': 'triangleTrapped'},
                  'triangleTrapped': {'frames': [8, 9, 10, 11], 'fps': 6, 'loop': True, 'next': 'mountTop'}},
           bobRule='dragged down by the neck to the knees, the head pulled lower than the body',
           leanRule='pitched forward by the locked legs, bent over the user under the choke',
           rmRule='per-frame step (screen px): dragged forward and down over the falling user')
save(so, D + 'clinchFlyingTriangleHit.json')
print('ok')
