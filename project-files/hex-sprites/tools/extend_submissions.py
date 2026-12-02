"""Extend the Mount / clinch submission pairs to the 16-frame sheet cap (Christopher 2026-10-19: "extend the amount of
frames for all submission animations"). CANDIDATES only; Christopher approves each animation himself.

Deterministic: every spec is rebuilt from the approved version in git (BASE below), never from the working copy, so
re-running gives the same output. Each new frame is one of
  ('k', i)            the approved frame i, unchanged (key poses stay intact)
  ('m', a, b, t)      an in-between of approved frames a and b at t (0..1): bob, lean, arm band angles, bodyRotation
                      dx/dy are interpolated and rounded to whole pixels/degrees; leg poses are interpolated only when
                      both are the same kind of band leg (ankle-point or footX legs), the foot is the nearer key's;
                      otherwise the nearer key's pose is used; quarter-turn angles, expressions, sash sway and
                      groundSnap come from the nearer key (groundSnap only when both keys are snapped);
                      a root-motion step of b is split between the in-between and b, so the total travel is unchanged
  ('k', i, {over})    approved frame i with hold-loop overrides (squeeze / struggle / tap poses): bob=(dy,head,arms),
                      lean=(pelvis,head), an/af=(angle, elbow angle), expr=name|None, fx=[splash...]|None
Paired clips use one frame plan per pair, so user and partner stay frame-aligned (same counts, same timing).
usage: python3 -I extend_submissions.py [BASE_SHA]   (writes the specs into the playtest repo)"""
import json, copy, subprocess, sys

REPO = '/home/claude/astro-fighters-playtest'
REL = 'production/source/characters/anim/male/'
BASE = sys.argv[1] if len(sys.argv) > 1 else '652b7e8ffd0f6f61a981e96722166aaf61f95e1e'
SHORT = BASE[:7]
DATE = '2026-10-19'


def git_spec(state):
    return json.loads(subprocess.check_output(['git', '-C', REPO, 'show', f'{BASE}:{REL}{state}.json']))


def lerp(a, b, t): return a + (b - a) * t
def rnd(v): return int(round(v))   # Python rounds half to even, which keeps the in-betweens deterministic


def band(a, e): return {'construction': 'band', 'angle': a, 'elbow': {'at': 8, 'angle': e}}


def arm_mid(A, B, t):
    if A == B: return copy.deepcopy(A)
    assert A['construction'] == B['construction'] == 'band' and A['elbow']['at'] == B['elbow']['at'], (A, B)
    return band(rnd(lerp(A['angle'], B['angle'], t)), rnd(lerp(A['elbow']['angle'], B['elbow']['angle'], t)))


LEG_NUM = ('hipX', 'hipRow', 'kneeX', 'kneeRow', 'footX', 'wrapRow')


def leg_mid(poses, ia, ib, t):
    """returns a pose index; may append an interpolated pose"""
    if ia == ib: return ia
    A, B = poses[ia], poses[ib]
    same = A['construction'] == B['construction'] == 'band' and ('ankle' in A) == ('ankle' in B) and \
        all((k in A) == (k in B) for k in LEG_NUM)
    if not same: return ia if t < 0.5 else ib
    p = {'name': f"{A['name']}~{B['name']}@{rnd(t * 100)}", 'construction': 'band', 'inBetween': f"interpolated from {A['name']} and {B['name']} at {t:.2f} ({DATE})"}
    for k in LEG_NUM:
        if k in A: p[k] = rnd(lerp(A[k], B[k], t))
    if 'ankle' in A: p['ankle'] = [rnd(lerp(A['ankle'][0], B['ankle'][0], t)), rnd(lerp(A['ankle'][1], B['ankle'][1], t))]
    p['foot'] = (A if t < 0.5 else B)['foot']
    names = [q['name'] for q in poses]
    if p['name'] in names: return names.index(p['name'])
    poses.append(p); return len(poses) - 1


def extend(src, state, plan, nE, nH, clipNames, *, note, intentAdd):
    """src: approved spec; plan: list of frame entries (see module doc); returns the new spec"""
    s = copy.deepcopy(src)
    F = len(plan); assert F == nE + nH <= 16
    oldF = src['frames']
    poses = s['legs']['poses']
    br = src.get('bodyRotation'); ex = (src.get('expressions') or {}).get('frames', {}).get('E')
    fxk = {e['frame']: e for e in (src.get('fx') or {}).get('frames', [])}
    ev = src.get('events')
    out = {k: [] for k in ('dy', 'head', 'arms', 'pel', 'lh', 'root', 'ln', 'lf', 'an', 'af', 'sway', 'ex', 'ang', 'rdx', 'rdy', 'snap', 'fx', 'ev', 'air')}
    rootE = src['rootMotion']['E']
    # root steps: an in-between (a, b) takes part of b's step; b keeps the rest
    taken = {}
    for i, f in enumerate(plan):
        if f[0] == 'm': taken[f[2]] = taken.get(f[2], [0, 0])
    for i, f in enumerate(plan):
        kind = f[0]
        if kind == 'm':
            a, b, t = f[1:4]; mo = f[4] if len(f) > 4 else {}   # optional lean/arm override on an in-between (QC fix)
            nb = lambda k: b if t >= 0.5 else a
            for key, arr in (('dy', src['bob']['dy']), ('head', src['bob']['head']), ('arms', src['bob']['arms']),
                             ('pel', src['lean']['dx']['pelvis']), ('lh', src['lean']['dx']['head'])):
                out[key].append(rnd(lerp(arr[a], arr[b], t)))
            if 'lean' in mo: out['pel'][-1], out['lh'][-1] = mo['lean']
            step = [rnd(rootE[b][0] * t), rnd(rootE[b][1] * t)]
            tk = taken[b]; step = [step[0] - tk[0], step[1] - tk[1]]; taken[b] = [tk[0] + step[0], tk[1] + step[1]]
            out['root'].append(step)
            out['ln'].append(leg_mid(poses, src['legs']['near'][a], src['legs']['near'][b], t))
            out['lf'].append(leg_mid(poses, src['legs']['far'][a], src['legs']['far'][b], t))
            out['an'].append(band(*mo['an']) if 'an' in mo else arm_mid(src['arms']['near'][a], src['arms']['near'][b], t))
            out['af'].append(band(*mo['af']) if 'af' in mo else arm_mid(src['arms']['far'][a], src['arms']['far'][b], t))
            out['sway'].append(src['clothing']['sash']['sway']['E'][nb(0)])
            out['ex'].append(ex[nb(0)] if ex else None)
            if br:
                assert br['angle'][a] == br['angle'][b], f'{state}: no in-between across a quarter turn ({a}->{b})'
                out['ang'].append(br['angle'][a]); out['rdx'].append(rnd(lerp(br['dx'][a], br['dx'][b], t)))
                out['rdy'].append(rnd(lerp(br['dy'][a], br['dy'][b], t))); out['snap'].append(br['groundSnap'][a] and br['groundSnap'][b])
            out['fx'].append(None)
            out['ev'].append(('mid', a, b))
            out['air'].append(a in src.get('airborneFrames', []) or (b in src.get('airborneFrames', []) and br and out['rdy'][-1] < 0))
        else:
            k = f[1]; o = f[2] if len(f) > 2 else {}
            bob = o.get('bob', (src['bob']['dy'][k], src['bob']['head'][k], src['bob']['arms'][k]))
            out['dy'].append(bob[0]); out['head'].append(bob[1]); out['arms'].append(bob[2])
            ln = o.get('lean', (src['lean']['dx']['pelvis'][k], src['lean']['dx']['head'][k]))
            out['pel'].append(ln[0]); out['lh'].append(ln[1])
            tk = taken.get(k, [0, 0])
            out['root'].append([0, 0] if o else [rootE[k][0] - tk[0], rootE[k][1] - tk[1]])   # hold variants add no travel
            out['ln'].append(src['legs']['near'][k]); out['lf'].append(src['legs']['far'][k])
            out['an'].append(band(*o['an']) if 'an' in o else copy.deepcopy(src['arms']['near'][k]))
            out['af'].append(band(*o['af']) if 'af' in o else copy.deepcopy(src['arms']['far'][k]))
            out['sway'].append(src['clothing']['sash']['sway']['E'][k])
            out['ex'].append(o['expr'] if 'expr' in o else (ex[k] if ex else None))
            if br:
                out['ang'].append(br['angle'][k]); out['rdx'].append(br['dx'][k]); out['rdy'].append(br['dy'][k]); out['snap'].append(br['groundSnap'][k])
            if 'fx' in o: out['fx'].append(o['fx'])
            else: out['fx'].append(copy.deepcopy(fxk[k]) if k in fxk else None)
            out['ev'].append(('new' if o else 'key', k))
            out['air'].append(k in src.get('airborneFrames', []))
    s['frames'] = F
    s['bob'].update(dy=out['dy'], head=out['head'], arms=out['arms'])
    s['lean']['dx'] = {'pelvis': out['pel'], 'head': out['lh']}
    assert [sum(c) for c in zip(*out['root'])] == [sum(c) for c in zip(*rootE)], f'{state}: root travel changed'
    s['rootMotion']['E'] = out['root']; s['rootMotion']['W'] = [[-x, y] for x, y in out['root']]
    s['airborneFrames'] = [i for i, a in enumerate(out['air']) if a]
    s['legs']['near'] = out['ln']; s['legs']['far'] = out['lf']
    s['arms']['near'] = out['an']; s['arms']['far'] = out['af']
    s['clothing']['sash']['sway']['E'] = out['sway']
    if ex is not None: s['expressions']['frames'] = {'E': out['ex']}
    elif any(out['ex']): raise SystemExit(f'{state}: expressions without a base table')
    if br: s['bodyRotation'].update(angle=out['ang'], dx=out['rdx'], dy=out['rdy'], groundSnap=out['snap'])
    if src.get('fx') is not None:
        fr = []
        for i, e in enumerate(out['fx']):
            if e is None: continue
            if isinstance(e, list): fr.append({'frame': i, 'splash': e})
            else: e = copy.deepcopy(e); e['frame'] = i; fr.append(e)
        s['fx']['frames'] = fr
    if ev:
        for d in ('E', 'W'):
            old = ev[d]; new = []
            for i, tag in enumerate(out['ev']):
                if tag[0] == 'mid':
                    base = old[tag[1]]; e = {'frame': i, 'type': 'startup' if base['type'] == 'startup' else 'recovery'}
                elif tag[0] == 'key' and not any(x[0] == 'key' and x[1] == tag[1] for x in out['ev'][:i]):
                    e = copy.deepcopy(old[tag[1]]); e['frame'] = i
                else:
                    e = {'frame': i, 'type': 'recovery' if i >= nE else 'startup'}
                new.append(e)
            s['events'][d] = new
    entry, hold = clipNames
    s['clips'][entry]['frames'] = list(range(nE)); s['clips'][hold]['frames'] = list(range(nE, F))
    old_detail = src['status']
    s['status'] = f'E/W CANDIDATE: extended {DATE}, previous approved version in git {SHORT} ({oldF} frames: {old_detail}); {note}; awaiting user approval; S/N to author'
    s['intent'] = src['intent'] + ' ' + intentAdd
    s['extension'] = {'date': DATE, 'previousApproved': {'git': BASE, 'frames': oldF,
                      'clips': {c: src['clips'][c]['frames'] for c in clipNames}},
                      'rule': 'longer candidate (Christopher 2026-10-19): in-between frames smooth the approved entry keys (no new choreography); the hold loop keeps every approved hold frame and adds squeeze / struggle frames; the partner clip uses the same frame plan',
                      'plan': [list(f[:2]) if f[0] == 'k' and len(f) == 2 else (['k', f[1], 'hold variant'] if f[0] == 'k' else list(f[:4])) for f in plan]}
    return s


def save(spec, state):
    open(f'{REPO}/{REL}{state}.json', 'w').write(json.dumps(spec, indent=2) + '\n')


K = lambda i, **o: ('k', i, o) if o else ('k', i)
M = lambda a, b, t, **o: ('m', a, b, t, o) if o else ('m', a, b, t)
T3 = 1 / 3

# ===================== Cross Choke (and Strangle, its approved copy): entry 4 -> 8, hold 4 -> 8 =====================
# entry: the reach (0->1) is the largest arm swing, so it gets two in-betweens; 1->2 and 2->3 get one each.
# hold: settle 4, build, squeeze 5, PEAK (top sinks 1 px, elbows flare, receiver strains hardest), settle 6,
#       receiver's far hand lets go and taps (lift, slap back), squeeze 7.
CC_ENTRY_T = [K(0), M(0, 1, T3), M(0, 1, 2 * T3), K(1), M(1, 2, .5), K(2), M(2, 3, .5), K(3)]
CC_HOLD_T = [K(4), K(4, an=(12, -40), af=(8, -48), lean=(2, 15)), K(5),
             K(5, bob=(16, 16, 17), lean=(2, 16), an=(16, -37), af=(12, -44)), K(6),
             K(6, lean=(2, 14)), K(6, lean=(2, 15), an=(12, -40), af=(8, -48)), K(7)]
CC_HOLD_B = [K(4), K(4, an=(-61, -173), af=(-57, -171), expr='pain'), K(5),
             K(5, lean=(0, 2), an=(-64, -178), af=(-60, -176), expr='pain', fx=[{'pattern': 'strain', 'at': [6, 49]}, {'pattern': 'strain', 'at': [10, 47]}]),
             K(6), K(6, af=(-80, -150), expr='squint'), K(6, af=(-62, -168), expr='pain', fx=[{'pattern': 'strain', 'at': [7, 50]}]), K(7)]
cc_note = 'Cross Choke from Mount, entry 4->8 frames (in-betweens), hold loop 4->8 frames (squeeze peak, receiver tap)'
CC_INT = 'Extended candidate (2026-10-19): entry frames 0-7 (12 fps) smooth the approved keys at 0, 3, 5, 7; hold frames 8-15 (6 fps) loop settle, build, squeeze, a harder squeeze peak, settle, and the choked fighter letting go with the far hand to tap.'
for st, nt, clips, partner in (('mountCrossChoke', cc_note, ('mountCrossChoke', 'crossChokeHold'), False),
                               ('mountCrossChokeHit', 'mounted side of Cross Choke, extended with mountCrossChoke', ('mountCrossChokeHit', 'crossChokedHold'), True),
                               ('mountStrangle', 'Strangle from Mount (the extended Cross Choke art, copied as approved)', ('mountStrangle', 'strangleHold'), False),
                               ('mountStrangleHit', 'mounted side of Strangle (the extended Cross Choke art)', ('mountStrangleHit', 'strangledHold'), True)):
    s = extend(git_spec(st), st, CC_ENTRY_T + (CC_HOLD_B if partner else CC_HOLD_T), 8, 8, clips, note=nt, intentAdd=CC_INT)
    save(s, st)

# ===================== Arm bar from the top (pull-back, approved 2026-10-16): entry 6 -> 10, hold 4 -> 6 =====================
# entry: 0->1 (idle to reach) gets two in-betweens, 1->2 and 2->3 one each; 3, 4 (the approved hold on the sit-back) and 5 kept.
# hold: settle 6, crank 7, PEAK crank (sits back further, wrist pulled into the chest), settle 8, receiver taps the rider's hip, crank 9.
AB_ENTRY = [K(0), M(0, 1, T3), M(0, 1, 2 * T3), K(1), M(1, 2, .5), K(2), M(2, 3, .5), K(3), K(4), K(5)]
AB_HOLD_T = [K(6), K(7), K(7, lean=(-1, -8), an=(-54, -54), af=(-50, -50)), K(8), K(8, lean=(-1, -5)), K(9)]   # peak pelvis stays -1: -2 left one unoutlined edge
AB_HOLD_B = [K(6), K(7), K(7, an=(-71, -71), af=(-46, -66), expr='pain', fx=[{'pattern': 'strain', 'at': [23, 45]}, {'pattern': 'strain', 'at': [26, 42]}]),
             K(8), K(8, af=(-55, -95), expr='squint'), K(9)]
AB_INT = 'Extended candidate (2026-10-19): entry frames 0-9 (12 fps) smooth the approved keys at 0, 3, 5, 7, 8, 9; hold frames 10-15 (6 fps) loop settle, crank, a harder crank peak, settle, and the trapped fighter tapping the rider with the free hand.'
save(extend(git_spec('mountArmbar'), 'mountArmbar', AB_ENTRY + AB_HOLD_T, 10, 6, ('mountArmbar', 'armbarHold'),
            note='Arm bar from the top of Mount (pull-back), entry 6->10 frames, hold loop 4->6 frames (crank peak, receiver tap)', intentAdd=AB_INT), 'mountArmbar')
save(extend(git_spec('mountArmbarHit'), 'mountArmbarHit', AB_ENTRY + AB_HOLD_B, 10, 6, ('mountArmbarHit', 'armbarTrapped'),
            note='mounted side of the top Arm bar, extended with mountArmbar', intentAdd=AB_INT), 'mountArmbarHit')

# ===================== Arm bar from the bottom: entry 6 -> 10, hold 4 -> 6 =====================
# entry: 0->1 (reach) and 1->2 (bridge) get one in-between each; 2->3 (the legs swing up over the arm, the biggest change)
# gets two, through interpolated bridge->armbar leg poses; 3, 4, 5 kept.
# hold: settle 6, extend 7, PEAK (hips driven up 1 px more, wrist pulled further), settle 8, the top fighter taps the ground with the posted hand, extend 9.
BA_ENTRY = [K(0), M(0, 1, .5), K(1), M(1, 2, .5), K(2), M(2, 3, T3), M(2, 3, 2 * T3), K(3), K(4), K(5)]
BA_HOLD_B = [K(6), K(7), K(7, lean=(5, 1), an=(-75, -92), af=(-71, -88)), K(8), K(8, lean=(3, 1)), K(9)]
BA_HOLD_T = [K(6), K(7), K(7, bob=(13, 14, 14), an=(-26, -26), af=(-64, -24), expr='pain'), K(8), K(8, af=(-45, -60), expr='squint'), K(9)]
BA_INT = 'Extended candidate (2026-10-19): entry frames 0-9 (12 fps) smooth the approved keys at 0, 2, 4, 7, 8, 9 (the legs swing up through two in-between leg poses); hold frames 10-15 (6 fps) loop settle, extend, a harder extension peak, settle, and the trapped top fighter tapping with the posted hand.'
save(extend(git_spec('mountBottomArmbar'), 'mountBottomArmbar', BA_ENTRY + BA_HOLD_B, 10, 6, ('mountBottomArmbar', 'bottomArmbarHold'),
            note='Arm bar from the bottom of Mount, entry 6->10 frames, hold loop 4->6 frames (extension peak, receiver tap)', intentAdd=BA_INT), 'mountBottomArmbar')
save(extend(git_spec('mountBottomArmbarHit'), 'mountBottomArmbarHit', BA_ENTRY + BA_HOLD_T, 10, 6, ('mountBottomArmbarHit', 'bottomArmbarTrapped'),
            note='top side of the bottom Arm bar, extended with mountBottomArmbar', intentAdd=BA_INT), 'mountBottomArmbarHit')

# ===================== Flying Triangle: entry 8 -> 10, hold 4 -> 6 =====================
# entry: in-betweens in the air between the leap and the leg lock (2->3) and in the fall to the ground (4->5, after the
# quarter turn; the smear stays on the blur frame 4, the dust on the landing); no in-between across the quarter turn.
# hold: rest 8, squeeze 9, PEAK (legs squeeze, arms pull the head down harder, receiver's head driven 1 px lower), rest 10,
#       receiver taps the user's leg with the free far hand, squeeze 11.
TR_ENTRY = [K(0), K(1), K(2), M(2, 3, .5), K(3), K(4), M(4, 5, .5), K(5), K(6), K(7)]
# the opponent's in-between before the lock leans (1, 7): the rounded (0, 6) left one unoutlined edge
TR_ENTRY_O = [K(0), K(1), K(2), M(2, 3, .5, lean=(1, 7)), K(3), K(4), M(4, 5, .5), K(5), K(6), K(7)]
TR_HOLD_U = [K(8), K(9), K(9, lean=(0, 6), an=(-18, -78), af=(-14, -68)), K(10), K(10, an=(-18, -72), af=(-14, -62)), K(11)]
TR_HOLD_O = [K(8), K(9), K(9, bob=(11, 22, 12), an=(-36, -36), expr='pain'), K(10), K(10, af=(-80, -120), expr='squint'), K(11)]
TR_INT = 'Extended candidate (2026-10-19): entry frames 0-9 (12 fps) smooth the approved keys at 0-2, 4, 5, 7-9 with an in-between in the air before the lock and one in the fall; hold frames 10-15 (6 fps) loop rest, squeeze, a harder squeeze peak, rest, and the trapped fighter tapping with the free hand.'
save(extend(git_spec('clinchFlyingTriangle'), 'clinchFlyingTriangle', TR_ENTRY + TR_HOLD_U, 10, 6, ('clinchFlyingTriangle', 'triangleHold'),
            note='Flying Triangle from the clinch, entry 8->10 frames, hold loop 4->6 frames (squeeze peak, receiver tap)', intentAdd=TR_INT), 'clinchFlyingTriangle')
save(extend(git_spec('clinchFlyingTriangleHit'), 'clinchFlyingTriangleHit', TR_ENTRY_O + TR_HOLD_O, 10, 6, ('clinchFlyingTriangleHit', 'triangleTrapped'),
            note='opponent side of Flying Triangle, extended with clinchFlyingTriangle', intentAdd=TR_INT), 'clinchFlyingTriangleHit')
print('ok')
