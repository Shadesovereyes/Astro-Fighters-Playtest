"""Balance sheet v1 General (untrained) strikes (Geoffrey's sheet 2026-12-06; thread "Animate balance sheet moves (part 2)",
2026-12-08). Built from the per-move breakdowns in /mnt/project-files/balance-sheet/general-breakdowns-v1.md (Christopher's
breakdown-first rule set). Same builder as boxing_sheet.py / mt_sheet.py; every clip starts and ends in the plain guard idle.
Deliberately sloppy: hands drop, chin lifts, weight overcommits. Soccer Kick and Stomp target a downed fighter.
Bite / Tackle / Grab / Headlock / Scramble Up go with the grappling pairs.
Run: MOD=gen_sheet bash tools/sheet_pipeline.sh <state>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import boxing_sheet as B
import mt_sheet   # registers the shared kick poses (lift, chamber, cross-*)
import astro, universal as U
from universal import band, g, kleg, leg

for p_ in [kleg('gen-soccer', (32, 41), (39, 46), (46, 52), 'pointDR'),      # soccer kick: shin swung down-forward, instep at ground level
           leg('gen-stomp', (34, 42), (40, 46), 42, 52, 'flat'),
           leg('gen-plant', (31, 42), (31, 50), 32),                       # soccer kick support leg: straight under the buttock so the hip stays filled            # stomp: heel planted on the downed body
           kleg('gen-stomp-chamber', (34, 40), (41, 35), (40, 45), 'toe30k')]:   # stomp chamber: knee high, foot hanging under it
    if not any(q['name'] == p_['name'] for q in U.POSES): U.POSES.append(p_)

RN, RF, clip, S = B.RN, B.RF, B.clip, B.S
DRIVE, STEP = B.DRIVE, B.STEP
LOWN, LOWF = band(-12, -70), band(-18, -80)          # untrained hands hanging low in front of the belly
FLAIL = band(55, 95)                                   # off arm thrown out behind for balance
PALM_N, PALM_F = band(-90, -90, fistKind='palm'), band(-88, -88, fistKind='palm')
def ST(k, dx, dy): return {k: [('star6', 'head', dx, dy)], k + 1: [('star3', 'head', dx + 1, dy - 1)]}
def DUST(k, dx, dy): return {k: [('star3', 'head', dx, dy)]}

CLIPS = {
 'genWildSwing': clip('Wild Swing', 4,
  'Wild Swing (General, untrained haymaker): the hands drop out of the guard and the rear arm is hauled far back, fist behind the head, torso twisted back (held 2); a stumbling lurch in with the chin up (whole-body ghost); the rear fist arrives in a wide flat arc at head height, arm nearly straight, torso pitched past the lead foot, lead arm flung out behind (held 2); the weight carries on into a stumble and the fighter stands back up into the guard.',
  [g(), g(an=band(80, 160), af=LOWF, lean=(0, -4), bob=(1, 1, 1)), g(an=band(80, 160), af=LOWF, lean=(0, -4), bob=(1, 1, 1)),
   g(an=band(-65, -150), af=band(10, 40), lean=(2, 5), bob=(2, 2, 2), root=(1, 0), **STEP),
   g(an=band(-95, -80), af=FLAIL, lean=(3, 9), bob=(2, 2, 2), root=(2, 0), **STEP), g(an=band(-95, -80), af=FLAIL, lean=(3, 9), bob=(2, 2, 2), **STEP),
   g(an=band(-40, -20), af=band(20, 60), lean=(2, 6), bob=(3, 3, 3), root=(1, 0), **STEP), g(an=RN, af=RF, lean=(0, 3), root=(-2, 0)), g(root=(-2, 0))],
  [None, 'squint', 'squint', 'strain', 'strain', 'strain', 'squint', None, None], B.HEAD, 'heavy', S(4, 'hand', 3, -1), 'E: +1 the lurch, +2 into the punch, +1 the stumble, -2 -2 back (net 0)'),
 'genPushPunch': clip('Push Punch', 2,
  'Push Punch (General): the rear hand draws back to the hip, lead hand left low; the lead foot steps and the rear arm drives straight out at chin height with the shoulders leaning in; it lands and stays locked out while the body keeps travelling a pixel (the push, held 2), rear heel up; step back into the guard.',
  [g(), g(an=band(20, -40), af=LOWF, lean=(0, 2)), g(an=band(-90, -90), af=LOWF, lean=(2, 6), bob=(1, 1, 1), root=(2, 0), **DRIVE),
   g(an=band(-90, -90), af=LOWF, lean=(2, 7), bob=(1, 1, 1), root=(1, 0), **DRIVE), g(an=RN, af=RF, lean=(0, 3), root=(-2, 0)), g(root=(-1, 0))],
  [None, None, 'strain', 'strain', None, None], B.HEAD, 'light', S(2, 'hand', 3, -1), 'E: +2 the step, +1 the push, -2 -1 back (net 0)'),
 'genFlurry': clip('Flurry', 2,
  'Flurry (General): the shoulders round forward and both fists come up to the chest, head ducked; three short bent-arm punches in rhythm, rear, lead, rear, each only partway out while the other hand pulls back to the chest (white tick at each fist); the last one held 2; the fighter straightens into the guard.',
  [g(), g(an=band(-40, -120), af=band(-45, -125), lean=(2, 6), bob=(2, 2, 2)),
   g(an=band(-82, -100), af=band(-35, -130), lean=(2, 7), bob=(2, 2, 2), root=(1, 0)),
   g(an=band(-35, -130), af=band(-82, -100), lean=(2, 7), bob=(2, 2, 2)),
   g(an=band(-84, -96), af=band(-35, -130), lean=(2, 7), bob=(2, 2, 2), root=(1, 0)), g(an=band(-84, -96), af=band(-35, -130), lean=(2, 7), bob=(2, 2, 2)),
   g(an=RN, af=RF, lean=(0, 3), root=(-2, 0)), g()],
  [None, 'squint', 'strain', 'strain', 'strain', 'strain', None, None], B.BODY, 'light',
  {3: [('star3', 'farhand', 2, -1)], **S(4, 'hand', 2, -1)}, 'E: +1 +1 creeping in, -2 back (net 0)'),
 'genShove': clip('Shove', 2,
  'Shove (General, no damage, push 2): both hands come up to the chest, elbows bent, palms forward; a step in and both arms extend together at chest height, palms flat, rear leg driving and the body leaning in; held 2 with the arms locked out (a small white palm burst); back into the guard.',
  [g(), g(an=band(-30, -100, fistKind='palm'), af=band(-35, -105, fistKind='palm'), lean=(0, 2)),
   g(an=PALM_N, af=PALM_F, lean=(2, 6), root=(2, 0), **DRIVE), g(an=PALM_N, af=PALM_F, lean=(2, 6), **DRIVE),
   g(an=RN, af=RF, lean=(0, 3), root=(-2, 0)), g()],
  [None, None, 'strain', 'strain', None, None], B.BODY, 'light', {2: [('star3', 'hand', 2, 0)], 3: [('star3', 'hand', 3, 0)]}, 'E: +2 the step, -2 back (net 0)'),
 'genSoccerKick': clip('Soccer Kick', 3,
  'Soccer Kick (General, on a downed opponent): a step in plants the lead foot beside the target; the rear leg swings back from the hip, knee bent, foot high behind, arms spread one forward one back, torso leaning forward (held 2); the leg whips forward and down and the instep lands at ground level in the body, torso leaning back as a counterweight, arms out (held 2, dust puff); the leg drops and the fighter steps back into the guard.',
  [g(), g(ln='sr-kick-back', lf='gen-plant', an=band(-70, -100), af=band(45, 70), lean=(1, 4), root=(6, 0)),
   g(ln='sr-kick-back', lf='gen-plant', an=band(-70, -100), af=band(45, 70), lean=(1, 4)),
   g(ln='gen-soccer', lf='gen-plant', an=band(30, 60), af=band(-60, -90), lean=(0, -2)), g(ln='gen-soccer', lf='gen-plant', an=band(30, 60), af=band(-60, -90), lean=(0, -2)),
   g(ln='lift', lean=(0, 2), root=(-3, 0)), g(root=(-3, 0))],
  [None, 'squint', 'squint', 'strain', 'strain', None, None], [46, 48, 12, 10], 'medium', {**ST(3, 15, 40), 4: [('star3', 'head', 16, 41)]}, 'E: +6 the step in beside the hips, -3 -3 back (net 0)'),
 'genStomp': clip('Stomp', 3,
  'Stomp (General, on a downed opponent): a short step in; the rear knee lifts high, the foot hanging under it, arms rising for balance, body upright (held 2); the heel drives straight down onto the body, the support knee bends and the body sinks as the arms come down (held 2, dust burst under the heel); the foot comes off and the fighter steps back into the guard.',
  [g(), g(ln='gen-stomp-chamber', lf='gen-plant', an=band(-110, -150), af=band(-100, -140), lean=(0, 0), root=(8, 0)),
   g(ln='gen-stomp-chamber', lf='gen-plant', an=band(-110, -150), af=band(-100, -140), lean=(0, 0)),
   g(ln='gen-stomp', lf='gen-plant', an=band(-30, -70), af=band(-25, -65), lean=(1, 4), bob=(3, 3, 3)),
   g(ln='gen-stomp', lf='gen-plant', an=band(-30, -70), af=band(-25, -65), lean=(1, 4), bob=(3, 3, 3)),
   g(ln='lift', lean=(0, 2), root=(-4, 0)), g(root=(-4, 0))],
  [None, 'squint', 'squint', 'strain', 'strain', None, None], [44, 50, 10, 8], 'medium', {**ST(3, 9, 42), 4: [('star3', 'head', 10, 43)]}, 'E: +8 the step in over the torso, -4 -4 back (net 0)'),
}
SMEAR = {'genWildSwing': ('near', 1), 'genPushPunch': ('near', 0), 'genFlurry': ('near', 0), 'genShove': ('near', 0),
         'genSoccerKick': ('leg-near', 1), 'genStomp': ('leg-near', 0)}
ONION = {'genWildSwing': [3]}
DOWNED = {'genSoccerKick', 'genStomp'}   # preview against the prone target
STAT = 'CANDIDATE 2026-12-08 v1 (General untrained strikes; breakdown-first; E/W; W mirrors E; S/N after approval)'
APPROVED = {}
astro.CLIPS.update(CLIPS)
astro.APPROVED.update({k: APPROVED.get(k, STAT) for k in CLIPS})

if __name__ == '__main__':
    a = sys.argv[1:]
    if '--fx' in a: astro.fx(a[a.index('--fx') + 1]); sys.exit()
    for st in (a or CLIPS): astro.spec(st)
