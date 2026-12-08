"""Balance sheet v1 Muay Thai strikes (Geoffrey's sheet 2026-12-06; thread "Animate balance sheet moves", 2026-12-08):
own clips for the sheet's Muay Thai moves that borrowed jab+cross / uppercut / teep / knee / elbow / whirlwind / haymaker.
Same builder as boxing_sheet.py (astro.py spec over universal.py) but every clip starts and ends in the approved
muayThaiGuard frame (MT legs, lead heel up; Christopher 2026-10-20: abilities used from a stance start and end in it).
Punch frames plant the lead heel (mt-lead-flat). Spins turn the figure away for one frame (awayFrames) with a whole-body
onion ghost; limb smears are synced to the striking limb (ANIMATION_RULES "Motion fx: limb vs whole body").
Reused as they are: Jab/Cross/Counter Cross -> muayThaiJabCross, Lead Teep -> muayThaiTeep (it is the lead-leg teep),
Roundhouse/Calf Kick/Knee Strikes/Elbow Strike/Uppercut -> their approved clips, Superman Punch -> supermanPunch,
Clinch Elbows -> muayThaiElbow. Jap Kha Gwaad / Gwaad Laang (dumps) go with the clinch-throw group.
Run: same pipeline as boxing_sheet.py (/tmp/bx/run6.sh with B=mt_sheet)."""
import sys, os, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import boxing_sheet as B
import astro, universal as U, mtstrikes as MT
from universal import band, g, kleg

for p_ in MT.POSES + [MT.pose(MT.BASE, n) for n in ('mt-lead', 'mt-rear', 'mt-lead-up')] + [
        kleg('lteep-low', (33, 40), (41, 42), (49, 46), 'blade'),       # lead teep pushed into the thigh
        kleg('axe-up', (34, 40), (39, 28), (44, 15), 'pointFwd'),       # rear leg swung straight up past the head
        kleg('axe-down', (34, 40), (41, 33), (49, 27), 'blade'),         # heel chopping down onto the collarbone
        kleg('qm-high', (34, 40), (42, 31), (51, 24), 'pointFwd'),      # question mark: the low chamber turned over to the head
        kleg('hk-heel', (34, 40), (43, 30), (51, 27), 'blade'),
        kleg('hk-hook', (34, 40), (43, 24), (53, 19), 'blade'),       # spinning hook kick v3.2: thigh high toward the head, knee softly bent toward the hamstring, heel leading into the jaw
        kleg('knee-diag', (35, 40), (45, 35), (39, 45), 'toe30k'),      # knee driven up and in on the diagonal
        kleg('knee-hz', (35, 40), (45, 38), (37, 40), 'toe30k'),     # knee swung round level, shin flat behind
        kleg('knee-curve', (35, 40), (44, 34), (42, 43), 'toe30k'),     # knee arcing in from outside
        kleg('knee-side', (35, 40), (42, 37), (36, 44), 'toe30k'),      # short clinch knee to the side
        kleg('knee-high', (35, 40), (46, 31), (40, 41), 'toe30k'),      # straight knee driven to the sternum
        kleg('fk-tuck', (33, 40), (38, 44), (34, 50), 'toe30k')]:       # flying knee: trailing leg tucked under
    if not any(q['name'] == p_['name'] for q in U.POSES): U.POSES.append(p_)

GN, GF = MT.GN, MT.GF
M = dict(an=GN, af=GF, bob=(1, 1, 2), lean=(0, 2), ln='mt-rear', lf='mt-lead', root=(0, 0))
def m(**k): return g(**{**M, **k})
def p(**k): return m(**{'lf': 'mt-lead-flat', **k})
RN, RF, clip = B.RN, B.RF, B.clip
HEAD, BODY, LEGT = [42, 22, 12, 8], [42, 30, 12, 8], [42, 44, 12, 8]
def ST(k, dx, dy, big='star6'): return {k: [(big, 'head', dx, dy)], k + 1: [('star3', 'head', dx + 1, dy - 1)]}
SH = lambda k, hand, dx=3, dy=-1, big='star6': B.S(k, hand, dx, dy, big)

def from_boxing(src, ab, intent):   # the boxing clip on Muay Thai legs (guard frames lead heel up, strike frames heel planted)
    c = list(copy.deepcopy(B.CLIPS[src])); fr = c[3]
    for i, f_ in enumerate(fr):
        edge = i in (0, len(fr) - 1)
        if f_.get('ln') == 'stance-rear': f_['ln'] = 'mt-rear'
        if f_.get('lf') == 'stance-lead': f_['lf'] = 'mt-lead' if edge else 'mt-lead-flat'
    c[0], c[2] = ab, intent; c[6] = dict(c[6], extra=B.tgt(ab, c[1])); return tuple(c)

CLIPS = {
 'mtShortHook': from_boxing('boxLeadHook', 'Short Hook', 'Short Hook (Muay Thai): the boxing lead hook thrown from the Muay Thai guard: lead heel comes down, tight lead hook to the jaw, back to the MT guard.'),
 'mtLongHook': from_boxing('boxLoopingHook', 'Long Hook', 'Long Hook (Muay Thai): a wide looping rear hook from the Muay Thai guard, back to the MT guard.'),
 'mtOverhand': from_boxing('boxOverhand', 'Overhand', 'Overhand (Muay Thai): rear hand looped over the top from the Muay Thai guard, back to the MT guard.'),
 'mtSpinBackfist': clip('Spinning Backfist', 4, 'Spinning Backfist v2 (Christopher 2026-12-08 brief, five phases): setup (held 2 frames): the lead foot steps forward and across, the torso coils over the front leg, the rear (striking) arm pulled across the chest, eyes on the target over the lead shoulder; turn: one frame with the back to the camera (the N figure: shoulder blades, back of the head, back of the belt), both elbows tucked into the ribs, rear heel up; whip: the head snaps round first and a single wide swing smear carries the arm from the back shoulder out in front of the face (smear in-between frame, glove leading); impact (held 3 frames): rear arm at full reach, elbow a touch bent, back of the fist to the temple, thumb down (glove turned over), lead arm thrown back for balance, feet planted wide; recovery: the fist comes back to the chin on a lower path and the rear foot steps back into the Muay Thai guard.',
  [m(), p(an=band(-75, 150), af=band(-40, 215), lean=(2, 4), root=(1, 0), ln='mt-rear', lf='im-step-lead'), p(an=band(-75, 150), af=band(-40, 215), lean=(2, 4), ln='mt-rear', lf='im-step-lead'),
   p(an=band(-15, 195), af=band(-20, 205), lean=(0, 1), ln='cross-rear', lf='im-step-lead'),
   p(an=band(-94, -75), af=band(35, 40), bob=(2, 2, 2), lean=(1, 3), root=(1, 0), **B.DRIVE), p(an=band(-94, -75), af=band(35, 40), bob=(2, 2, 2), lean=(1, 3), **B.DRIVE),
   p(an=band(-94, -75), af=band(35, 40), bob=(2, 2, 2), lean=(1, 3), **B.DRIVE), p(an=band(-35, 215), af=GF, lean=(0, 2), root=(-2, 0)), m()],
  [None, 'squint', 'squint', 'strain', 'strain', 'strain', 'strain', None, None], HEAD, 'heavy', {4: [('star6', 'hand', 2, -1)], 5: [('star3', 'hand', 3, -2)]}, 'E: +1 the lead step, +1 the strike, -2 the step back (net 0)'),
 'mtRearTeep': clip('Teep Kick', 2, 'Teep Kick (rear leg): the rear knee comes to the chest, hips push through, flat sole to the belly, torso leans back; the lead foot stays planted.',
  [m(), p(bob=(0, 0, 1), lean=(0, 0), ln='teep-chamber'), p(bob=(0, 0, 1), lean=(2, -3), root=(1, 0), ln='teep'), p(bob=(0, 0, 1), lean=(2, -3), ln='teep'),
   p(bob=(0, 0, 1), lean=(0, 0), ln='teep-chamber'), m()],
  [None, None, 'strain', 'strain', None, None], [46, 34, 12, 10], 'heavy', ST(2, 15, 20), 'E: +1 push'),
 'mtLegTeep': clip('Leg Teep', 2, 'Leg Teep: a short lead-leg teep stamped into the front of the thigh (low chamber, sole flat, little lean) to stop the advance.',
  [m(), m(bob=(0, 0, 1), lean=(0, 1), lf='lteep-chamber'), m(bob=(0, 0, 1), lean=(1, 0), root=(1, 0), lf='lteep-low'), m(bob=(0, 0, 1), lean=(1, 0), lf='lteep-low'),
   m(bob=(0, 0, 1), lean=(0, 1), lf='lteep-chamber'), m()],
  [None, None, 'strain', 'strain', None, None], LEGT, 'light', ST(2, 15, 32), 'E: +1 stamp'),
 'mtAxeKick': clip('Axe Kick', 3, 'Axe Kick: the rear leg swings straight up past the head, then the heel chops down onto the collarbone, torso folding over it.',
  [m(), p(ln='lift', lf='lead-pivot', lean=(0, 0)), p(an=band(20, 40), ln='axe-up', lf='lead-pivot', lean=(-1, -3)),
   p(an=band(20, 40), ln='axe-down', lf='lead-pivot', lean=(1, 3), root=(1, 0)), p(an=band(20, 40), ln='axe-down', lf='lead-pivot', lean=(1, 3)),
   p(ln='lift', lean=(0, 1)), m()],
  [None, None, 'strain', 'strain', 'strain', None, None], [44, 18, 12, 10], 'heavy', ST(3, 13, 10), 'E: +1 drop'),
 'mtQuestionMark': clip('Question Mark Kick', 4, 'Question Mark Kick: the rear knee chambers low as if for a body roundhouse, then the support foot pivots and the hip turns over so the shin hooks up and over to the head.',
  [m(), p(ln='lift', lf='lead-pivot'), p(an=band(-5, 190), ln='chamber', lf='lead-pivot', lean=(0, 1)), p(an=band(30, 40), ln='round-fold', lf='mt-pivot', lean=(1, -3)),
   p(an=band(40, 30), af=band(-60, 200), ln='qm-high', lf='mt-pivot', lean=(1, -6), root=(1, 0)), p(an=band(40, 30), af=band(-60, 200), ln='qm-high', lf='mt-pivot', lean=(1, -6)),
   p(an=band(10, 60), ln='round-fold', lf='lead-pivot', lean=(0, -1)), m()],
  [None, None, None, 'strain', 'strain', 'strain', None, None], [44, 18, 14, 10], 'heavy', ST(4, 14, 8), 'E: +1 on the turn-over'),
 'mtCartwheel': clip('Cartwheel Kick', 3, 'Cartwheel Kick: the fighter tips forward onto the lead hand, the rear leg wheels up behind and over the top and crashes down onto the head (whole-body onion ghost on the tip-over).',
  [m(), p(an=band(-30, -20), af=band(-20, -10), lean=(3, 8), bob=(3, 3, 3), ln='lift', lf='mt-lead-flat'),
   p(an=band(-10, -5), af=band(0, 0), lean=(4, 10), bob=(5, 5, 5), ln='axe-up', lf='mt-lead-flat'),
   p(an=band(-40, -30), af=band(-20, -20), lean=(3, 7), bob=(3, 3, 3), ln='axe-down', lf='mt-lead-flat', root=(2, 0)),
   p(an=band(-40, -30), af=band(-20, -20), lean=(3, 7), bob=(3, 3, 3), ln='axe-down', lf='mt-lead-flat'), p(ln='lift', lean=(1, 2), root=(-2, 0)), m()],
  [None, 'strain', 'strain', 'strain', 'strain', None, None], [44, 18, 12, 10], 'heavy', ST(3, 13, 12), 'E: +2 the wheel, -2 back'),
 'mtSpinHookKick': clip('Spinning Hook Kick', 5, 'Spinning Hook Kick v2 (Christopher 2026-12-08 brief, five phases): setup (held 2 frames): the lead foot steps across the centre line and pivots on its ball, heel to the opponent, the shoulders turn away with the head looking over the back shoulder, weight on the front leg and the rear heel up; spin: one frame with the back to the camera (N figure) and the kicking knee pulled tight to the chest; extension: the head has snapped round, the leg shoots straight out just wide of the head, torso leaning hard away as a counterweight; whip: a wide swing smear led by the heel as the leg hooks back across; impact (held 3 frames): the knee snaps bent and the heel hooks through the head, hands tucked at the chin; landing: the leg drops in front, both feet plant with bent knees, back into the Muay Thai guard.',
  [m(), p(an=band(-30, 215), af=band(-40, 220), ln='cross-rear', lf='mt-pivot', lean=(0, -1), root=(1, 0)), p(an=band(-30, 215), af=band(-40, 220), ln='cross-rear', lf='mt-pivot', lean=(0, -1)),
   p(an=band(-30, 215), af=band(-40, 220), ln='chamber', lf='mt-pivot', lean=(0, 0)),
   p(an=band(-30, 215), af=band(-40, 220), ln='qm-high', lf='mt-pivot', lean=(1, -7)),
   p(an=band(-30, 215), af=band(-40, 220), ln='hk-hook', lf='mt-pivot', lean=(1, -6), root=(1, 0)), p(an=band(-30, 215), af=band(-40, 220), ln='hk-hook', lf='mt-pivot', lean=(1, -6)),
   p(an=band(-30, 215), af=band(-40, 220), ln='hk-hook', lf='mt-pivot', lean=(1, -6)),
   p(bob=(3, 3, 3), ln='lift', lean=(0, 1), root=(-2, 0)), m()],
  [None, None, None, 'strain', 'strain', 'strain', 'strain', 'strain', None, None], [44, 16, 12, 10], 'heavy', ST(5, 11, 8), 'E: +1 the step across, +1 the hook, -2 the landing (net 0)'),
}
KN = dict(an=band(-75, -120), af=band(-85, -125))     # hands reach up for the neck
PL = dict(an=band(-55, -70), af=band(-65, -85))       # hands pull the head down onto the knee
def knee(ab, pose, act_kw, intent, pre=None, hb=None, st=(14, 24), dmg='heavy', rm='E: +1 into the knee'):
    fr = [m(), p(bob=(0, 0, 1), lean=(1, 3), ln='lift', **KN), pre or p(bob=(0, 0, 1), lean=(2, 1), root=(1, 0), ln='chamber', **KN),
          p(**{**dict(ln=pose, lean=(3, -1), bob=(0, 0, 0)), **PL, **act_kw}), p(**{**dict(ln=pose, lean=(3, -1), bob=(0, 0, 0)), **PL, **{k: v for k, v in act_kw.items() if k != 'root'}}),
          p(an=band(-40, 230), af=GF, bob=(0, 0, 1), lean=(1, 1), ln='lift'), m()]
    return clip(ab, 3, intent, fr, [None, 'strain', 'strain', 'strain', 'strain', None, None], hb or [44, 32, 10, 10], dmg, ST(3, *st), rm)
# knees v2 (Christopher 2026-12-08 "all the muay thai knees look too similar"): each knee gets its own body shape, entry and rhythm
CK = dict(an=band(-80, -130), af=band(-88, -135))                          # clinch: both hands locked high behind the opponent's neck
F7 = [None, 'strain', 'strain', 'strain', 'strain', None, None]
CLIPS.update({
 'mtDiagonalKnee': clip('Diagonal Knee', 3, 'Diagonal Knee v2: a long step in (onion ghost), the lead hand shoves the opponent\'s shoulder at arm\'s length while the rear knee spears up and in on the diagonal, the whole body hunched forward over it.',
  [m(), p(lean=(2, 4), root=(2, 0), bob=(2, 2, 2), ln='cross-rear', lf='im-step-lead'), p(af=band(-85, -95), lean=(2, 5), bob=(0, 0, 1), ln='chamber', lf='mt-pivot'),
   p(af=band(-85, -88), an=band(-40, 220), lean=(3, 6), ln='knee-diag', lf='mt-pivot'), p(af=band(-85, -88), an=band(-40, 220), lean=(3, 6), ln='knee-diag', lf='mt-pivot'), p(lean=(1, 2), ln='lift', root=(-2, 0)), m()],
  F7, [44, 32, 10, 10], 'heavy', ST(3, 14, 24), 'E: +2 the step in, -2 back'),
 'mtHorizontalKnee': clip('Horizontal Knee', 3, 'Horizontal Knee v2: the lead hand pins the opponent\'s shoulder, the torso tips well back and away, the rear arm swings back for balance and the hip turns over so the knee sweeps round level into the side of the body.',
  [m(), p(af=band(-80, -100), lean=(0, 0), ln='lift', lf='lead-pivot'), p(af=band(-80, -100), an=band(20, 60), lean=(-1, -3), ln='round-fold', lf='mt-pivot'),
   p(af=band(-82, -96), an=band(40, 40), lean=(-1, -6), ln='knee-hz', lf='mt-pivot'), p(af=band(-82, -96), an=band(40, 40), lean=(-1, -6), ln='knee-hz', lf='mt-pivot'), p(lean=(0, 0), ln='lift'), m()],
  F7, [44, 34, 10, 10], 'heavy', ST(3, 12, 25), 'in place'),
 'mtCurvedKnee': clip('Curved Knee', 3, 'Curved Knee v2: from a two-hand neck clinch the fighter arches its back, the knee swinging wide out to the side and curving in to the ribs as the lead foot pivots, hips thrust forward.',
  [m(), p(lean=(1, 3), **CK), p(lean=(1, 0), ln='round-fold', lf='lead-pivot', **CK),
   p(lean=(3, -4), ln='knee-curve', lf='mt-pivot', root=(1, 0), **CK), p(lean=(3, -4), ln='knee-curve', lf='mt-pivot', **CK), p(lean=(1, 2), ln='lift', root=(-1, 0), **CK), m()],
  F7, [44, 32, 10, 10], 'heavy', ST(3, 14, 24), 'E: +1 the hip thrust, -1 back'),
 'mtClinchSideKnee': clip('Clinch Side Knees', 2, 'Clinch Side Knees v2: two quick short knees (one-two rhythm) from a tight neck clinch, head tucked against the opponent\'s, no step; hits on frames 2 and 5.',
  [m(), p(lean=(2, 4), **CK), p(lean=(2, 4), ln='knee-side', **CK), p(lean=(2, 4), ln='knee-side', **CK), p(lean=(2, 4), ln='lift', **CK),
   p(lean=(2, 4), ln='knee-side', **CK), p(lean=(2, 4), ln='knee-side', **CK), p(lean=(1, 3), **CK), m()],
  [None, None, 'strain', 'strain', None, 'strain', 'strain', None, None], [44, 36, 10, 10], 'light',
  {2: [('star6', 'head', 12, 27)], 3: [('star3', 'head', 13, 26)], 5: [('star6', 'head', 12, 27)], 6: [('star3', 'head', 13, 26)]}, 'in place'),
 'mtTiKhaoTrong': clip('Ti Khao Trong', 3, 'Ti Khao Trong v2 (straight knee): the hands drag the head down, the torso leans far back and the hips drive straight through, the knee going up the middle to the sternum on tiptoe.',
  [m(), p(lean=(1, 3), **KN), p(lean=(1, 0), ln='chamber', lf='mt-pivot', **KN),
   p(lean=(3, -6), root=(1, 0), ln='knee-high', lf='mt-pivot', **PL), p(lean=(3, -6), ln='knee-high', lf='mt-pivot', **PL), p(lean=(1, 1), ln='lift', root=(-1, 0)), m()],
  F7, [44, 28, 10, 10], 'heavy', ST(3, 14, 20), 'E: +1 the hip drive, -1 back'),
})
CLIPS['mtFlyingKnee'] = clip('Flying Knee (Khao Loi)', 3, 'Flying Knee (Khao Loi): a step and a jump off the lead foot, the rear knee driven up to the chin in the air, trailing leg tucked, lands and resets (whole-body onion ghost on the rise).',
  [m(), p(bob=(2, 2, 2), lean=(1, 3), ln='lift', **KN), p(bob=(0, 0, 0), lean=(2, 1), root=(1, -7), ln='chamber', lf='fk-tuck', **KN),
   p(bob=(0, 0, 0), lean=(3, -2), root=(1, -4), ln='knee-high', lf='fk-tuck', **PL), p(bob=(0, 0, 0), lean=(3, -2), ln='knee-high', lf='fk-tuck', **PL),
   p(bob=(2, 2, 2), lean=(1, 2), ln='lift', root=(-1, 11)), m(root=(-1, 0))],
  [None, 'strain', 'strain', 'strain', 'strain', None, None], [44, 22, 10, 10], 'heavy', ST(3, 13, 10), 'E: +1 +1 the jump, -1 -1 back; dy -7 -4 up (knee) / -7 -3 (elbow): the whole body, head included, rises about 0.4 m (Christopher 2026-12-08), back down on landing')
def elbow(ab, wind, hit, intent, near=True, lean=(1, 3), legs=None, spin=False, hb=HEAD, dmg='heavy'):
    k = 'an' if near else 'af'; lg = legs or dict(ln='cross-rear', lf='cross-lead')
    fr = [m(), p(**{k: wind}, lean=(1, 2)), p(**{k: wind}, lean=(0, 0), **lg) if spin else p(**{k: wind}, lean=(1, 2), **lg),
          p(**{k: hit}, bob=(2, 2, 2), lean=lean, root=(1, 0), **lg), p(**{k: hit}, bob=(2, 2, 2), lean=lean, **lg), p(**{k: RN if near else RF}, lean=(0, 3)), m()]
    return clip(ab, 3, intent, fr, [None, 'strain', 'strain', 'strain', 'strain', None, None], hb, dmg, SH(3, 'hand' if near else 'farhand', 1, -1), 'E: +1 into the elbow')
CLIPS.update({
 'mtSokNgad': elbow('Uppercut Elbow (Sok Ngad)', band(-10, 200), band(-160, 35), 'Uppercut Elbow (Sok Ngad): the rear elbow rises straight up the middle under the chin, forearm folded to the face.', lean=(1, 2)),
 'mtSokPung': elbow('Forward Elbow (Sok Pung)', band(-60, 200), band(-88, 165), 'Forward Elbow (Sok Pung): the rear elbow point spears straight forward at the face, forearm upright.', lean=(2, 5)),
 'mtSokTong': elbow('Downward Elbow (Sok Tong)', band(-170, 60), band(-85, 140), 'Downward Elbow (Sok Tong): the rear elbow lifts high over the head and chops straight down onto the brow, body folding over it.', lean=(2, 7)),
 'mtSokFan': elbow('Slashing Elbow (Sok Fan)', band(-145, 50), band(-112, 95), 'Slashing Elbow (Sok Fan): the rear elbow slashes down on the diagonal across the brow from above the shoulder.', lean=(1, 4)),
 'mtSpinElbow': elbow('Spinning Elbow', band(10, 190), band(-100, 95), 'Spinning Elbow: the fighter spins its back to the target (turned-away frame, onion ghost) and the rear elbow swings round level into the jaw.', spin=True, lean=(1, 4)),
 'mtStraightSpinElbow': elbow('Straight Spinning Elbow', band(10, 190), band(-92, 150), 'Straight Spinning Elbow: the spin (turned-away frame, onion ghost) ends with the elbow point driven straight back into the face.', spin=True, lean=(2, 5)),
 'mtSokGlabFan': elbow('Reverse Elbow (Sok Glab Fan)', band(-30, 210), band(-150, 40), 'Reverse Elbow (Sok Glab Fan): the hips turn back the other way and the lead elbow swings up and back into the chin.', near=False, lean=(0, -2), legs=dict(ln='mt-rear', lf='mt-pivot')),
})
CLIPS['mtJumpingElbow'] = clip('Jumping Elbow', 3, 'Jumping Elbow: a step and a jump, the rear elbow raised over the head, then chopped down onto the crown at the top of the jump; lands and resets (whole-body onion ghost on the rise).',
  [m(), p(bob=(2, 2, 2), lean=(1, 3), an=band(-60, 200)), p(bob=(0, 0, 0), lean=(1, 1), root=(1, -7), an=band(-170, 60), ln='chamber', lf='fk-tuck'),
   p(bob=(0, 0, 0), lean=(2, 7), root=(1, -3), an=band(-85, 140), ln='chamber', lf='fk-tuck'), p(bob=(0, 0, 0), lean=(2, 7), an=band(-85, 140), ln='chamber', lf='fk-tuck'),
   p(bob=(2, 2, 2), lean=(1, 3), an=RN, root=(-1, 10)), m(root=(-1, 0))],
  [None, 'strain', 'strain', 'strain', 'strain', None, None], [42, 18, 12, 8], 'heavy', SH(3, 'hand', 1, -1), 'E: +1 +1 the jump, -1 -1 back; dy -7 -4 up (knee) / -7 -3 (elbow): the whole body, head included, rises about 0.4 m (Christopher 2026-12-08), back down on landing')
# v3 (Christopher 2026-12-08 9:32-9:35 ET rule set: what does it look like, how to animate it side-on, timing, which fx
# complement it without losing fidelity; breakdowns in /mnt/project-files/balance-sheet/muay-thai-breakdowns-v3.md)
def _set(st, ks, **kw):
    c_ = list(CLIPS[st]); fr_ = c_[3]
    for k_ in ks: fr_[k_] = dict(fr_[k_], **kw)
def _hold(st, k, faces_k=None):   # repeat frame k (held anticipation); impact index and star frames shift by 1
    c_ = list(CLIPS[st]); c_[3] = c_[3][:k + 1] + [dict(c_[3][k])] + c_[3][k + 1:]; c_[4] = c_[4][:k + 1] + [c_[4][k]] + c_[4][k + 1:]
    if c_[1] > k: c_[1] += 1
    o = dict(c_[6]); o['anchored'] = {(f + 1 if f > k else f): v for f, v in o['anchored'].items()}; o['extra'] = B.tgt(c_[0], c_[1]); c_[6] = o; CLIPS[st] = tuple(c_)
_a = CLIPS['mtShortHook'][1]; _set('mtShortHook', [_a, _a + 1], lf='mt-pivot')
_set('mtRearTeep', [2, 3], an=band(30, 40), af=band(-55, 215))          # rear arm swings down and back for balance, lead hand guards the face
_set('mtLegTeep', [2, 3], af=band(-80, -100))                           # lead hand reaches out to measure the distance
_hold('mtAxeKick', 2)                                                   # the leg hangs at the top of the pendulum before the drop
_hold('mtQuestionMark', 2)                                              # the low-kick feint is held so the opponent (and viewer) reads it
SB = dict(ln='mt-rear', lf='im-step-lead')
def _spin_elbow(ab, hit, intent):
    return clip(ab, 4, intent,
     [m(), p(an=band(-75, 150), lean=(2, 4), root=(1, 0), **SB), p(an=band(-75, 150), lean=(2, 4), **SB),
      p(an=band(-15, 195), af=band(-20, 205), lean=(0, 1), ln='cross-rear', lf='im-step-lead'),
      p(an=hit, af=band(-40, 215), bob=(2, 2, 2), lean=(1, 4), root=(1, 0), **B.DRIVE), p(an=hit, af=band(-40, 215), bob=(2, 2, 2), lean=(1, 4), **B.DRIVE),
      p(an=hit, af=band(-40, 215), bob=(2, 2, 2), lean=(1, 4), **B.DRIVE), p(an=RN, lean=(0, 2), root=(-2, 0)), m()],
     [None, 'squint', 'squint', 'strain', 'strain', 'strain', 'strain', None, None], HEAD, 'heavy', {4: [('star6', 'hand', 1, -1)], 5: [('star3', 'hand', 2, -2)]}, 'E: +1 the step across, +1 the strike, -2 back')
CLIPS.update({
 'mtSokNgad': clip('Uppercut Elbow (Sok Ngad)', 3, 'Uppercut Elbow (Sok Ngad) v3: the knees dip and the rear hand drops (held 2 frames), then the legs drive the body up and the rear elbow rises vertically up the centre line under the chin, forearm folded against the face; held, then back to the guard.',
  [m(), p(an=band(-10, 200), bob=(3, 3, 3), lean=(1, 3), ln='cross-rear', lf='cross-lead'), p(an=band(-10, 200), bob=(3, 3, 3), lean=(1, 3), ln='cross-rear', lf='cross-lead'),
   p(an=band(-160, 35), bob=(0, 0, 0), lean=(1, 1), root=(1, 0), ln='cross-rear', lf='cross-lead'), p(an=band(-160, 35), bob=(0, 0, 0), lean=(1, 1), ln='cross-rear', lf='cross-lead'), p(an=RN, lean=(0, 2)), m()],
  [None, 'squint', 'squint', 'strain', 'strain', None, None], [42, 18, 12, 10], 'heavy', SH(3, 'hand', 0, -2), 'E: +1 on the rise'),
 'mtSokPung': clip('Forward Elbow (Sok Pung)', 2, 'Forward Elbow (Sok Pung) v3: a step in with the lead foot, the rear elbow raised level and driven straight forward point-first like a jab, forearm upright beside the face, body leaning into it; held, step back.',
  [m(), p(an=band(-60, 200), lean=(1, 3), root=(1, 0), ln='cross-rear', lf='im-step-lead'), p(an=band(-88, 165), lean=(2, 6), root=(2, 0), ln='cross-rear', lf='im-step-lead'),
   p(an=band(-88, 165), lean=(2, 6), ln='cross-rear', lf='im-step-lead'), p(an=RN, lean=(0, 2), root=(-3, 0)), m()],
  [None, 'squint', 'strain', 'strain', None, None], HEAD, 'heavy', SH(2, 'hand', 0, -1), 'E: +1 +2 the step in, -3 back'),
 'mtSokTong': clip('Downward Elbow (Sok Tong)', 3, 'Downward Elbow (Sok Tong) v3: up on the toes, the rear elbow lifted straight up beside the head, hand behind the neck (held 2 frames), then the knees drop and the elbow chops vertically down onto the brow, body folding over it; held, then up into the guard.',
  [m(), p(an=band(-170, 60), bob=(0, 0, 0), lean=(0, -1), ln='cross-rear', lf='mt-pivot'), p(an=band(-170, 60), bob=(0, 0, 0), lean=(0, -1), ln='cross-rear', lf='mt-pivot'),
   p(an=band(-85, 140), bob=(4, 4, 4), lean=(2, 7), root=(1, 0), ln='cross-rear', lf='cross-lead'), p(an=band(-85, 140), bob=(4, 4, 4), lean=(2, 7), ln='cross-rear', lf='cross-lead'), p(an=RN, lean=(0, 3), bob=(2, 2, 2)), m()],
  [None, 'squint', 'squint', 'strain', 'strain', None, None], [42, 22, 12, 10], 'heavy', SH(3, 'hand', 0, 1), 'E: +1 on the drop'),
 'mtSokFan': clip('Slashing Elbow (Sok Fan)', 3, 'Slashing Elbow (Sok Fan) v3: the rear elbow is raised high and outside above the shoulder while the hips load back, then it slashes down on the diagonal across the brow as the rear foot pivots and the torso turns over; held, back to the guard.',
  [m(), p(an=band(-145, 50), lean=(0, 1), ln='mt-rear'), p(an=band(-145, 50), lean=(0, 1), ln='mt-rear'),
   p(an=band(-112, 95), bob=(2, 2, 2), lean=(1, 4), root=(1, 0), ln='cross-rear', lf='cross-lead'), p(an=band(-112, 95), bob=(2, 2, 2), lean=(1, 4), ln='cross-rear', lf='cross-lead'), p(an=RN, lean=(0, 3)), m()],
  [None, 'squint', 'squint', 'strain', 'strain', None, None], HEAD, 'heavy', SH(3, 'hand', 1, 0), 'E: +1 on the slash'),
 'mtSpinElbow': _spin_elbow('Spinning Elbow', band(-100, 95), 'Spinning Elbow v3: as the Spinning Backfist: lead step across with the rear arm coiled across the chest (held 2 frames), one frame back to the camera, elbows tucked, the head snaps round, swing smear, and the rear elbow lands level across the jaw (held 3 frames), lead hand tucked at the chin; step back into the guard.'),
 'mtStraightSpinElbow': _spin_elbow('Straight Spinning Elbow', band(-92, 150), 'Straight Spinning Elbow v3: the same spin entry (held setup, one back-to-camera frame), but the rear elbow is driven straight back point-first through the face (thrust streak, not a swing), held 3 frames; step back into the guard.'),
})
# awayFrames: the figure faces away from the target on these frames (astro.away)
for s_, fr_ in {}.items():
    c_ = list(CLIPS[s_]); c_[6] = dict(c_[6], awayFrames=fr_, extra=dict(c_[6]['extra'], awayFrames={'rule': 'spin: on these frames the fighter has its back to the target (E row holds the W-facing figure; fx untouched)', 'frames': fr_})); CLIPS[s_] = tuple(c_)

SMEAR = {'mtShortHook': ('far', 1), 'mtLongHook': ('near', 1), 'mtOverhand': ('near', 1), 'mtSpinBackfist': ('near', 1),
         'mtRearTeep': ('leg-near', 0), 'mtLegTeep': ('leg-far', 0), 'mtAxeKick': ('leg-near', 1), 'mtQuestionMark': ('leg-near', 1), 'mtCartwheel': ('leg-near', 1), 'mtSpinHookKick': ('leg-near', 1),
         'mtDiagonalKnee': ('leg-near', 0), 'mtHorizontalKnee': ('leg-near', 1), 'mtCurvedKnee': ('leg-near', 1), 'mtClinchSideKnee': ('leg-near', 0), 'mtTiKhaoTrong': ('leg-near', 0), 'mtFlyingKnee': ('leg-near', 0),
         'mtSokNgad': ('near', 1), 'mtSokPung': ('near', 0), 'mtSokTong': ('near', 1), 'mtSokFan': ('near', 1), 'mtSpinElbow': ('near', 1), 'mtStraightSpinElbow': ('near', 0), 'mtSokGlabFan': ('far', 1), 'mtJumpingElbow': ('near', 1)}
ONION = {'mtSpinBackfist': [3], 'mtSpinHookKick': [3], 'mtSpinElbow': [3], 'mtStraightSpinElbow': [3], 'mtCartwheel': [2], 'mtFlyingKnee': [2], 'mtJumpingElbow': [2], 'mtDiagonalKnee': [1]}
STAT = 'CANDIDATE 2026-12-08 v3 (breakdown-first rule set)'; _STAT1 = 'v1 (balance sheet Muay Thai; from and back to the MT guard; limb-synced smear before impact, whole-body onion on spins/jumps; E/W; W mirrors E; S/N after approval)'
APPROVED = {}
CLIPS.pop('mtCartwheel')   # v1 render broke the figure on the tip-over (the rig cannot invert the body); stays on whirlwindKick for now
# back-to-camera turn frames (Spinning Backfist v2): the N figure is rendered through the frontal (S/N) path ('front'
# record) and astro.face_front copies the N row (not S) onto every row on those frames
BACK = {'mtSpinBackfist': [3], 'mtSpinHookKick': [3], 'mtSpinElbow': [3], 'mtStraightSpinElbow': [3]}
for s_, fr_ in BACK.items():
    c_ = list(CLIPS[s_]); c_[6] = dict(c_[6], front={k: {} for k in fr_}); CLIPS[s_] = tuple(c_)
_ff = astro.face_front
def _face(state, frames):
    if state not in BACK: return _ff(state, frames)
    from PIL import Image
    d = astro.D + state + '/'; dirs = astro.load(astro.D + state + '.json')['directions']; rn = dirs.index('N')
    for n in sorted(os.listdir(d)):
        if not n.endswith('.png') or n == 'fx.png': continue
        im = Image.open(d + n).convert('RGBA')
        if im.height < 64 * len(dirs): continue
        for k in frames:
            cell = im.crop((k * 64, rn * 64, k * 64 + 64, rn * 64 + 64))
            for r in range(len(dirs)):
                if r != rn: im.paste(cell, (k * 64, r * 64))
        im.save(d + n)
    print(state, 'N (back to camera) frames on every row', frames)
astro.face_front = _face
astro.CLIPS.update(CLIPS)
astro.APPROVED.update({k: APPROVED.get(k, STAT) for k in CLIPS})
FAMILIES = {'punches': ['mtShortHook', 'mtLongHook', 'mtOverhand', 'mtSpinBackfist'],
            'kicks': ['mtRearTeep', 'mtLegTeep', 'mtAxeKick', 'mtQuestionMark', 'mtSpinHookKick'],
            'knees': ['mtDiagonalKnee', 'mtHorizontalKnee', 'mtCurvedKnee', 'mtClinchSideKnee', 'mtTiKhaoTrong', 'mtFlyingKnee'],
            'elbows': ['mtSokNgad', 'mtSokPung', 'mtSokTong', 'mtSokFan', 'mtSpinElbow', 'mtStraightSpinElbow', 'mtSokGlabFan', 'mtJumpingElbow']}

if __name__ == '__main__':
    a = sys.argv[1:]
    if '--fx' in a: astro.fx(a[a.index('--fx') + 1]); sys.exit()
    for st in (a or CLIPS): astro.spec(st)
