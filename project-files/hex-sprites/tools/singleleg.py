"""Single Leg Shot (Wrestling): from standing, from the holder and from the held fighter (Christopher 2026-10-16).
Engine: a grapple entry (reach 2), so every version ends in the clinch with the shooter holding."""
import json, copy, sys
sys.path.insert(0, '/mnt/project-files/hex-sprites/tools')
from gen import build, save, load
D = '/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
CAND = 'E/W candidate 2026-10-16 ({}), awaiting user approval; S/N to author'
SH, VI = load(D + 'clinchSweepingShoulder.json'), load(D + 'clinchSweepingShoulderHit.json')
VI['legs']['poses'].append({'name': 'caught-high', 'construction': 'band', 'hipX': 32, 'hipRow': 42, 'kneeX': 39, 'kneeRow': 40, 'ankle': [46, 39], 'foot': 'toe30k'})
band = lambda a, e: {'construction': 'band', 'angle': a, 'elbow': {'at': 8, 'angle': e}}
G_N, G_F = band(-20, 212), band(-45, 222)          # guard
H_N, H_F = band(-82, -118), band(-90, -126)        # clinchHold (neck, collar tie)
HD_N, HD_F = band(-62, -100), band(-58, -96)       # clinchHeld (hands on chest)
LAY = SH['pair']['layering']

# shooter body frames after the opening: level change, penetration step, knee down, wrap, lift, stand with the leg, take the neck
SHOT = [
    dict(bob=(4, 4, 3), lean=(1, 5), ln='guard-low-rear', lf='guard-low-lead', an=band(-55, -70), af=band(-60, -75)),
    dict(bob=(7, 7, 6), lean=(1, 8), ln='drop-near', lf='drive-rear', an=band(-55, -35), af=band(-60, -40)),
    dict(bob=(9, 10, 8), lean=(1, 10), ln='kneel-near', lf='drive-rear', an=band(-50, -10), af=band(-55, -20)),
    dict(bob=(9, 10, 8), lean=(1, 10), ln='kneel-near', lf='drive-rear', an=band(-30, 40), af=band(-40, 30), expr=None),
    dict(bob=(6, 7, 5), lean=(1, 8), ln='half-near', lf='drive-rear', an=band(-20, 10), af=band(-30, 0)),
    dict(bob=(3, 4, 3), lean=(1, 6), ln='guard-low-rear', lf='guard-low-lead', an=band(-30, -10), af=band(-35, -15)),
    dict(bob=(2, 3, 2), lean=(1, 6), ln='guard-low-rear', lf='guard-low-lead', an=band(-30, -10), af=band(-35, -15)),
    dict(bob=(2, 2, 2), lean=(1, 5), ln='stance-rear', lf='stance-lead', an=band(-60, -90), af=band(-70, -100)),
    dict(bob=(1, 1, 2), lean=(1, 4), ln='stance-rear', lf='stance-lead', an=H_N, af=H_F),
]
# victim: braced, the near leg is caught and lifted, hops on the far leg, then is bent into the collar tie
CAUGHT = [
    dict(bob=(1, 1, 2), lean=(0, 2), ln='guard-low-rear', lf='guard-low-lead', an=band(-30, 200), af=band(-50, 215)),
    dict(bob=(1, 1, 2), lean=(0, 3), ln='guard-low-rear', lf='guard-low-lead', an=band(-50, -80), af=band(-55, -85), expr='squint'),
    dict(bob=(0, 0, 1), lean=(0, 3), ln='reaped-near', lf='guard-low-lead', an=band(-50, -90), af=band(-55, -95), expr='squint'),
    dict(bob=(0, 0, 0), lean=(0, 2), ln='reaped-near', lf='tip-far', an=band(-20, -150), af=band(30, -170), expr='pain'),
    dict(bob=(-1, -1, -1), lean=(0, 1), ln='caught-high', lf='tip-far', an=band(-20, -150), af=band(30, -170), expr='pain'),
    dict(bob=(0, 0, 0), lean=(0, 2), ln='caught-high', lf='guard-low-lead', an=band(-40, -120), af=band(10, -160), expr='squint'),
    dict(bob=(-1, -1, -1), lean=(0, 2), ln='caught-high', lf='tip-far', an=band(-40, -120), af=band(10, -160), expr='squint'),
    dict(bob=(1, 2, 1), lean=(0, 4), ln='guard-low-rear', lf='guard-low-lead', an=band(-55, -95), af=band(-55, -95), expr='squint'),
    dict(bob=(2, 4, 2), lean=(0, 5), ln='guard-low-rear', lf='guard-low-lead', an=HD_N, af=HD_F),
]

def ev(F, active, move):
    e = [{'frame': i, 'type': 'startup' if i < active else 'active' if i == active else 'recovery'} for i in range(F)]
    e[active].update({'move': move, 'damage': 'none', 'effect': 'grapple entry (Grappling / Grappled)'})
    return {'rule': 'per-frame gameplay data per facing; the active frame is the leg catch (provisional)', 'E': e, 'W': copy.deepcopy(e)}

def pair(partner, dx, extra=None):
    p = {'rule': 'paired clinch entry; the shooter ends holding (clinchHold) and the opponent held (clinchHeld) at partnerDx 27',
         'partner': partner, 'partnerDx': dx, 'layering': LAY,
         'layeringRule': 'the shooter takes the holder layers throughout: its arms wrap the caught leg in front'}
    p.update(extra or {}); return p

def clips(state, start, nxt, partner):
    return {'rule': f'plays from {start}; the opponent plays {partner} on the same frames; the clip ends in the clinch (next: {nxt})',
            state: {'frames': list(range(len_[state])), 'fps': 12, 'next': nxt}}

len_ = {}
def emit(base, state, frames, *, partner, start, nxt, status, intent, dx=27, pextra=None, events=None, rm='per-frame step (screen px)'):
    len_[state] = len(frames)
    s = build(base, state, frames, status=CAND.format(status), intent=intent, pair=pair(partner, dx, pextra),
              clips=clips(state, start, nxt, partner), events=events, rmRule=rm, bobRule='per frame (see intent)')
    s.pop('approved', None); s.pop('faceFlip', None); s.pop('faceFlipRule', None)
    save(s, D + state + '.json')

def roots(seq, n): return [dict(f, root=(seq[i] if i < len(seq) else 0, 0)) for i, f in enumerate(n)]

# ---- standing: from guard, 20 px out; the shooter travels in to the clinch spacing ----
st_open = [dict(bob=(1, 1, 2), lean=(0, 2), ln='guard-low-rear', lf='guard-low-lead', an=G_N, af=G_F)]
A = roots([0, 2, 8, 8, 2, 0, 0, 0, 0, 0], st_open + SHOT)
B = [CAUGHT[0]] * 3 + CAUGHT[1:]
B = [dict(f) for f in B][:len(A)]
while len(B) < len(A): B.insert(0, dict(CAUGHT[0]))
emit(SH, 'singleLegShotDefended', A, partner='singleLegShotDefendedHit', start='guard', nxt='clinchHold', dx=47,
     pextra={'partnerDxRule': 'starts 47 px apart (in reach); the shooter steps 20 px in, ending at the clinch spacing of 27'},
     status='Single Leg Shot from standing, DEFENDED (target passed the DC), shooter', events=ev(len(A), 4, 'singleLegShotDefended'),
     intent='Single Leg Shot from range (Wrestling): from the guard the shooter drops level, takes a penetration step and drops the near knee, wraps both arms round the opponent\'s leg, lifts it to the hip, stands up with it, then lets it go to take the collar tie; ends Grappling (clinchHold).')
emit(VI, 'singleLegShotDefendedHit', B, partner='singleLegShotDefended', start='guard', nxt='clinchHeld', dx=47,
     status='Single Leg Shot from standing, opponent',
     intent='Opponent side of the standing Single Leg Shot: the near leg is caught and lifted toward the shooter, the fighter hops on the far leg with the arms out for balance, then is bent into the collar tie; ends Grappled (clinchHeld).')

# ---- from the holder: lets go of the neck, drops level and catches the leg in place ----
ho_open = [dict(bob=(1, 1, 2), lean=(1, 4), ln='stance-rear', lf='stance-lead', an=H_N, af=H_F)]
A = roots([0, -2, 0, 2, 0], ho_open + SHOT)
B = [dict(bob=(2, 4, 2), lean=(0, 5), ln='guard-low-rear', lf='guard-low-lead', an=HD_N, af=HD_F)] + [dict(bob=(1, 2, 2), lean=(0, 3), ln='guard-low-rear', lf='guard-low-lead', an=HD_N, af=HD_F, expr='squint')] + CAUGHT[2:]
while len(B) < len(A): B.insert(1, dict(B[1]))
emit(SH, 'clinchSingleLegDefended', A, partner='clinchSingleLegDefendedHit', start='clinchHold', nxt='clinchHold',
     status='Single Leg Shot from the holder, DEFENDED (target passed the DC)', events=ev(len(A), 4, 'clinchSingleLegDefended'),
     intent='Single Leg Shot from the clinch hold (ruling 2026-10-16: legal in the clinch): the holder lets go of the neck, steps back and drops level, catches the opponent\'s near leg and lifts it, stands with it, then retakes the collar tie; ends Grappling.')
emit(VI, 'clinchSingleLegDefendedHit', B, partner='clinchSingleLegDefended', start='clinchHeld', nxt='clinchHeld',
     status='Single Leg Shot from the holder, opponent',
     intent='Held side of the clinch Single Leg Shot: released from the collar tie the fighter straightens, the near leg is caught and lifted, it hops on the far leg, then is bent back into the collar tie.')

# ---- from the held fighter: already low under the collar tie, it shoots straight to the leg; the roles swap ----
he_open = [dict(bob=(2, 4, 2), lean=(0, 5), ln='guard-low-rear', lf='guard-low-lead', an=HD_N, af=HD_F)]
A = roots([0, 0, 2, 2, 0], he_open + SHOT)
B = [dict(bob=(1, 1, 2), lean=(1, 4), ln='stance-rear', lf='stance-lead', an=H_N, af=H_F), dict(bob=(1, 1, 2), lean=(0, 3), ln='guard-low-rear', lf='guard-low-lead', an=band(-70, -110), af=band(-75, -115), expr='squint')] + CAUGHT[2:]
while len(B) < len(A): B.insert(1, dict(B[1]))
emit(SH, 'clinchHeldSingleLegDefended', A, partner='clinchHoldSingleLegDefendedHit', start='clinchHeld', nxt='clinchHold',
     pextra={'heldLayeringUntil': 2, 'heldLayeringRule': 'before this frame the clinch layering roles are reversed (the shooter starts held)'},
     status='Single Leg Shot from the held side, DEFENDED (target passed the DC)', events=ev(len(A), 4, 'clinchHeldSingleLegDefended'),
     intent='Single Leg Shot while Grappled (ruling 2026-10-16: legal while held): bent under the collar tie, the held fighter drops under the holder\'s arms straight to the near leg, lifts it, stands with it and takes the collar tie; the roles swap and it ends Grappling.')
emit(VI, 'clinchHoldSingleLegDefendedHit', B, partner='clinchHeldSingleLegDefended', start='clinchHold', nxt='clinchHeld',
     pextra={'heldLayeringUntil': 2},
     status='Single Leg Shot from the held side, holder',
     intent='Holder side of the held Single Leg Shot: the collar tie is lost as the held fighter drops under it, the near leg is caught and lifted, the fighter hops, then is bent into the collar tie; ends Grappled.')


# ================= success (target failed the DC): the caught leg is driven through and the shooter lands in the Mount =================
# Christopher 2026-10-16: Single Leg Shot goes into the Mount; the clinch-ending clips above play when the target passes the DC.
# Frames: the opening and SHOT[0:6] (catch and lift), then the approved Sweeping Shoulder from its frame 4 (fall, landing, kneel astride).
SSH = copy.deepcopy(VI)
K0 = 4
def ss_part(base, extra_root):
    return [dict(src=k, root=((base['rootMotion']['E'][k][0] + (extra_root[k - K0] if k - K0 < len(extra_root) else 0)), 0)) for k in range(K0, base['frames'])]
def fx_shift(fx, off):
    f = copy.deepcopy(fx); f['frames'] = [dict(e, frame=e['frame'] - K0 + off) for e in f['frames'] if e['frame'] >= K0]; return f
def emit_mount(state, partner, opener_s, opener_v, start_s, start_v, label, intent_s, intent_v, pextra=None, pre_root=None):
    head_s = roots(pre_root, opener_s + SHOT[:6]); m = len(head_s)
    head_v = opener_v[:m]
    A = head_s + ss_part(SH, [3, 3, 3, 2])
    B = [dict(f, root=(0, 0)) for f in head_v] + ss_part(SSH, [])
    ml = copy.deepcopy(SH['pair']['mountLayering']); ml['fromFrame'] = ml['fromFrame'] - K0 + m
    px = {'mountLayering': ml}; px.update(pextra or {})
    F = len(A); act = m + (5 - K0)
    e = [{'frame': i, 'type': 'startup' if i < act else 'active' if i == act else 'recovery'} for i in range(F)]
    e[act].update({'move': state, 'damage': 'throw', 'effect': 'takedown to Mount (user Mounting, target Mounted)'})
    evs = {'rule': 'per-frame gameplay data per facing; the active frame is the landing (provisional)', 'E': e, 'W': copy.deepcopy(e)}
    for base, st, frames, other, start, nxt, intent, events, fx in (
            (SH, state, A, partner, start_s, 'mountTop', intent_s, evs, None),
            (SSH, partner, B, state, start_v, 'mountBottom', intent_v, None, fx_shift(SSH['fx'], m))):
        len_[st] = F
        s = build(base, st, frames, status=CAND.format(label + (', shooter' if st == state else ', target')), intent=intent,
                  pair=pair(other, 47 if start_s == 'guard' else 27, dict(px, **({'partnerDxRule': 'starts 47 px apart; the shooter steps in'} if start_s == 'guard' else {}))),
                  clips={'rule': f'plays from {start}; the partner plays {other} on the same frames; the target failed the DC, so it ends in the Mount (next: {nxt})', st: {'frames': list(range(F)), 'fps': 12, 'next': nxt}},
                  events=events, fx=fx, rmRule='per-frame step (screen px)', bobRule='per frame (see intent)')
        s['pair']['layeringRule'] = 'the shooter takes the holder layers until the Mount layering starts'
        s.pop('approved', None); s.pop('faceFlip', None); s.pop('faceFlipRule', None)
        save(s, D + st + '.json')

V_ST = [CAUGHT[0]] * 3 + CAUGHT[1:]
emit_mount('singleLegShot', 'singleLegShotHit', st_open, V_ST, 'guard', 'guard', 'Single Leg Shot from standing, success (target failed the DC)',
    'Single Leg Shot from range, success: the shooter drops level, shoots in on one knee, wraps and lifts the leg, then drives through it so the target falls on the back, and lands kneeling astride; ends Mounting (mountTop).',
    'Target side of the successful Single Leg Shot: the near leg is caught and lifted, then the fighter is driven over onto the back with a dust splash; ends Mounted (mountBottom).',
    pre_root=[0, 2, 8, 8, 2])
V_HO = [dict(bob=(2, 4, 2), lean=(0, 5), ln='guard-low-rear', lf='guard-low-lead', an=HD_N, af=HD_F), dict(bob=(1, 2, 2), lean=(0, 3), ln='guard-low-rear', lf='guard-low-lead', an=HD_N, af=HD_F, expr='squint')] * 1 + [dict(bob=(1, 2, 2), lean=(0, 3), ln='guard-low-rear', lf='guard-low-lead', an=HD_N, af=HD_F, expr='squint')] + CAUGHT[2:]
emit_mount('clinchSingleLeg', 'clinchSingleLegHit', ho_open, V_HO, 'clinchHold', 'clinchHeld', 'Single Leg Shot from the holder, success (target failed the DC)',
    'Single Leg Shot from the clinch hold, success: the holder lets go of the neck, drops and catches the near leg, lifts it, then drives through so the opponent falls on the back, and lands kneeling astride; ends Mounting.',
    'Held side of the successful clinch Single Leg Shot: released, the near leg is caught and lifted, then the fighter is driven onto the back; ends Mounted.',
    pre_root=[0, -2, 0, 2])
V_HE = [dict(bob=(1, 1, 2), lean=(1, 4), ln='stance-rear', lf='stance-lead', an=H_N, af=H_F), dict(bob=(1, 1, 2), lean=(0, 3), ln='guard-low-rear', lf='guard-low-lead', an=band(-70, -110), af=band(-75, -115), expr='squint'), dict(bob=(1, 1, 2), lean=(0, 3), ln='guard-low-rear', lf='guard-low-lead', an=band(-70, -110), af=band(-75, -115), expr='squint')] + CAUGHT[2:]
emit_mount('clinchHeldSingleLeg', 'clinchHoldSingleLegHit', he_open, V_HE, 'clinchHeld', 'clinchHold', 'Single Leg Shot from the held side, success (target failed the DC)',
    'Single Leg Shot while Grappled, success: bent under the collar tie, the held fighter drops under the holder\'s arms to the near leg, lifts it, drives through so the holder falls on the back, and lands kneeling astride; ends Mounting.',
    'Holder side of the successful held Single Leg Shot: the collar tie is lost, the near leg is caught and lifted, then the fighter is driven onto the back; ends Mounted.',
    pextra={'heldLayeringUntil': 2}, pre_root=[0, 0, 2, 2])
print(len_)
