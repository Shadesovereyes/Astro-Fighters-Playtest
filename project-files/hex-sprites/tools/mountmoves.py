import sys, os, copy
sys.path.insert(0, os.path.dirname(__file__))
from gen import load, build, save
D = '/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
T = load(D + 'mountTop.json'); Bt = load(D + 'mountBottom.json'); H = load(D + 'clinchSweepingShoulderHit.json')
band = lambda a, e: {'construction': 'band', 'angle': a, 'elbow': {'at': 8, 'angle': e}}
IDLE_T = (band(-15, -150), band(-40, -25))
IDLE_B = (band(-70, -150), band(-60, -140))
LAY = ['mountBottom body, clothing, hair, eyes', 'mountTop body, clothing, hair, eyes, far arm', 'mountBottom arms', 'mountTop arms']
STAT = 'E/W candidate 2026-10-15 ({}), awaiting user approval; S/N to author'
APPROVED = {'mountCrossChoke', 'mountCrossChokeHit', 'mountStrangle', 'mountStrangleHit'}
patterns = H['fx']['patterns']
patterns = dict(patterns, hitStar=['..#..', '#.#.#', '.#W#.', '#.#.#', '..#..'], strain=['#.#', '...', '#.#'])

def pair(top, bottom, rule):
    return {'rule': rule, 'partner': None, 'partnerDx': 2, 'layering': LAY, 'mountLayering': {'fromFrame': 0, 'order': LAY}, '_top': top, '_bottom': bottom}

def events(F, active, move, effect):
    e = [{'frame': i, 'type': 'startup' if i < active[0] else 'active' if i in active else 'recovery'} for i in range(F)]
    for a in active: e[a].update({'move': move, 'effect': effect})
    return {'rule': 'per-frame gameplay data per facing (provisional)', 'E': e, 'W': copy.deepcopy(e), 'tactical': {'rule': 'no displacement: the pair stays in Mount on its cells'}}

def make(state, base, frames, *, partner, status, intent, clips, ev=None, fx=None, expr=None, newPoses=(), rule='', rm='in place', order=None):
    p = {'rule': rule, 'partner': partner, 'partnerDx': 2, 'layering': order or LAY, 'mountLayering': {'fromFrame': 0, 'order': order or LAY, **({'bottomArmsOver': True} if order else {})}}
    s = build(base, state, frames, status=(STAT.replace(', awaiting user approval', '').replace('candidate', 'approved by user') if state in APPROVED else STAT).format(status), intent=intent, newPoses=newPoses, pair=p, clips=clips, events=ev,
              fx=fx, rmRule=rm)
    if expr is not None:
        s['expressions'] = copy.deepcopy(Bt['expressions']); s['expressions']['frames'] = {'E': expr}
    if fx: s['fx']['palette'] = H['fx']['palette']; s['fx']['patterns'] = patterns
    save(s, D + state + '.json')

def tf(src=0, **k): return dict(src=src, **k)

# ================= Ground and Pound (Wrestling, Mounting only) =================
gp_t = [tf(0), tf(1, bob=(9, 9, 8), lean=(0, 2), an=band(-170, -178)),
        tf(2, bob=(12, 12, 13), lean=(2, 10), an=band(-42, -42), root=(3, 0)), tf(3, bob=(12, 12, 13), lean=(2, 10), an=band(-46, -50)),
        tf(0, bob=(9, 9, 8), lean=(0, 3), an=band(-170, -178), root=(-3, 0)),
        tf(1, bob=(12, 12, 13), lean=(2, 10), an=band(-40, -40), root=(3, 0)), tf(2, bob=(12, 12, 13), lean=(2, 10), an=band(-46, -50)),
        tf(3, bob=(10, 10, 11), lean=(0, 5), an=band(-25, -140), root=(-3, 0)), tf(0), tf(1)]
gp_b = [tf(0), tf(1, an=band(-80, -165), af=band(-70, -160)),
        tf(2, lean=(0, -1), an=band(-40, -120), af=band(-50, -120)), tf(3, an=band(-50, -130), af=band(-55, -130)),
        tf(0, an=band(-80, -165), af=band(-70, -160)),
        tf(1, lean=(0, -1), an=band(-40, -120), af=band(-50, -120)), tf(2, an=band(-50, -130), af=band(-55, -130)),
        tf(3, an=band(-65, -145), af=band(-58, -138)), tf(0), tf(1)]
gp_x = [None, 'squint', 'pain', 'pain', 'squint', 'pain', 'pain', 'squint', None, None]
fx_gp = {'rule': 'a hit star and impact lines at the mounted fighter\'s face on each landed punch', 'frames': [
    {'frame': 2, 'splash': [{'pattern': 'hitStar', 'at': [6, 52]}]}, {'frame': 3, 'splash': [{'pattern': 'strain', 'at': [7, 50]}]},
    {'frame': 5, 'splash': [{'pattern': 'hitStar', 'at': [6, 52]}]}, {'frame': 6, 'splash': [{'pattern': 'strain', 'at': [7, 50]}]}]}
make('mountGroundPound', T, gp_t, partner='mountGroundPoundHit', status='Ground and Pound from Mount, paired with mountGroundPoundHit',
     intent='Wrestling Ground and Pound (abilities sheet: Mounting only; Target Stamina -12): from the mountTop idle the top fighter rises a little, raises the near fist overhead and hammers it down at the mounted fighter\'s face twice, then settles back into mountTop.',
     clips={'rule': 'plays from mountTop; the mounted fighter plays mountGroundPoundHit on the same frames; returns to mountTop', 'mountGroundPound': {'frames': list(range(10)), 'fps': 12, 'next': 'mountTop'}},
     ev=events(10, [2, 5], 'Ground and Pound', '12 Physical per hit (provisional split); Target Stamina -12'),
     rule='paired Mount move: top (E) strikes, bottom (W) takes it; layering as the Mount idles', rm='per-frame step (screen px): the top fighter rocks 3 px forward into each punch and back')
make('mountGroundPoundHit', Bt, gp_b, partner='mountGroundPound', status='mounted side of Ground and Pound, paired with mountGroundPound',
     intent="The mounted fighter's side of Ground and Pound, frame for frame: the forearm frame tightens as the fist rises, is knocked open by each punch (pain eyes, head driven into the ground, hit star), and closes again into the mountBottom idle.",
     clips={'rule': 'plays on the mounted fighter when the top plays mountGroundPound; returns to mountBottom', 'mountGroundPoundHit': {'frames': list(range(10)), 'fps': 12, 'next': 'mountBottom'}},
     fx=fx_gp, expr=gp_x, rule='paired Mount move: top (E) strikes, bottom (W) takes it')

# ================= Cross Choke (Judo, Mounting only, Maintained Submission) =================
cc_t = [tf(0), tf(1, bob=(12, 12, 13), lean=(1, 9), an=band(-40, -60), af=band(-34, -56)),
        tf(2, bob=(14, 14, 15), lean=(2, 12), an=band(-10, -50), af=band(-6, -54)),
        tf(3, bob=(15, 15, 16), lean=(2, 14), an=band(10, -42), af=band(6, -50)),
        tf(0, bob=(15, 15, 16), lean=(2, 14), an=band(11, -41), af=band(7, -49)),
        tf(1, bob=(15, 15, 16), lean=(2, 15), an=band(13, -40), af=band(9, -47)),
        tf(2, bob=(15, 15, 16), lean=(2, 14), an=band(11, -41), af=band(7, -49)),
        tf(3, bob=(15, 15, 16), lean=(2, 15), an=band(13, -40), af=band(9, -47))]
ch_b = [tf(0), tf(1, an=band(-80, -165), af=band(-75, -160)),
        tf(2, an=band(-65, -170), af=band(-60, -168)), tf(3, lean=(0, 1), an=band(-60, -172), af=band(-56, -170)),
        tf(0, an=band(-60, -172), af=band(-56, -170)), tf(1, lean=(0, 1), an=band(-62, -175), af=band(-58, -172)),
        tf(2, an=band(-60, -172), af=band(-56, -170)), tf(3, lean=(0, 1), an=band(-62, -175), af=band(-58, -172))]
ch_x = [None, 'squint', 'pain', 'pain', 'squint', 'pain', 'squint', 'pain']
fx_ch = {'rule': 'strain marks by the mounted fighter\'s face while the choke squeezes', 'frames': [
    {'frame': 3, 'splash': [{'pattern': 'strain', 'at': [7, 50]}]}, {'frame': 5, 'splash': [{'pattern': 'strain', 'at': [6, 49]}]}, {'frame': 7, 'splash': [{'pattern': 'strain', 'at': [7, 50]}]}]}
make('mountCrossChoke', T, cc_t, partner='mountCrossChokeHit', status='Cross Choke from Mount, paired with mountCrossChokeHit',
     intent='Judo Cross Choke (abilities sheet: Mounting only, Maintained Submission, top-mount choke): from the mountTop idle the top fighter sinks low, reaches both hands deep into the collar, crosses the forearms over the throat and squeezes with the elbows flared; frames 4-7 loop while the submission is maintained.',
     clips={'rule': 'plays from mountTop; the mounted fighter plays mountCrossChokeHit; loops crossChokeHold while the Maintained Submission holds, then mountTop',
            'mountCrossChoke': {'frames': [0, 1, 2, 3], 'fps': 12, 'next': 'crossChokeHold'}, 'crossChokeHold': {'frames': [4, 5, 6, 7], 'fps': 6, 'loop': True, 'next': 'mountTop'}},
     ev=events(8, [3], 'Cross Choke', 'Silence 2rd (STR or INT save DC13); no Focus 1rd; Maintained Submission'),
     rule='paired Mount move: top (E) chokes, bottom (W) is choked; the mounted fighter\'s arms are the highest layer (user 2026-10-15)', order=['mountBottom body, clothing, hair, eyes', 'mountTop body, clothing, hair, eyes, far arm', 'mountTop arms', 'mountBottom arms (highest: the hands at the neck)'])
make('mountCrossChokeHit', Bt, ch_b, partner='mountCrossChoke', status='mounted side of Cross Choke, paired with mountCrossChoke',
     intent="The mounted fighter's side of Cross Choke: the forearms come up to grab the choking wrists and strain against them; frames 4-7 loop (chokedHold) while the submission is maintained.",
     clips={'rule': 'plays on the mounted fighter when the top plays mountCrossChoke; loops crossChokedHold, then mountBottom',
            'mountCrossChokeHit': {'frames': [0, 1, 2, 3], 'fps': 12, 'next': 'crossChokedHold'}, 'crossChokedHold': {'frames': [4, 5, 6, 7], 'fps': 6, 'loop': True, 'next': 'mountBottom'}},
     fx=fx_ch, expr=ch_x, rule='paired Mount move: top (E) chokes, bottom (W) is choked; the mounted fighter\'s arms are the highest layer (user 2026-10-15)', order=['mountBottom body, clothing, hair, eyes', 'mountTop body, clothing, hair, eyes, far arm', 'mountTop arms', 'mountBottom arms (highest: the hands at the neck)'])

# ================= Strangle (Jiu-Jitsu, Mounting only, Maintained Submission) =================
st_t = [tf(0), tf(1, bob=(8, 8, 7), lean=(0, 3), an=band(-120, -140), af=band(-125, -145)),
        tf(2, bob=(11, 11, 12), lean=(1, 9), an=band(-38, -38), af=band(-42, -42)),
        tf(3, bob=(12, 12, 13), lean=(1, 11), an=band(-34, -34), af=band(-38, -38)),
        tf(0, bob=(12, 12, 13), lean=(1, 11), an=band(-34, -34), af=band(-38, -38)),
        tf(1, bob=(12, 12, 13), lean=(1, 12), an=band(-32, -32), af=band(-36, -36)),
        tf(2, bob=(12, 12, 13), lean=(1, 11), an=band(-34, -34), af=band(-38, -38)),
        tf(3, bob=(12, 12, 13), lean=(1, 12), an=band(-32, -32), af=band(-36, -36))]
sg_b = [tf(0), tf(1, an=band(-90, -150), af=band(-85, -145)),
        tf(2, lean=(0, -1), an=band(-120, -150), af=band(-115, -145)), tf(3, an=band(-125, -150), af=band(-118, -146)),
        tf(0, an=band(-125, -150), af=band(-118, -146)), tf(1, lean=(0, -1), an=band(-120, -148), af=band(-114, -144)),
        tf(2, an=band(-125, -150), af=band(-118, -146)), tf(3, lean=(0, -1), an=band(-120, -148), af=band(-114, -144))]
sg_x = [None, 'squint', 'pain', 'pain', 'pain', 'squint', 'pain', 'squint']
st_t, sg_b, sg_x = cc_t, ch_b, ch_x   # user 2026-10-15: Strangle uses the approved Cross Choke animation
make('mountStrangle', T, st_t, partner='mountStrangleHit', status='Strangle from Mount, paired with mountStrangleHit',
     intent='Jiu-Jitsu Strangle (abilities sheet: Mounting only, Maintained Submission, choke a mounted foe halting their chakra flow): the same animation as mountCrossChoke (user 2026-10-15): the top fighter sinks low, elbows bent naturally, forearms forward onto the neck; frames 4-7 loop while the submission is maintained.',
     clips={'rule': 'plays from mountTop; the mounted fighter plays mountStrangleHit; loops strangleHold while the Maintained Submission holds, then mountTop',
            'mountStrangle': {'frames': [0, 1, 2, 3], 'fps': 12, 'next': 'strangleHold'}, 'strangleHold': {'frames': [4, 5, 6, 7], 'fps': 6, 'loop': True, 'next': 'mountTop'}},
     ev=events(8, [3], 'Strangle', 'Silence 2rd (STR or INT save DC13); no Focus 1rd; Maintained Submission'),
     rule='paired Mount move: top (E) strangles, bottom (W) is strangled; the mounted fighter\'s arms are the highest layer', order=['mountBottom body, clothing, hair, eyes', 'mountTop body, clothing, hair, eyes, far arm', 'mountTop arms', 'mountBottom arms (highest: the hands at the neck)'])
make('mountStrangleHit', Bt, sg_b, partner='mountStrangle', status='mounted side of Strangle, paired with mountStrangle',
     intent="The mounted fighter's side of Strangle, the same animation as mountCrossChokeHit (user 2026-10-15): the hands come up to the neck on the highest layer; frames 4-7 loop (strangledHold) while the submission is maintained.",
     clips={'rule': 'plays on the mounted fighter when the top plays mountStrangle; loops strangledHold, then mountBottom',
            'mountStrangleHit': {'frames': [0, 1, 2, 3], 'fps': 12, 'next': 'strangledHold'}, 'strangledHold': {'frames': [4, 5, 6, 7], 'fps': 6, 'loop': True, 'next': 'mountBottom'}},
     fx=fx_ch, expr=sg_x, rule='paired Mount move: top (E) strangles, bottom (W) is strangled; the mounted fighter\'s arms are the highest layer', order=['mountBottom body, clothing, hair, eyes', 'mountTop body, clothing, hair, eyes, far arm', 'mountTop arms', 'mountBottom arms (highest: the hands at the neck)'])

# ================= Hip Escape (Judo, Mounted only; user is the bottom fighter) =================
newB = [{'name': 'bridge-near', 'construction': 'band', 'hipX': 32, 'hipRow': 42, 'kneeX': 39, 'kneeRow': 47, 'ankle': [36, 55], 'foot': 'pointDL'},
        {'name': 'bridge-far', 'construction': 'band', 'hipX': 31, 'hipRow': 42, 'kneeX': 37, 'kneeRow': 48, 'ankle': [34, 56], 'foot': 'pointDL'}]
he_b = [tf(0), tf(1, ln='bridge-near', lf='bridge-far', an=band(-20, -60), af=band(-16, -56)),
        tf(2, lean=(3, 2), ln='bridge-near', lf='bridge-far', an=band(-15, -40), af=band(-12, -36)),
        tf(3, lean=(4, 3), ln='bridge-near', lf='bridge-far', an=band(-10, -20), af=band(-8, -16), root=(-2, 0)),
        tf(0, lean=(1, 1), ln='bridge-near', lf='bridge-far', an=band(-5, -5), af=band(-4, -4), root=(-2, 0)),
        tf(1, lean=(0, 0), an=band(-6, -6), af=band(-5, -5)),
        tf(2, lean=(0, 1), an=band(-40, -110), af=band(-36, -100), root=(2, 0)),
        tf(3, an=band(-60, -140), af=band(-52, -132), root=(2, 0)), tf(0), tf(1)]
he_bx = ['squint' if i in (2, 3, 4) else None for i in range(10)]
he_t = [tf(0), tf(1), tf(2, lean=(0, 2), an=band(-60, -110), af=band(-20, -10), rot=(0, 0, -3, False)),
        tf(3, lean=(0, 0), an=band(-70, -120), af=band(-15, -5), rot=(0, -1, -4, False)),
        tf(0, lean=(0, 1), an=band(-50, -110), af=band(-20, -10), rot=(0, -1, -2, False)),
        tf(1, lean=(0, 2), an=band(-30, -130), af=band(-30, -15), rot=(0, 0, -1, False)),
        tf(2, lean=(0, 3)), tf(3), tf(0), tf(1)]
Bt2 = copy.deepcopy(Bt); Bt2['legs']['feet'] = {**H['legs']['feet'], **Bt['legs']['feet']}
make('mountHipEscape', Bt2, he_b, partner='mountHipEscapeHit', status='Hip Escape from under Mount, paired with mountHipEscapeHit',
     intent='Judo Hip Escape (abilities sheet: Mounted only; 2 slots, 20 Stamina; the Mounter loses 15 Stamina; does not end the Mount or a submission): from the mountBottom idle the mounted fighter plants the feet, frames the top fighter\'s hips with both hands, bridges the hips up and shrimps out a couple of pixels, pushing the mounter off balance, then is pulled back under into the mountBottom idle.',
     clips={'rule': 'plays from mountBottom; the top fighter plays mountHipEscapeHit on the same frames; returns to mountBottom (the Mount does not end)', 'mountHipEscape': {'frames': list(range(10)), 'fps': 12, 'next': 'mountBottom'}},
     ev=events(10, [3], 'Hip Escape', 'Target (Mounter) Stamina -15; no damage; Mount unchanged'), expr=he_bx, newPoses=newB,
     rule='paired Mount move: bottom (W) escapes, top (E) is bucked', rm='per-frame step (screen px): shrimps 4 px toward the head and is pulled back')
make('mountHipEscapeHit', T, he_t, partner='mountHipEscape', status='top side of Hip Escape, paired with mountHipEscape',
     intent="The top fighter's side of Hip Escape: lifted and rocked back by the bridge, the far hand posts on the ground for balance and the near arm comes up, then settles back down into the mountTop idle.",
     clips={'rule': 'plays on the top fighter when the mounted fighter plays mountHipEscape; returns to mountTop', 'mountHipEscapeHit': {'frames': list(range(10)), 'fps': 12, 'next': 'mountTop'}},
     rule='paired Mount move: bottom (W) escapes, top (E) is bucked')
print('ok')
