"""Grappling backlog part 3 (2026-10-16): held-side Body Shot, holder Choke Slam, Mount top Sumo Palm and top knife.
Shield Bash reuses the approved clinch elbow pairs (no shield asset), so it has no new states."""
import json, copy, sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(1, '/mnt/project-files/hex-sprites/tools')
from strikelib import make, band, ev, D, L, G, HG, CAND
from gen import build, save, load, events_for

def fit(state, fx=None):
    """trim per-frame arrays the base carried at its own length (bodyRotation, fx) to the new frame count"""
    s = L(state); n = s['frames']
    br = s.get('bodyRotation')
    if br:
        for k in ('angle', 'dx', 'dy', 'groundSnap'): br[k] = (br[k] * n)[:n]
    if fx is not None: s['fx']['frames'] = fx
    elif 'fx' in s: s['fx']['frames'] = [f for f in s['fx']['frames'] if f['frame'] < n]
    json.dump(s, open(D + state + '.json', 'w'), indent=2); open(D + state + '.json', 'a').write('\n')

def mountclip(state, base_next):
    s = L(state); n = s['frames']
    s['clips'] = {'rule': f'plays from {base_next} and returns to it; the partner plays {s["pair"]["partner"]} on the same frames', state: {'frames': list(range(n)), 'fps': 12, 'next': base_next}}
    json.dump(s, open(D + state + '.json', 'w'), indent=2); open(D + state + '.json', 'a').write('\n')

# ---------------- held-side Body Shot: from under the collar tie, a short hook up into the holder's ribs ----------------
make('clinchHeldUppercut', 'clinchHeldBodyShot', 'clinchHoldBodyShotHit',
     [HG, band(-30, 205), band(-18, 198), band(-52, -58), band(-64, -68), band(-62, -66), band(-40, 205), HG],
     ([2, 2, 3, 2, 2, 2, 2, 2], [4, 4, 5, 4, 4, 4, 4, 4], [2, 2, 3, 2, 2, 2, 2, 2]),
     ([0, 0, -1, 1, 2, 2, 1, 0], [5, 5, 4, 6, 6, 6, 5, 5]),
     'Body Shot from the held side of the clinch, paired with clinchHoldBodyShotHit',
     "Body Shot while Grappled (audit 2026-10-16: kept for both roles): bent under the collar tie with the far hand on the holder's chest, the held fighter drops the near fist to the hip, then turns the hips into a short hook up into the holder's ribs and returns the hand to the chest.",
     'clinchHeld', events=ev(8, [3], 'clinchHeldBodyShot', [20, 28, 12, 10], 'medium'))
make('clinchHoldHit', 'clinchHoldBodyShotHit', 'clinchHeldBodyShot',
     [G, G, G, band(-78, -112), band(-76, -110), band(-78, -114), G, G],
     ([1, 1, 1, 2, 3, 2, 1, 1], [1, 1, 1, 3, 3, 2, 2, 1], [2, 2, 2, 2, 3, 2, 2, 2]),
     ([1, 1, 1, 0, -1, 0, 1, 1], [4, 4, 4, 6, 6, 5, 4, 4]),
     'holder side of the held Body Shot, paired with clinchHeldBodyShot',
     "The holder's side of the held Body Shot: the ribs are hit, the hips jerk back and the chest folds over the punch with pain eyes; the collar tie holds.",
     'clinchHold', expr=[None, None, None, 'pain', 'pain', 'squint', None, None])

import math
def setfar(state, far):
    s = L(state); s['arms']['far'] = far
    json.dump(s, open(D + state + '.json', 'w'), indent=2); open(D + state + '.json', 'a').write('\n')

def ik(sx, sy, tx, ty, forward=True):
    """band angles (upper, forearm; 0 = down, negative = forward) that put the fist at (tx, ty) from shoulder (sx, sy)"""
    dx, dy = tx - sx, ty - sy; d = min(math.hypot(dx, dy), 14.9)
    th = math.atan2(-dx, dy); off = math.acos((64 + d * d - 49) / (16 * d))
    best = None
    for sg in (1, -1):
        ua = th + sg * off; ex, ey = -8 * math.sin(ua), 8 * math.cos(ua)
        fa = math.atan2(-(dx - ex), dy - ey)
        score = ex if forward else -ey
        if best is None or score > best[0]: best = (score, ua, fa)
    return band(round(math.degrees(best[1])), round(math.degrees(best[2])))

# ---------------- Mount top Sumo Palm (Christopher 2026-10-16: two strikes, near hand first, then a similar off-hand strike) ----------------
I, C1, C2, PS, PR = band(-15, -150), band(-25, 205), band(-22, 200), band(-40, -38), band(-25, -140)
# Christopher 2026-10-16: the first far-hand strike read as an elbow; the far arm now chambers at the shoulder and drives fully straight to the face,
# and the mounted fighter's framing arms are knocked down out of its way so the fist shows at the face
FI, FC1, FC2, FS, FR = band(-40, -25), band(-30, 200), band(-45, 190), band(-30, -26), band(-40, -70)
make('mountGroundPound', 'mountPalm', 'mountPalmHit',
     [I, C1, C2, PS, PS, PR, band(10, 150), band(15, 140), band(15, 140), PR, I],
     ([10, 9, 8, 13, 13, 10, 8, 13, 13, 11, 10], [10, 9, 8, 13, 13, 10, 8, 13, 13, 11, 10], [11, 9, 8, 14, 14, 10, 8, 14, 14, 11, 11]),
     ([0, 0, -1, 2, 2, 0, -1, 3, 3, 1, 0], [4, 2, 1, 11, 11, 4, 1, 12, 12, 6, 4]),
     'Sumo Palm from the top of the Mount, paired with mountPalmHit',
     'Sumo Palm while Mounting (sheet: top-control strike; Christopher 2026-10-16: two strikes): from the mountTop idle the rider pulls the near hand to the shoulder and drops the body weight into a straight thrust of the heel of the hand down into the mounted fighter\'s face; as the near hand comes back, the far hand leaves its post, chambers and drives the same thrust, then returns to the post. The rig has no open-hand shape yet, so the hands read as fists.',
     'mountTop', events=ev(11, [3, 7], 'mountPalm', [4, 46, 12, 10], 'heavy'))
setfar('mountPalm', [FI, FI, FI, FI, FI, FC1, FC2, FS, FS, FR, FI])
H0, H1, H2, H3 = band(-70, -150), band(-40, -120), band(-45, -125), band(-50, -130)
make('mountGroundPoundHit', 'mountPalmHit', 'mountPalm',
     [H0, band(-75, -158), band(-80, -165), H1, H2, H3, band(-30, -100), band(-10, -50), band(-12, -55), band(-50, -130), H0],
     ([0] * 11, [0] * 11, [0] * 11),
     ([0] * 11, [0, 0, 0, -2, -2, -1, 0, -2, -2, -1, 0]),
     'mounted side of the top Sumo Palm, paired with mountPalm',
     'The mounted fighter\'s side of the two-strike top Sumo Palm: the forearms frame up; each palm drives the head back into the ground with pain eyes and knocks the arms aside, and they come back up to frame between and after the strikes.',
     'mountBottom', expr=[None, 'squint', 'squint', 'pain', 'pain', 'squint', 'squint', 'pain', 'pain', 'squint', None])
fit('mountPalm'); fit('mountPalmHit', fx=[{'frame': f, 'splash': [{'pattern': 'hitStar', 'at': [6, 52]}, {'pattern': 'lines', 'at': [2, 44]}]} for f in (3, 7)] + [{'frame': f, 'splash': [{'pattern': 'strain', 'at': [7, 50]}]} for f in (4, 8)])
mountclip('mountPalm', 'mountTop'); mountclip('mountPalmHit', 'mountBottom')

# ---------------- Mount-top Kyoketsu-Shoge stance (Christopher 2026-10-16): the tanto guard (oneHandGuard) while Mounting ----------------
# near hand holds the tanto low in front of the chest, blade pointing down at the mounted fighter; the far hand stays posted as in mountTop.
TG = dict(band(-25, -70), fistKind='forward')
make('mountTop', 'mountTopTantoGuard', 'mountBottom', [TG] * 4,
     ([10, 10, 11, 11], [10, 10, 11, 11], [11, 10, 11, 12]),
     ([0] * 4, [5] * 4),
     'Mounting in Kyoketsu-Shoge Stance (tanto guard on top of the Mount), paired with mountBottom',
     'Kyoketsu-Shoge Stance while Mounting (Christopher 2026-10-16): the mountTop kneel astride with the oneHandGuard tanto grip; the near fist holds the tanto low in front of the chest with the blade pointing down at the mounted fighter, the far hand stays posted on the chest, breathing 1 px as in mountTop.',
     'mountTopTantoGuard')
_s = L('mountTopTantoGuard')
_s['clips'] = {'rule': 'loops while the fighter is Mounting in Kyoketsu-Shoge Stance (tanto drawn); the mounted fighter plays mountBottom; mountKnife plays from and returns to it',
               'mountTopTantoGuard': {'frames': [0, 1, 2, 3], 'fps': 5, 'loop': True, 'next': 'mountTop'}}
_s['pair']['mountLayering'] = copy.deepcopy(L('mountGroundPound')['pair']['mountLayering'])
json.dump(_s, open(D + 'mountTopTantoGuard.json', 'w'), indent=2); open(D + 'mountTopTantoGuard.json', 'a').write('\n')

# ---------------- Mount top knife (top only; Christopher 2026-10-16: both hands on the knife, starts in front of the head, straight down; from the tanto stance) ----------------
KB = ([10, 9, 8, 8, 12, 12, 8, 12, 12, 11, 10], [10, 9, 8, 8, 12, 12, 8, 12, 12, 11, 10], [11, 9, 8, 8, 13, 13, 8, 13, 13, 11, 11])
KL = ([0, 0, 0, 0, 2, 2, 0, 2, 2, 1, 0], [5, 4, 2, 2, 8, 8, 2, 8, 8, 6, 5])
KX, KUPY, KDNY = 41, 18, 50
def kpose(k, ty):
    return dict(ik(32 + KL[1][k] * 0.5, 23 + KB[2][k], KX, ty), fistKind='forward')
# Christopher 2026-10-16 (stance approved): the strike starts and ends on the approved mountTopTantoGuard frame 0 (same arm, bob, lean and grip),
# and the in-between frames move the fist on a path that leaves and rejoins that guard hand
def kp(k, tx, ty): return dict(ik(32 + KL[1][k] * 0.5, 23 + KB[2][k], tx, ty), fistKind='forward')
KN = [TG, kp(1, 45, 32), kpose(2, KUPY), kpose(3, KUPY), kpose(4, KDNY), kpose(5, KDNY), kpose(6, KUPY), kpose(7, KDNY), kpose(8, KDNY), kp(9, 46, 46), TG]
make('mountGroundPound', 'mountKnife', 'mountKnifeHit', KN, KB, KL,
     'Viper Strike (knife) from the top of the Mount in Kyoketsu-Shoge Stance, paired with mountKnifeHit',
     'Knife stab while Mounting (audit 2026-10-16: kept on top, banned from the bottom; Christopher 2026-10-16: two hands on the knife, from the Mount-top tanto stance): from mountTopTantoGuard the far hand leaves its post and joins the near hand on the handle; both hands raise the tanto in front of the face with the blade pointing forward and down at the mounted fighter, then drive it straight down into the chest, twice, and settle back into the stance.',
     'mountTopTantoGuard', events=ev(11, [4, 7], 'mountKnife', [10, 50, 12, 8], 'medium'))
setfar('mountKnife', [band(-40, -25), band(-35, -90)] + KN[2:9] + [band(-35, -60), band(-40, -25)])
make('mountGroundPoundHit', 'mountKnifeHit', 'mountKnife',
     [H0, band(-72, -155), band(-75, -160), band(-75, -160), H1, band(-52, -124), band(-70, -150), H1, band(-52, -124), band(-60, -140), H0],
     ([0] * 11, [0] * 11, [0] * 11),
     ([0] * 11, [0, 0, 0, 0, 1, 1, 0, 1, 1, 0, 0]),
     'mounted side of the top knife stab, paired with mountKnife',
     'The mounted fighter\'s side of the top knife stab: the forearms frame up; on each stab the chest jerks, the head lifts a pixel with pain eyes and the arms are pushed down, then frame again.',
     'mountBottom', expr=[None, 'squint', 'squint', 'squint', 'pain', 'pain', 'squint', 'pain', 'pain', 'squint', None])
fit('mountKnife')
# Christopher 2026-10-16: a subtle red streak where the tanto lands (the mounted fighter's chest), on each stab and fading the frame after
fit('mountKnifeHit', fx=[{'frame': f, 'splash': [{'pattern': 'slash', 'at': [17, 56]}]} for f in (4, 7)] + [{'frame': f, 'splash': [{'pattern': 'slashFade', 'at': [18, 57]}]} for f in (5, 8)])
_s = L('mountKnifeHit')
_s['fx']['rule'] = 'a subtle red slash streak at the mounted fighter\'s chest on each landed stab, fading the frame after'
_s['fx']['top'] = True  # drawn over both fighters so the rider's body does not hide it
_s['fx']['palette'].update({'R': '#a01818', 'r': '#d04030'})
_s['fx']['patterns'].update({'slash': ['r.....', '.Rr...', '..RR..', '...rR.', '.....r'], 'slashFade': ['r....', '.R...', '..r..', '...r.']})
json.dump(_s, open(D + 'mountKnifeHit.json', 'w'), indent=2); open(D + 'mountKnifeHit.json', 'a').write('\n')
mountclip('mountKnife', 'mountTopTantoGuard'); mountclip('mountKnifeHit', 'mountBottom')

# ---------------- Choke Slam (holder only; banned while held): throat grab, lift, slam on the back, haul back up into the clinch ----------------
# engine: Choke Slam is damage + guard break with no position change, so the pair returns to the clinch hold on the same pivots.
A = load(D + 'clinchSuplex.json'); B = load(D + 'clinchSuplexHit.json'); HD = load(D + 'clinchHeld.json')
fa = [
    dict(src=0),
    dict(src=0, bob=(1, 1, 1), lean=(0, 2), an=band(-92, -105)),
    dict(src=0, bob=(0, 0, 0), lean=(0, 1), ln='stance-lead', lf='stance-rear', an=band(-100, -110), root=(2, 0)),
    dict(src=0, bob=(0, 0, -1), lean=(-1, 0), ln='stance-lead', lf='drive-rear', an=band(-125, -140)),
    dict(src=0, bob=(0, 0, -2), lean=(-1, -1), ln='stance-lead', lf='drive-rear', an=band(-138, -150)),
    dict(src=0, bob=(3, 3, 3), lean=(1, 6), ln='guard-low-lead', lf='drive-rear', an=band(-80, -55), root=(4, 0)),
    dict(src=0, bob=(10, 10, 11), lean=(2, 10), ln='kneel-near', lf='kneel-far', an=band(-22, -18), root=(3, 0)),
    dict(src=0, bob=(10, 10, 11), lean=(2, 10), ln='kneel-near', lf='kneel-far', an=band(-22, -18)),
    dict(src=0, bob=(9, 9, 10), lean=(2, 9), ln='kneel-near', lf='kneel-far', an=band(-26, -22)),
    dict(src=0, bob=(6, 6, 7), lean=(2, 9), ln='squat-lead', lf='squat-rear', an=band(-48, -35)),
    dict(src=0, bob=(5, 5, 5), lean=(1, 8), ln='guard-low-lead', lf='guard-low-rear', an=band(-55, -50)),
    dict(src=0, bob=(3, 3, 3), lean=(1, 6), ln='guard-low-lead', lf='guard-low-rear', an=band(-68, -85), root=(-4, 0)),
    dict(src=0, bob=(2, 2, 2), lean=(1, 5), an=band(-76, -105), root=(-5, 0)),
    dict(src=0, bob=(1, 1, 2), lean=(1, 4), an=band(-82, -118)),
]
pair = {'rule': 'paired clip: the holder takes the held fighter by the throat, lifts them off the ground, slams them flat on the back in front and hauls them back up into the clinch; the partner pivot sits partnerDx px ahead along the facing (the clinch gap)',
        'partner': 'clinchChokeSlamHit', 'partnerDx': 27, 'layering': A['pair']['layering']}
n = len(fa)
evs = events_for(n, 6, 'clinchChokeSlam', 'Choke Slam: 32 power, Guard Break (2x); no position change, the clinch holds', 'no displacement: both fighters keep their cells')
evs['E'][6]['damage'] = 'heavy'; evs['W'][6]['damage'] = 'heavy'
sa = build(A, 'clinchChokeSlam', fa,
           status=CAND.format('paired with clinchChokeSlamHit; returns to the clinch'),
           intent='Wrestling Choke Slam from the clinch (holder only; audit 2026-10-16: banned while held): the far hand keeps the collar tie, the near hand slides from the neck to the throat and stands the held fighter up, lifts them off the ground, then drives them down flat on their back in front, holds the slam, and hauls them back up into the clinchHold idle (the engine keeps the grapple and both cells).',
           pair=pair,
           clips={'rule': 'plays from clinchHold; the held fighter plays clinchChokeSlamHit on the same frames; returns to clinchHold', 'clinchChokeSlam': {'frames': list(range(n)), 'fps': 12, 'next': 'clinchHold'}},
           events=evs,
           bobRule='stands tall for the lift, drops into a squat to drive the slam, rises to the clinch idle',
           leanRule='leans back under the lift, driven forward over the slam, back to the clinch lean',
           rmRule='per-frame step (screen px): steps in with the slam and back to the clinch spot as the held fighter is hauled up')
# Christopher 2026-10-16: the far arm drops in unison with the main hand (both hands lift and drive the slam)
FAR0 = sa['arms']['far'][0]
sa['arms']['far'] = [FAR0, FAR0] + [band(a['angle'] - 4, a['elbow']['angle'] - 4) for a in sa['arms']['near'][2:12]] + [band(-86, -120), FAR0]
save(sa, D + 'clinchChokeSlam.json')

LY = (270, 10, 0, True); UP = (0, 0, 0, False)
P = lambda s, *names: [p for p in s['legs']['poses'] if p['name'] in names]
fb = [
    dict(src=0),
    dict(src=0, bob=(1, 2, 1), lean=(0, 3), an=band(-100, -150), af=band(-96, -146), expr='squint', root=(3, 0)),
    dict(src=0, bob=(0, 0, 0), lean=(0, 0), ln='stance-lead', lf='stance-rear', an=band(-120, -165), af=band(-115, -160), expr='pain', root=(1, 0)),
    dict(src=3, bob=(0, 0, 0), lean=(0, -1), ln='dangle-near', lf='dangle-far', an=band(-130, -170), af=band(-124, -166), rot=(0, 1, -4, False), expr='pain', root=(0, 0)),
    dict(src=4, bob=(0, 0, 0), lean=(0, -1), ln='kick-near', lf='kick-far', an=band(-135, -172), af=band(-128, -168), rot=(0, 1, -6, False), expr='pain', root=(0, 0)),
    dict(src=5, an=band(30, -170), af=band(25, -160), rot=(270, 10, -4, False), expr='pain', root=(0, 0)),
    dict(src=6, rot=LY, expr='pain'), dict(src=7, rot=LY, expr='pain'), dict(src=8, rot=LY, expr='pain', an=band(-100, -160), af=band(-95, -155)),
    dict(src=9, rot=LY, expr='squint', an=band(-95, -155), af=band(-90, -150)),
    dict(src=0, bob=(11, 11, 11), lean=(0, 7), ln='kneel-near', lf='kneel-far', an=band(-90, -150), af=band(-80, -140), rot=UP, expr='squint', root=(-1, 0)),
    dict(src=0, bob=(8, 9, 8), lean=(0, 7), ln='guard-low-lead', lf='guard-low-rear', an=band(-80, -130), af=band(-75, -130), rot=UP, expr='squint'),
    dict(src=0, bob=(6, 7, 6), lean=(0, 6), ln='guard-low-lead', lf='guard-low-rear', an=band(-66, -105), af=band(-70, -120), rot=UP, expr='squint', root=(-1, 0)),
    dict(src=0, rot=UP),
]
fx = copy.deepcopy(B['fx'])
fx['rule'] = 'a smear trails the head as the lifted fighter is driven down; the slam throws a dust cloud with impact lines, which breaks into two puffs and specks'
fx['frames'] = [
    {'frame': 5, 'smear': {'from': -20, 'to': 80, 'radii': [30, 29, 26, 25], 'tail': 'w', 'head': 'W'}},
    {'frame': 6, 'splash': [{'pattern': 'dustBig', 'at': [18, 63]}, {'pattern': 'lines', 'at': [24, 45]}]},
    {'frame': 7, 'splash': [{'pattern': 'dustBig', 'at': [16, 63]}, {'pattern': 'puff', 'at': [6, 62]}, {'pattern': 'puff', 'at': [50, 62]}]},
    {'frame': 8, 'splash': [{'pattern': 'puff', 'at': [4, 62]}, {'pattern': 'puff', 'at': [52, 62]}]},
    {'frame': 9, 'splash': [{'pattern': 'speck', 'at': [3, 60]}, {'pattern': 'speck', 'at': [56, 60]}]},
]
pairB = copy.deepcopy(pair); pairB['partner'] = 'clinchChokeSlam'
sb = build(B, 'clinchChokeSlamHit', fb,
           status=CAND.format('paired with clinchChokeSlam; returns to the clinch'),
           intent="The held fighter's side of Choke Slam, frame for frame with clinchChokeSlam: stood up by the throat with both hands on the holder's wrist, lifted clear of the ground with the legs kicking, driven down flat on the back (a quarter turn, blur frame) with pain eyes and a heavy dust splash, then hauled up through a kneel and a crouch back into the clinchHeld idle.",
           newPoses=P(A, 'kneel-near', 'kneel-far'), pair=pairB, fx=fx, airborne=(3, 4, 5),
           clips={'rule': 'plays on the held fighter when the holder plays clinchChokeSlam; returns to clinchHeld', 'clinchChokeSlamHit': {'frames': list(range(n)), 'fps': 12, 'next': 'clinchHeld'}},
           bobRule='upright under the throat grab, the lift and slam are carried by bodyRotation, then low through the half kneel back to the held bob',
           rotRule='quarter turns only (user ruling 2026-10-15): lifted upright off the ground (dy) for two frames, frame 5 is a blur frame already flat on the back (270) in the air, 6-9 rest on the ground, frame 10 upright again on the knees',
           rmRule='per-frame step (screen px): pulled back toward the holder as it is hauled up (net zero over the clip)')
# root nets zero: held pulled in 3+1, knocked back 2 by the slam, back 1+1 on the rise
sb['rootMotion']['E'][6] = [-2, 0]
assert sum(x for x, _ in sb['rootMotion']['E']) == 0 and sum(x for x, _ in sa['rootMotion']['E']) == 0, (sb['rootMotion']['E'], sa['rootMotion']['E'])
sb['rootMotion']['W'] = [[-x, y] for x, y in sb['rootMotion']['E']]
save(sb, D + 'clinchChokeSlamHit.json')
# approvals (Christopher 2026-10-16) survive re-runs
for n, d in (('clinchChokeSlam', 'Choke Slam from the clinch hold, paired with clinchChokeSlamHit; returns to the clinch'),
             ('clinchChokeSlamHit', 'held side of Choke Slam, paired with clinchChokeSlam; returns to the clinch'),
             ('mountPalm', 'two-strike Sumo Palm from the top of the Mount, paired with mountPalmHit'),
             ('mountPalmHit', 'mounted side of the two-strike top Sumo Palm, paired with mountPalm'),
             ('mountTopTantoGuard', 'Mounting in Kyoketsu-Shoge Stance, tanto guard on top of the Mount, paired with mountBottom'),
             ('mountKnife', 'two-handed knife stab from the Mount-top tanto stance, paired with mountKnifeHit'),
             ('mountKnifeHit', 'mounted side of the top knife stab, paired with mountKnife'),
             ('clinchHeldBodyShot', 'Body Shot from the held side of the clinch, paired with clinchHoldBodyShotHit'),
             ('clinchHoldBodyShotHit', 'holder side of the held Body Shot, paired with clinchHeldBodyShot')):
    _s = L(n); _s['status'] = f'E/W approved by user 2026-10-16 ({d}); S/N to author'
    json.dump(_s, open(D + n + '.json', 'w'), indent=2); open(D + n + '.json', 'a').write('\n')
print('ok')

