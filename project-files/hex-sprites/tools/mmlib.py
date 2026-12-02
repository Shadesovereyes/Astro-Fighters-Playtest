import sys, os, copy
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0,'/mnt/project-files/hex-sprites/tools'); from gen import load, build, save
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
