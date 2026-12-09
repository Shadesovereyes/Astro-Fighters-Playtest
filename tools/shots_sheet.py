"""Balance-sheet shots (Christopher 2026-12-08): paired clips from standing, built per row from the breakdowns in
/mnt/project-files/balance-sheet/shots-breakdowns-v1.md. Landings per the sheet (RULING 2026-12-08 19:50Z): Single Leg,
High Crotch, Low Single, Chain Shot, Tackle -> Guard with the shooter on top; Double Leg, Blast Double -> Mount.
A defended shot (target passed the DC) ends in the clinch with the shooter holding, like singleLegShotDefended.
Kani Basami (leg entanglement, no engine position yet) is not built here.

States per row R: shotR / shotRHit (success), shotRDefended / shotRDefendedHit. The shooter (E) is the pair's self, the
target (W) the partner; they start 47 px apart (SHOT_DX) and the clips' root motion closes to the landing spacing
(Guard 12, Mount 2) or the clinch (27).

usage: python3 -I tools/shots_sheet.py [row ...]      writes specs; render: bash tools/shots_pipeline.sh"""
import copy, sys, json
sys.path.insert(0, '/mnt/project-files/hex-sprites/tools')
sys.path.insert(0, '/home/claude/astro-fighters-playtest/tools')
from gen import build, save, load
from guardmoves import fr, D, withx

CAND = 'E/W candidate v1 2026-12-08 ({}), awaiting user approval; S/N to author'
band = lambda a, e: {'construction': 'band', 'angle': a, 'elbow': {'at': 8, 'angle': e}}
SA0, SB0 = load(D + 'singleLegShot.json'), load(D + 'singleLegShotHit.json')
SA, SB = withx(SA0), withx(SB0)
GT, GB = load(D + 'guardTop.json'), load(D + 'guardBottom.json')
PRONE = load(D + 'prone.json')
DA, DB = load(D + 'singleLegShotDefended.json'), load(D + 'singleLegShotDefendedHit.json')
GB_POSES = [copy.deepcopy(p) for p in GB['legs']['poses'] if p['name'] in ('cg-near', 'cg-far')]
P = lambda name, hx, hr, kx, kr, ax, ar, foot: {'name': name, 'construction': 'band', 'hipX': hx, 'hipRow': hr, 'kneeX': kx, 'kneeRow': kr, 'ankle': [ax, ar], 'foot': foot}
NEW_A = [copy.deepcopy(p) for p in SB0['legs']['poses'] if p['name'] in ('lying-near', 'lying-far')] + [
    P('kb-knee', 32, 44, 40, 40, 42, 48, 'toe30k'),         # Kani Basami take-off: near knee up in front of the stomach
    P('kb-top', 33, 42, 39, 49, 46, 55, 'toe30k'),          # flight (before the quarter turn): forward leg = top leg
    P('kb-bot', 31, 42, 24, 49, 16, 55, 'toe30k'),          # rear leg = bottom leg, behind the knees
    P('kb-top2', 33, 42, 41, 49, 49, 54, 'toe30k'),         # scissor: top leg bends, drives back
    P('kb-bot2', 31, 42, 24, 48, 27, 55, 'toe30k'),
    P('kb-bot3', 31, 42, 29, 50, 27, 56, 'toe30k'),         # landed: top leg laid along the target's legs
    P('kb-top3', 33, 42, 35, 50, 37, 56, 'toe30k'),         # bottom leg sweeps through
    P('lunge-lead', 33, 44, 41, 49, 40, 57, 'levelR'),        # Blast Double: long front stride, shin vertical under the knee
    P('lunge-rear', 31, 44, 24, 50, 15, 55, 'toe30k'),      # rear leg trailing long, heel up
    P('run-lead', 33, 42, 39, 49, 37, 57, 'levelR'),          # Tackle run: front foot reaching
    P('run-rear', 31, 42, 27, 50, 22, 56, 'toe30k'),        # Tackle run: pushing off
]
NEW_B = GB_POSES + [
    # Christopher 2026-12-08 15:15 ET: the lifted leg's ankle read backwards (toe30k under a horizontal shin). A caught leg
    # is held at the knee: thigh up on the shooter's hip, shin hanging down, foot under the ankle.
    P('reaped-near', 32, 42, 38, 47, 39, 55, 'toe30k'),
    P('caught-high', 32, 42, 40, 40, 42, 49, 'toe30k'),
    # shear rule: with one leg lifted, the support leg stands straight under the buttock (gen-plant), never angled forward
    {'name': 'sup-far', 'construction': 'band', 'hipX': 31, 'hipRow': 42, 'kneeX': 31, 'kneeRow': 50, 'footX': 32, 'wrapRow': 56, 'foot': 'flat'},
    P('ankle-caught', 32, 42, 37, 49, 39, 56, 'levelR'),     # Low Single: the near ankle pulled forward along the floor
    P('fold-near', 31, 42, 36, 51, 32, 58, 'levelR'),          # Double Leg: knees fold forward over the planted feet
    P('fold-far', 30, 42, 35, 51, 31, 58, 'levelR'),
]
FXPAL = SB['fx']['palette']; PAT = copy.deepcopy(SB['fx']['patterns'])

def A(k, **o): d = fr(SA0, k); d['root'] = tuple(SA['rootMotion']['E'][k]); d.update(o); return d
def B(k, **o): d = fr(SB0, k); d['root'] = (0, 0); d.update(o); return d
def AD(k, **o): d = fr(DA, k); d['root'] = tuple(DA['rootMotion']['E'][k]); d.update(o); return d
def BD(k, **o): d = fr(DB, k); d.update(o); d['root'] = (0, 0); return d
def F(f, **o): d = copy.deepcopy(f); d.update(o); return d

GTOP = [dict(fr(GT, k), root=(0, 0)) for k in range(3)]
GBOT = [dict(fr(GB, k), root=(0, 0)) for k in range(3)]
T_IDLE = B(0)

def guard_tail(a7=None):
    """drive through and kneel between the legs (shooter), fall onto the back and close the guard (target); 7 frames.
    Shooter root 6+5+3+1 = 15: with the Single Leg opening (20) the pair ends exactly at the guard idle spacing (partnerDx 12)."""
    ta = [a7 or A(7, root=(6, 0)), A(8, root=(5, 0)), A(9, root=(3, 0)),
          F(GTOP[0], bob=(10, 10, 11), root=(1, 0)), GTOP[0], GTOP[1], GTOP[2]]
    tb = [B(7), B(8), B(9), F(GBOT[0], an=band(-30, -110), af=band(-26, -100), expr='squint'), GBOT[0], GBOT[1], GBOT[2]]
    return ta, tb

def mount_tail(roots):
    ta = [A(k, root=(r, 0)) for k, r in zip(range(7, 15), roots + [0] * 8)]
    tb = [B(k) for k in range(7, 15)]
    return ta, tb

def defended_tail(total_so_far):
    """the shooter keeps the leg, stands with it, lets it go and takes the collar tie (singleLegShotDefended 5..9)"""
    ta = [AD(k, root=(0, 0)) for k in range(5, 10)]
    ta[0]['root'] = (20 - total_so_far, 0)
    tb = [BD(k) for k in range(5, 10)]
    return ta, tb

# ---------------- per-row openings: (shooter frames, target frames, contact index, shooter fx, onion frames) -------------
G0 = A(0)
def opening(row):
    if row == 'SingleLeg':
        a = [A(k) for k in range(7)]
        b = [B(k) for k in range(7)]
        return a, b, 4, {3: [('puff', (44, 60))]}, [2]
    if row == 'HighCrotch':   # head inside, near arm deep between the legs; stands with the leg high on the hip, then lifts
        a = [G0, A(1), A(2, lean=(1, 10)),
             A(3, bob=(10, 11, 9), lean=(1, 10), an=band(-35, 20), af=band(-50, 10)),                       # 3 contact: knee down, head inside
             A(5, an=band(-50, -10), af=band(-60, -20)),                                                     # 4 rising with the leg
             A(6, bob=(2, 3, 2), lean=(1, 5), an=band(-35, -5), af=band(-40, -10)),                         # 5 stood, leg on the hip (held)
             A(6, bob=(2, 3, 2), lean=(1, 5), an=band(-35, -5), af=band(-40, -10)),                         # 6 held
             A(6, bob=(1, 2, 1), lean=(0, 2), ln='stance-rear', lf='guard-low-lead', an=band(-55, -20), af=band(-60, -25), root=(1, 0))]  # 7 lift
        b = [T_IDLE, T_IDLE, T_IDLE, B(3), B(5, ln='caught-high'), B(6), B(5, ln='caught-high', bob=(0, 0, 0)),
             B(6, bob=(-1, -1, -1), lean=(-1, -4), expr='pain', root=(0, -3))]                                             # lifted, head going back
        return a, b, 3, {3: [('puff', (44, 60))]}, [2, 7]
    if row == 'LowSingle':    # dives under, chest near the mat, head by the knee, both hands on the ankle
        a = [G0, A(1),
             A(2, bob=(9, 10, 9), lean=(1, 8), an=band(-35, -10), af=band(-40, -15), root=(7, 0)),        # 2 dive (fast)
             A(3, bob=(12, 14, 13), lean=(1, 10), an=band(-18, 8), af=band(-22, 4), root=(5, 0)),          # 3 contact: flat, hands on the ankle
             A(3, bob=(12, 14, 13), lean=(1, 10), an=band(-18, 8), af=band(-22, 4), root=(0, 0)),          # 4 held
             A(4, bob=(10, 11, 9), lean=(1, 10), an=band(-25, 40), af=band(-30, 30), root=(3, 0)),          # 5 pulls the ankle in
             A(5, root=(3, 0)), A(6, root=(0, 0))]                                                           # 6 comes up, 7 drives
        b = [T_IDLE, T_IDLE, T_IDLE, B(3, ln='ankle-caught', an=band(-20, -150), af=band(30, -170), expr='squint'), B(3, ln='ankle-caught', an=band(-20, -150), af=band(30, -170), expr='pain'),
             B(4), B(5), B(6)]
        return a, b, 3, {2: [('puff', (40, 61))], 3: [('speck', (46, 60))]}, [2]
    if row == 'ChainShot':    # starts low (the failed first shot), short re-level, quick second shot to the leg
        a = [A(1, bob=(6, 6, 5), lean=(1, 7), an=band(-55, -35), af=band(-60, -40)),
             A(1, bob=(4, 4, 3), lean=(1, 6), root=(0, 0)),                                                  # 1 re-level
             A(3, root=(12, 0)),                                                                              # 2 second penetration (fast)
             A(4, root=(4, 0)), A(4, root=(0, 0)),                                                            # 3 contact, 4 held
             A(5, root=(2, 0)), A(6, root=(2, 0))]
        b = [T_IDLE, T_IDLE, T_IDLE, B(3), B(4), B(5), B(6)]
        return a, b, 3, {2: [('puff', (44, 60))]}, [2]
    if row == 'Tackle':       # untrained: runs in pitched forward, head up, arms wide; wraps the waist; both topple
        a = [G0,
             A(0, bob=(2, 2, 2), lean=(1, 7), ln='run-rear', lf='run-lead', an=band(-80, -10), af=band(-100, -20), root=(8, 0)),
             A(0, bob=(1, 1, 1), lean=(1, 8), ln='run-lead', lf='run-rear', an=band(-75, -15), af=band(-95, -25), root=(9, 0)),
             A(0, bob=(3, 3, 3), lean=(1, 8), ln='run-rear', lf='run-lead', an=band(-65, -95), af=band(-70, -100), root=(3, 0)),   # 3 contact: wrap the waist
             A(0, bob=(4, 4, 4), lean=(1, 9), ln='drive-rear', lf='run-lead', an=band(-65, -95), af=band(-70, -100), root=(3, 0))]  # 4 push
        b = [T_IDLE, T_IDLE, T_IDLE, B(3, lean=(-1, -2)), B(4, ln='guard-low-rear', lf='guard-low-lead', lean=(0, -5), expr='pain', bob=(1, 0, 0))]
        return a, b, 3, {1: [('speck', (30, 61))], 2: [('speck', (36, 61))]}, [1, 2]
    if row == 'DoubleLeg':    # level drop, knee between the feet, both arms behind both knees, head on the hip, drive through
        a = [G0, A(1), A(2), A(3, dust=True),
             A(4, bob=(9, 11, 9), lean=(1, 9), an=band(-15, 55), af=band(-25, 45)),                         # 4 contact: both knees wrapped
             A(5, ln='half-near', lf='drive-rear', bob=(7, 8, 7), lean=(1, 9), an=band(-15, 55), af=band(-25, 45), root=(3, 0)),   # 5 rear leg steps up (held)
             A(5, ln='half-near', lf='drive-rear', bob=(6, 7, 6), lean=(1, 10), an=band(-15, 55), af=band(-25, 45), root=(3, 0))]  # 6 drive
        b = [T_IDLE, T_IDLE, T_IDLE, T_IDLE,
             B(3, ln='fold-near', lf='fold-far', lean=(0, -1), bob=(1, 1, 1)),                               # 4 both legs trapped together
             B(3, ln='fold-near', lf='fold-far', lean=(1, -3), bob=(2, 2, 2), an=band(-20, -150), af=band(30, -170), expr='pain'),
             B(3, ln='fold-near', lf='fold-far', lean=(1, -5), bob=(3, 3, 3), an=band(-10, -160), af=band(40, -170), expr='pain')]  # 6 knees fold, falling straight back
        return a, b, 4, {3: [('puff', (44, 60))]}, [2]
    if row == 'BlastDouble':  # no knee drop: a long flat lunge through the hips at full speed; the target folds over the back
        lunge = dict(bob=(7, 8, 7), lean=(1, 10), ln='lunge-lead', lf='lunge-rear')
        a = [G0, A(1),
             A(2, **lunge, an=band(-70, -40), af=band(-75, -45), root=(14, 0)),                               # 2 lunge (fast)
             A(2, **lunge, an=band(-25, 45), af=band(-35, 35), root=(6, 0)),                                   # 3 contact: through the hips
             A(2, **lunge, an=band(-25, 45), af=band(-35, 35), root=(2, 0))]                                   # 4 held, still driving
        b = [T_IDLE, T_IDLE, T_IDLE,
             B(3, lean=(-1, 6), bob=(3, 5, 4), an=band(-10, -40), af=band(-20, -30), expr='pain'),            # 3 folded over the back
             B(4, ln='fold-near', lf='fold-far', lean=(-1, 7), bob=(5, 7, 6), an=band(-5, -30), af=band(-15, -25), expr='pain')]
        return a, b, 3, {2: [('speck', (30, 61))], 4: [('puff', (40, 61))]}, [2, 3]
    if row == 'KaniBasami':  # breakdown /mnt/project-files/balance-sheet/kani-basami-breakdown-v1.md
        # flight: a wide split stance (top leg = forward leg, bottom leg = rear leg, both hanging down) turned a quarter
        # (270: head back toward the shooter's side, feet at the target), lifted to the target's belt line
        FL = dict(ln='kb-bot', lf='kb-top', bob=(0, 0, 0), lean=(0, 0), an=band(KB['post'], 0), af=band(KB['collar'], -20), rot=(270, KB['rdx'], KB['rdy'], False), flip=True)
        a = [G0,
             A(1, bob=(2, 2, 2), lean=(1, 3), an=band(-115, -60), af=band(-20, 10), root=(KB['r1'], 0)),                 # 1 set up: collar grip, side-on
             A(1, bob=(9, 10, 9), lean=(1, 8), ln='kb-knee', lf='drop-far', an=band(-100, -50), af=band(-5, 5), root=(KB['r2'], 0)),   # 2 load: post hand down, near knee up
             F(FL, root=(KB['r3'], 0)), F(FL, root=(0, 0)),                                                               # 3 flight (contact), 4 held
             F(FL, ln='kb-bot2', lf='kb-top2', root=(KB['r5'], 0))]                                                        # 5 scissor
        b = [T_IDLE, T_IDLE, T_IDLE,
             B(3, an=band(-50, -80), af=band(-55, -85), expr='squint'), B(3, an=band(-40, -110), af=band(-30, -130), expr='pain'),
             B(3, ln='fold-near', lf='fold-far', lean=(1, -5), bob=(3, 3, 3), an=band(-10, -160), af=band(40, -170), expr='pain')]
        LY = dict(FL, rot=(270, KB['rdx'], 0, True))
        LL = dict(LY, ln='kb-bot3', lf='kb-top3')                                                                     # legs laid over the target's legs
        ta = [F(LY, root=(0, 0)), F(LL, root=(0, 0)), F(LL, root=(0, 0)),                                                # 6 fall, 7-8 landed, legs tangled
              A(9, bob=(12, 12, 12), lean=(0, 2), an=band(-40, -20), af=band(-46, -26), root=(KB['r9'], 0)),           # 9 sits up where its hips lay
              A(8, bob=(8, 8, 8), lean=(1, 7), an=band(-50, -40), af=band(-55, -45), root=(4, 0)),                      # 10 scoots up the legs
              F(GTOP[0], root=(4, 0)), GTOP[1], GTOP[2]]                                                               # 11 settles in the guard
        tb = [B(7), B(8), B(9), B(9), F(GBOT[0], an=band(-30, -110), af=band(-26, -100), expr='squint'), GBOT[0], GBOT[1], GBOT[2]]
        # defended: the target sprawls the hips back, the shooter drops short onto the mat, scrambles up and takes the clinch
        # defended (RULING Christopher 2026-12-08 16:48 ET): the target sprawls the hips back, the shooter crashes face down,
        # rolls onto its back and is LEFT on the mat (the prone pose); no get-up: standing up costs it an action slot
        PR = dict(fr(PRONE, 0), root=(0, 0))
        da = [F(LL, root=(-2, 0)), F(LL, root=(0, 0)), F(PR, root=(-3, 0)), PR, PR]
        db = [B(4, ln='guard-low-rear', lf='guard-low-lead', lean=(-1, 4), bob=(2, 3, 2), expr='squint'),
              B(4, ln='guard-low-rear', lf='guard-low-lead', lean=(-1, 4), bob=(2, 3, 2), expr='squint'), B(3, lean=(0, 2), root=(-4, 0)), B(0, root=(-3, 0)), B(0)]   # steps back out of the tangle
        KT[row] = (ta, tb, da, db); KTFX[row] = {2: [('puff', (46, 61))], 4: [('dustBig', (30, 63))]}
        return a, b, 3, {2: [('puff', (46, 61))], 6: [('dustBig', (30, 63))]}, [2, 3]
    raise KeyError(row)

KT = {}; KTFX = {}
KB = dict(post=-90, collar=15, rdx=10, rdy=0, r1=6, r2=4, r3=6, r5=0, r9=-8)
LAND = {'KaniBasami': 'Guard', 'SingleLeg': 'Guard', 'HighCrotch': 'Guard', 'LowSingle': 'Guard', 'ChainShot': 'Guard', 'Tackle': 'Guard',
        'DoubleLeg': 'Mount', 'BlastDouble': 'Mount'}
ROWNAME = {'KaniBasami': 'Kani Basami', 'SingleLeg': 'Single Leg Shot', 'HighCrotch': 'High Crotch', 'LowSingle': 'Low Single', 'ChainShot': 'Chain Shot',
           'Tackle': 'Tackle', 'DoubleLeg': 'Double Leg', 'BlastDouble': 'Blast Double'}
INTENT = {
    'KaniBasami': 'Kani Basami (scissor takedown): side-on with a collar grip, sinks onto the post hand with the near knee up, jumps horizontal with the top leg across the stomach and the bottom leg behind the knees (held), scissors so the target falls straight back, lands on the side with the legs tangled, then sits up into the guard',
    'SingleLeg': 'Single Leg: level drop, penetration step onto the near knee, both arms round one leg, lift it to the hip and stand with it, then drive through it so the target falls on the back',
    'HighCrotch': 'High Crotch: single-leg entry with the head inside and the near arm deep between the legs; stands with the leg pinned high on the hip (held), lifts so the target\'s head goes back, then drives it down',
    'LowSingle': 'Low Single: dives under the punches, chest near the mat and head by the knee, catches the ankle with both hands (held), pulls it in, comes up and drives the target over',
    'ChainShot': 'Chain Shot: starts low from the failed first shot, re-levels and shoots straight back in to the single leg (fast), wraps (held) and finishes',
    'Tackle': 'Tackle (untrained): no level change, runs in pitched forward with the head up and the arms wide, wraps the waist and pushes, and both topple in a tangle',
    'DoubleLeg': 'Double Leg: level drop, penetration step with the knee between the feet, both arms behind both knees and the head on the hip, rear leg steps up and drives through (held); the target folds at the knees and falls straight back',
    'BlastDouble': 'Blast Double: a short drop and a long flat lunge through the hips at full speed with no knee drop; the target folds over the shooter\'s back and is driven down',
}
TARGET_INTENT = 'Target side: holds its guard until contact, then {}'
TGT = {
    'KaniBasami': 'is scissored at the stomach and behind the knees, the knees buckle and it falls straight back, then closes the guard',
    'SingleLeg': 'the near leg is caught and lifted, it hops, and is driven onto the back',
    'HighCrotch': 'the near leg is pinned high on the shooter\'s hip, it hops, is lifted with the head going back, and is driven onto the back',
    'LowSingle': 'the near ankle is caught on the floor and pulled, it hops and is driven over onto the back',
    'ChainShot': 'the near leg is caught again and lifted, it hops, and is driven onto the back',
    'Tackle': 'is wrapped at the waist and pushed back, and topples onto the back',
    'DoubleLeg': 'both legs are trapped together (no hop), the knees fold and the hips go back, and it falls straight back',
    'BlastDouble': 'is folded over the shooter\'s back and driven down onto the back',
}
LAY = SA['pair']['layering']
MOUNT_ORDER = SA['pair']['mountLayering']['order']
GUARD_ORDER = GT['pair']['layering']

def fxrec(d, rule):
    return {'rule': rule, 'frames': [{'frame': k, 'splash': [{'pattern': p, 'at': list(at)} for p, at in v]} for k, v in sorted(d.items()) if v],
            'palette': FXPAL, 'patterns': PAT}

def target_fx(fall):
    return fxrec({fall + 1: [('dustBig', (18, 63)), ('lines', (24, 45))], fall + 2: [('puff', (8, 62)), ('puff', (48, 62))],
                  fall + 3: [('speck', (5, 60)), ('speck', (54, 60))]}, 'the landing throws a dust cloud with impact lines, which breaks into two puffs and specks')

def events(Fn, act, move, effect):
    e = [{'frame': i, 'type': 'startup' if i < act else 'active' if i == act else 'recovery'} for i in range(Fn)]
    e[act].update({'move': move, 'damage': 'throw' if 'takedown' in effect else 'none', 'effect': effect})
    return {'rule': 'per-frame gameplay data per facing; the active frame is the ' + ('landing' if 'takedown' in effect else 'catch'), 'E': e, 'W': copy.deepcopy(e)}

ONION = {}
def nolag(spec, frames):
    """hair falls follow the head with no lag on the first two upright frames after a rotated (lying/flying) frame: the
    earlier bob belongs to a rotated body and leaves the falls hanging detached (Christopher 2026-12-09: hair stutters)"""
    rot = [bool(f.get('rot') and f['rot'][0]) for f in frames]
    nl = [k for k in range(len(frames)) if not rot[k] and (rot[k - 1] or rot[k - 2]) and k >= 1]
    if nl: spec.setdefault('overlays', {})['noLagFrames'] = nl
def flips(spec, frames):
    """faceFlip per frame (character-posed.mjs): the Kani Basami flight turns the shooter's chest to the mat: the frame is
    mirrored (facing back) before the quarter turn, so head back toward its own side, face down, feet at the target"""
    ff = [bool(f.get('flip')) for f in frames]
    if any(ff): spec['faceFlip'] = ff
    else: spec.pop('faceFlip', None)

def emit(row):
    a, b, contact, sfx, onion = opening(row)
    for f in a: f.pop('dust', None)
    land = LAND[row]; name = 'shot' + row
    if row in KT:
        ta, tb = [copy.deepcopy(f) for f in KT[row][0]], [copy.deepcopy(f) for f in KT[row][1]]
        rest = 35 - sum(f['root'][0] for f in a + ta); ta[5]['root'] = (ta[5]['root'][0] + rest, 0)
        fall = len(a); layer_from = len(a) + 2; order = GUARD_ORDER
    elif land == 'Guard':
        ta, tb = guard_tail(); rest = 35 - sum(f['root'][0] for f in a)
        r = [round(rest * w) for w in (0.4, 0.33, 0.2)]; r.append(rest - sum(r))
        for f, x in zip(ta, r): f['root'] = (x, 0)
        fall = len(a); layer_from = len(a) + 2; order = GUARD_ORDER
    else:
        tot = sum(f['root'][0] for f in a); rest = 45 - tot; r = [round(rest * w) for w in (0.3, 0.3, 0.25)]; r.append(rest - sum(r))
        ta, tb = mount_tail(r); fall = len(a); layer_from = len(a) + 2; order = MOUNT_ORDER
    dy = sum(f['root'][1] for f in b)
    if dy: tb[0] = F(tb[0], root=(0, -dy))
    LIFTED = ('reaped-near', 'caught-high', 'ankle-caught')
    def sup(fs):
        for f in fs:
            if f.get('ln') in LIFTED and f.get('lf') in ('guard-low-lead', 'tip-far'): f['lf'] = 'sup-far'
            if f.get('ln') in LIFTED: f['lean'] = (0, f['lean'][1])
    sup(b); sup(tb)
    A_, B_ = a + ta, b + tb
    n = len(A_); assert len(B_) == n, (row, len(A_), len(B_))
    ml = {'fromFrame': layer_from, 'order': order}
    if land == 'Guard': ml['bottomOver'] = True
    nxt = ('guardTop', 'guardBottom') if land == 'Guard' else ('mountTop', 'mountBottom')
    pair = lambda other: {'rule': f'paired shot from standing; the shooter starts 47 px from the target and ends in {land} '
                          f'({nxt[0]} / {nxt[1]}, partnerDx {12 if land == "Guard" else 2})', 'partner': other, 'partnerDx': 47,
                          'layering': LAY, 'layeringRule': f'the shooter takes the holder layers until the {land} layering starts',
                          'mountLayering': ml, 'landing': land}
    evs = events(n, fall + 1, name, f'takedown to {land} (user {"Guard top" if land == "Guard" else "Mounting"}, target {"Guard bottom" if land == "Guard" else "Mounted"})')
    s = build(SA, name, A_, newPoses=NEW_A, status=CAND.format(ROWNAME[row] + ' success, shooter'), intent=INTENT[row] + f'; lands in {land} on top.',
              pair=pair(name + 'Hit'), clips={'rule': f'plays from guard; the partner plays {name}Hit; ends in {land} (next: {nxt[0]})', name: {'frames': list(range(n)), 'fps': 12, 'next': nxt[0]}},
              events=evs, fx=fxrec(sfx, 'dust where the knee or feet hit the mat') if sfx else None, rmRule='per-frame step (screen px)', bobRule='per frame (see intent)')
    s.pop('approved', None); s['sheetRow'] = ROWNAME[row]; flips(s, A_)
    if row in KT: nolag(s, A_)
    save(s, D + name + '.json')
    t = build(SB, name + 'Hit', B_, newPoses=NEW_B, status=CAND.format(ROWNAME[row] + ' success, target'), intent=TARGET_INTENT.format(TGT[row]) + f'; ends {nxt[1]}.',
              pair=pair(name), clips={'rule': f'plays from guard; the partner plays {name}; ends in {land} (next: {nxt[1]})', name + 'Hit': {'frames': list(range(n)), 'fps': 12, 'next': nxt[1]}},
              fx=target_fx(fall), rmRule='per-frame step (screen px)', bobRule='per frame (see intent)')
    t.pop('approved', None); save(t, D + name + 'Hit.json')
    ONION[name] = onion
    # defended: the row's opening to the catch, then the Single Leg's defended stand-up into the collar tie
    a2, b2 = [copy.deepcopy(f) for f in a[:contact + 2]], [copy.deepcopy(f) for f in b[:contact + 2]]
    if row in KT:   # its own drop and scramble, then the stand-up into the collar tie
        a2, b2 = a[:contact + 1] + KT[row][2], b[:contact + 1] + KT[row][3]
        a2, b2 = [copy.deepcopy(f) for f in a2], [copy.deepcopy(f) for f in b2]
        da, db = [], []
    else: da, db = defended_tail(sum(f['root'][0] for f in a2))
    dy = sum(f['root'][1] for f in b2)
    if dy: db[0] = F(db[0], root=(0, -dy))
    sup(b2); sup(db)
    A2, B2 = a2 + da, b2 + db; n2 = len(A2)
    dname = name + 'Defended'
    dpair = lambda other: {'rule': 'paired shot from standing, defended (target passed the DC): ends in the clinch with the shooter holding (clinchHold / clinchHeld, partnerDx 27)',
                           'partner': other, 'partnerDx': 47, 'layering': LAY, 'layeringRule': 'the shooter takes the holder layers throughout'}
    s = build(SA, dname, A2, newPoses=NEW_A, status=CAND.format(ROWNAME[row] + ' defended, shooter'), intent=INTENT[row].split(':')[0] + ' defended: the same entry; the target keeps its balance, the shooter stands with the leg and takes the collar tie; ends Grappling (clinchHold).' if row not in KT else 'Kani Basami defended: the target steps out of the scissor and stays standing; the shooter crashes face down, rolls to the back and stays prone (mat-down: next action morphs to Stand Up / Up Kick / Heel Hook).',
              pair=dpair(dname + 'Hit'), clips={'rule': 'plays from guard; ends in the clinch' if row not in KT else 'plays from guard; the shooter ends down on the mat (prone), the pair apart', dname: {'frames': list(range(n2)), 'fps': 12, 'next': 'clinchHold' if row not in KT else 'prone'}},
              events=events(n2, contact, dname, 'grapple entry (Grappling / Grappled)'), fx=fxrec(KTFX.get(row) or {k: v for k, v in sfx.items() if k < len(a2)}, 'dust where the knee or feet hit the mat') if sfx else None,
              rmRule='per-frame step (screen px)', bobRule='per frame (see intent)')
    s.pop('approved', None); s['sheetRow'] = ROWNAME[row]; flips(s, A2); save(s, D + dname + '.json')
    t = build(SB, dname + 'Hit', B2, newPoses=NEW_B, status=CAND.format(ROWNAME[row] + ' defended, target'), intent=TARGET_INTENT.format('is caught but keeps its balance and is bent into the collar tie') + '; ends clinchHeld.',
              pair=dpair(dname), clips={'rule': 'plays from guard; ends in the clinch' if row not in KT else 'plays from guard; ends standing apart', dname + 'Hit': {'frames': list(range(n2)), 'fps': 12, 'next': 'clinchHeld' if row not in KT else 'guard'}},
              fx=None, rmRule='per-frame step (screen px)', bobRule='per frame (see intent)')
    t.pop('approved', None); save(t, D + dname + 'Hit.json')
    ONION[dname] = [k for k in onion if k < len(a2)]
    return name, n, n2

if __name__ == '__main__':
    rows = sys.argv[1:] or list(LAND)
    for r in rows: print(*emit(r), 'onion', ONION['shot' + r])
