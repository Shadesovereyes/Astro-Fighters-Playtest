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
        kleg('hk-heel', (34, 40), (43, 30), (51, 27), 'blade'),          # spinning hook kick: heel raked across at head height
        kleg('knee-diag', (35, 40), (45, 35), (39, 45), 'toe30k'),      # knee driven up and in on the diagonal
        kleg('knee-hz', (35, 40), (45, 38), (37, 38), 'toe30k'),     # knee swung round level, shin flat behind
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
 'mtSpinBackfist': clip('Spinning Backfist', 3, 'Spinning Backfist: lead foot steps across, the fighter spins its back to the target (one turned-away frame, whole-body onion ghost) and whips the rear arm round straight, back of the fist to the temple; holds and resets.',
  [m(), p(an=band(-10, 200), lean=(1, 1), ln='cross-rear', lf='cross-lead'), p(an=band(10, 190), af=GF, lean=(0, 0), ln='cross-rear', lf='cross-lead'),
   p(an=band(-96, -96), lean=(1, 4), root=(1, 0), ln='cross-rear', lf='cross-lead'), p(an=band(-96, -96), lean=(1, 4), ln='cross-rear', lf='cross-lead'), p(an=RN), m()],
  [None, 'strain', 'strain', 'strain', 'strain', None, None], HEAD, 'heavy', SH(3, 'hand'), 'E: +1 on the whip', ),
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
 'mtSpinHookKick': clip('Spinning Hook Kick', 3, 'Spinning Hook Kick: the fighter spins its back to the target (turned-away frame, onion ghost), the rear leg rises and the heel rakes across the head.',
  [m(), p(ln='cross-rear', lf='cross-lead', lean=(1, 1)), p(ln='chamber', lf='lead-pivot', lean=(0, -1)),
   p(an=band(40, 30), ln='hk-heel', lf='mt-pivot', lean=(1, -5), root=(1, 0)), p(an=band(40, 30), ln='hk-heel', lf='mt-pivot', lean=(1, -5)),
   p(ln='round-fold', lf='lead-pivot', lean=(0, -1)), m()],
  [None, None, 'strain', 'strain', 'strain', None, None], [44, 18, 14, 10], 'heavy', ST(3, 14, 10), 'E: +1 on the rake'),
}
KN = dict(an=band(-75, -120), af=band(-85, -125))     # hands reach up for the neck
PL = dict(an=band(-55, -70), af=band(-65, -85))       # hands pull the head down onto the knee
def knee(ab, pose, act_kw, intent, pre=None, hb=None, st=(14, 24), dmg='heavy', rm='E: +1 into the knee'):
    fr = [m(), p(bob=(0, 0, 1), lean=(1, 3), ln='lift', **KN), pre or p(bob=(0, 0, 1), lean=(2, 1), root=(1, 0), ln='chamber', **KN),
          p(**{**dict(ln=pose, lean=(3, -1), bob=(0, 0, 0)), **PL, **act_kw}), p(**{**dict(ln=pose, lean=(3, -1), bob=(0, 0, 0)), **PL, **{k: v for k, v in act_kw.items() if k != 'root'}}),
          p(an=band(-40, 230), af=GF, bob=(0, 0, 1), lean=(1, 1), ln='lift'), m()]
    return clip(ab, 3, intent, fr, [None, 'strain', 'strain', 'strain', 'strain', None, None], hb or [44, 32, 10, 10], dmg, ST(3, *st), rm)
CLIPS.update({
 'mtDiagonalKnee': knee('Diagonal Knee', 'knee-diag', dict(root=(1, 0), lf='mt-pivot'), 'Diagonal Knee: step in, the rear knee drives up and in on the diagonal to the ribs, hip turned over on the pivoting lead foot.'),
 'mtHorizontalKnee': knee('Horizontal Knee', 'knee-hz', dict(lean=(2, -3), lf='mt-pivot'), 'Horizontal Knee: the hip turns over and the knee swings round level, shin flat behind, into the side of the body.', st=(13, 25)),
 'mtCurvedKnee': knee('Curved Knee', 'knee-curve', dict(lean=(3, 1), lf='mt-pivot', root=(1, 0)), 'Curved Knee: the knee swings out and arcs in from the outside to the ribs as the lead foot pivots.', pre=p(bob=(0, 0, 1), lean=(1, -1), ln='round-fold', lf='lead-pivot', **KN)),
 'mtClinchSideKnee': knee('Clinch Side Knees', 'knee-side', dict(an=band(-80, -130), af=band(-88, -135), lean=(2, 2)), 'Clinch Side Knees: both hands locked high behind the neck, a short knee to the side of the thigh and ribs.', st=(12, 24), dmg='light', rm='in place'),
 'mtTiKhaoTrong': knee('Ti Khao Trong', 'knee-high', dict(root=(1, 0), lean=(3, -2)), 'Ti Khao Trong (straight knee): hips thrust straight through, the knee driven up the middle to the sternum while the hands pull the head down.', st=(14, 21)),
})
CLIPS['mtFlyingKnee'] = clip('Flying Knee (Khao Loi)', 3, 'Flying Knee (Khao Loi): a step and a jump off the lead foot, the rear knee driven up to the chin in the air, trailing leg tucked, lands and resets (whole-body onion ghost on the rise).',
  [m(), p(bob=(2, 2, 2), lean=(1, 3), ln='lift', **KN), p(bob=(0, 0, 0), lean=(2, 1), root=(1, -4), ln='chamber', lf='fk-tuck', **KN),
   p(bob=(0, 0, 0), lean=(3, -2), root=(1, -2), ln='knee-high', lf='fk-tuck', **PL), p(bob=(0, 0, 0), lean=(3, -2), ln='knee-high', lf='fk-tuck', **PL),
   p(bob=(2, 2, 2), lean=(1, 2), ln='lift', root=(-1, 6)), m(root=(-1, 0))],
  [None, 'strain', 'strain', 'strain', 'strain', None, None], [44, 22, 10, 10], 'heavy', ST(3, 13, 10), 'E: +1 +1 the jump, -1 -1 back; dy -4 -2 up (knee) / -4 -1 (elbow), back down on landing')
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
  [m(), p(bob=(2, 2, 2), lean=(1, 3), an=band(-60, 200)), p(bob=(0, 0, 0), lean=(1, 1), root=(1, -4), an=band(-170, 60), ln='chamber', lf='fk-tuck'),
   p(bob=(0, 0, 0), lean=(2, 7), root=(1, -1), an=band(-85, 140), ln='chamber', lf='fk-tuck'), p(bob=(0, 0, 0), lean=(2, 7), an=band(-85, 140), ln='chamber', lf='fk-tuck'),
   p(bob=(2, 2, 2), lean=(1, 3), an=RN, root=(-1, 5)), m(root=(-1, 0))],
  [None, 'strain', 'strain', 'strain', 'strain', None, None], [42, 18, 12, 8], 'heavy', SH(3, 'hand', 1, -1), 'E: +1 +1 the jump, -1 -1 back; dy -4 -2 up (knee) / -4 -1 (elbow), back down on landing')
# awayFrames: the figure faces away from the target on these frames (astro.away)
for s_, fr_ in {'mtSpinBackfist': [2], 'mtSpinHookKick': [2], 'mtSpinElbow': [2], 'mtStraightSpinElbow': [2]}.items():
    c_ = list(CLIPS[s_]); c_[6] = dict(c_[6], awayFrames=fr_, extra=dict(c_[6]['extra'], awayFrames={'rule': 'spin: on these frames the fighter has its back to the target (E row holds the W-facing figure; fx untouched)', 'frames': fr_})); CLIPS[s_] = tuple(c_)

SMEAR = {'mtShortHook': ('far', 1), 'mtLongHook': ('near', 1), 'mtOverhand': ('near', 1), 'mtSpinBackfist': ('near', 1),
         'mtRearTeep': ('leg-near', 0), 'mtLegTeep': ('leg-far', 0), 'mtAxeKick': ('leg-near', 1), 'mtQuestionMark': ('leg-near', 1), 'mtCartwheel': ('leg-near', 1), 'mtSpinHookKick': ('leg-near', 1),
         'mtDiagonalKnee': ('leg-near', 0), 'mtHorizontalKnee': ('leg-near', 1), 'mtCurvedKnee': ('leg-near', 1), 'mtClinchSideKnee': ('leg-near', 0), 'mtTiKhaoTrong': ('leg-near', 0), 'mtFlyingKnee': ('leg-near', 0),
         'mtSokNgad': ('near', 1), 'mtSokPung': ('near', 0), 'mtSokTong': ('near', 1), 'mtSokFan': ('near', 1), 'mtSpinElbow': ('near', 1), 'mtStraightSpinElbow': ('near', 0), 'mtSokGlabFan': ('far', 1), 'mtJumpingElbow': ('near', 1)}
ONION = {'mtSpinBackfist': [2], 'mtSpinHookKick': [2], 'mtSpinElbow': [2], 'mtStraightSpinElbow': [2], 'mtCartwheel': [2], 'mtFlyingKnee': [2], 'mtJumpingElbow': [2], 'mtDiagonalKnee': [2]}
STAT = 'CANDIDATE 2026-12-08 v1 (balance sheet Muay Thai; from and back to the MT guard; limb-synced smear before impact, whole-body onion on spins/jumps; E/W; W mirrors E; S/N after approval)'
APPROVED = {}
CLIPS.pop('mtCartwheel')   # v1 render broke the figure on the tip-over (the rig cannot invert the body); stays on whirlwindKick for now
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
