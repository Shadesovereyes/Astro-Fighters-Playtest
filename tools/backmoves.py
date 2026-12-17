"""Back Control and Mount transitions (Christopher 2026-11-29 "lets build all E/W for now"; start/end readings posted in
thread "Animate new grappling escapes and transitions (part 2)"). CANDIDATES v1 (Peel and Shoulder Walk v2: in-between frames added, Christopher 2026-11-29 "needs more animation, jumps too abruptly"), E/W, no fx (transition ruling 2026-11-29).
Back Control pair: taker (E row, backControlTop, seated behind) and victim (W row with faceFlip, backControlBottom, back to
the taker, both look E), partnerDx 14.
  backControlPeel        everyone, Back Control bottom -> Mount bottom: peels the seat-belt wrist off (impact), kicks the
                         hooks loose, turns to face the taker and falls flat; the taker climbs up astride (mountTop).
  backControlEscapeToTop  Jiu-Jitsu, Back Control bottom -> Guard top (engine jjEscapeToTop): walks the shoulders down, turns in
                         and comes up on the knees inside the taker's legs; the taker falls back into guardBottom.
  backControlShoulderWalk Jiu-Jitsu, Back Control bottom -> Guard bottom (engine jjShoulderWalk): walks the shoulders out,
                         turns in onto the back and closes the guard; the taker comes up into guardTop.
  backControlStandUp     Wrestler, Back Control bottom -> Back Clinched (engine wrStandUp): posts, plants a foot and stands
                         with the taker on his back; the taker rises behind into the standing back clinch.
  backControlBackEscape  Jiu-Jitsu, Back Control bottom -> Free (engine Back Escape): shrimps out, turns in on the seat,
                         both stand apart into the guard.
  backControlBreakFree   Wrestler, Back Control bottom -> Free, usable anywhere (renamed from Wall Walk Stand-Up and the
                         boundary rule dropped, Christopher 2026-11-30): posts a hand, plants a foot and stands, breaking
                         the grip on the impact, turns to face; the taker stands up behind.
  mountElbowKnee         Jiu-Jitsu, Mount bottom -> Guard bottom (engine jjElbowKnee): elbow to the knee, shrimps out twice,
                         closes the guard; the mounter drops into guardTop.
  mountUpa               Jiu-Jitsu, Mount bottom -> Guard top (engine jjUpa): trap and bridge, the mounter rolls over the head
                         toward the camera onto his back; the escapee comes up in his guard (pair ends mirrored).
  mountTakeTheBack       Mount top -> Back Control top: slides an arm under the far shoulder, sits back and pulls the
                         mounted fighter up and around onto his own hips on the impact, hooks in (backControlTop).
Rules: the target holds its plain idle until the impact frame; impact frame held (impactHold 2), no smear.
usage: python3 -I backmoves.py"""
import copy, sys
sys.path.insert(0, '/mnt/project-files/hex-sprites/tools')
sys.path.insert(0, '/home/claude/astro-fighters-playtest/tools')
from gen import build, save, load
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
from approvals import stamp
from guardmoves import fr, F, band, poses, withx, D, GT, GB, MT, MB, P
CAND = 'E/W candidate v1 2026-11-29 ({}), awaiting user approval; S/N to author'
BCT, BCB, G = load(D + 'backControlTop.json'), load(D + 'backControlBottom.json'), load(D + 'guard.json')
GSS, GMO = load(D + 'guardScissorSweep.json'), load(D + 'guardMuscleOut.json')
SCT = load(D + 'sideControlTop.json')
BKH, BKD = load(D + 'backClinchHold.json'), load(D + 'backClinchHeld.json')
CLH, CLD = load(D + 'clinchHold.json'), load(D + 'clinchHeld.json')
IMPACT = 3
LAY_B, LAY_G, LAY_M = BCT['pair']['layering'], ['guardBottom far-arm', 'guardTop far-arm, body, clothing, hair, eyes', 'guardBottom body, clothing, hair, eyes', 'guardTop arms', 'guardBottom arms'], MT['pair']['layering']
ALLP = (poses(SCT, 'sc-near', 'sc-far') + poses(BCT, 'hook-near', 'hook-far') + poses(BCB, 'sitx-near', 'sitx-far') + poses(MT, 'kneel-near', 'kneel-far') + poses(MB, 'lying-near', 'lying-far')
        + [P('mr-lift-n', 33, 42, 39, 46, 40, 53, 'toe30k'), P('mr-lift-f', 31, 42, 37, 47, 37, 54, 'toe30k'),     # Mat Return lifted: knees tucked up under him, legs joined at the hips (Christopher 2026-12-17: the lower half separated)
           P('mr-swing-n', 33, 44, 38, 50, 33, 56, 'toe30k'), P('mr-swing-f', 31, 44, 37, 49, 38, 56, 'toe30k')]   # swung down, knees coming to the mat
        + poses(GB, 'cg-near', 'cg-far') + poses(G, 'guard-low-lead', 'guard-low-rear', 'stance-lead', 'stance-rear') + poses(GSS, 'sit-near', 'sit-far') + poses(GMO, 'hip-near', 'hip-far'))
def rng(spec, n=4): return [fr(spec, k % 4) for k in range(n)]
def base(spec):
    s = withx(spec); s['legs']['poses'] += copy.deepcopy(ALLP)
    seen = set(); s['legs']['poses'] = [p for p in s['legs']['poses'] if not (p['name'] in seen or seen.add(p['name']))]
    return s

def peel():
    t, b, mt, mb = rng(BCT), rng(BCB), rng(MT), rng(MB)
    UPR = (0, 0, 0, True)
    B = [b[0],
         F(b[0], an=band(-20, -70), af=band(-24, -80), expr='squint'),                                  # 1 both hands on the seat-belt wrist
         F(b[0], an=band(-8, -40), af=band(-10, -46), lean=(0, 2), expr='squint'),                      # 2 strips it down
         F(b[0], an=band(0, -10), af=band(-4, -14), lean=(1, 4), expr='squint'),                        # 3 IMPACT: wrist peeled off the chest
         F(b[0], an=band(0, -10), af=band(-4, -14), lean=(1, 4), expr='squint'),
         F(b[0], ln='kneel-near', lf='sitx-far', an=band(-30, -60), af=band(-20, -50), root=(1, 0), expr='squint'),  # 5 kicks the hooks loose
         F(b[0], ln='kneel-near', lf='kneel-far', lean=(2, 5), an=band(20, 10), af=band(-20, -60), expr='squint'),   # 6 gathers the knees under, hand posted
         F(fr(MT), rot=UPR, bob=(13, 13, 14), lean=(1, 2), an=band(-20, -40), af=band(-24, -50), root=(-1, 0), expr='squint'),  # 7 up on the knees, hips turning (head still away)
         F(fr(MT), rot=UPR, bob=(13, 13, 14), lean=(-2, -5), an=band(-60, -100), af=band(-50, -90), root=(-2, 0), expr='squint'),  # 8 head follows: faces the taker
         F(fr(MT), rot=UPR, bob=(15, 15, 16), lean=(-4, -10), an=band(-70, -110), af=band(-60, -100), expr='pain'),  # 9 pushed back, sinking
         F(mb[0], rot=(270, 10, 0, True), ln='cg-near', lf='cg-far', an=band(-80, -130), af=band(-70, -120), root=(5, 0), expr='pain'),  # 10 lands on the back, knees up (quarter turn)
         F(mb[0], rot=(270, 10, 0, True), ln='cg-near', lf='cg-far', an=band(-75, -128), af=band(-66, -118), expr='squint'),  # 11 hands frame on the hips
         F(mb[0], rot=(270, 10, 0, True), an=band(-70, -125), af=band(-60, -115), expr='squint'),     # 12 legs go flat as the taker swings a knee over
         F(mb[0], rot=(270, 10, 0, True), an=band(-60, -120), af=band(-50, -110), expr='pain'),
         mb[1], mb[2]]
    flipB = [True] * 8 + [False] * 8
    T = [t[0], t[1], t[2],
         F(t[0], an=band(-20, -40), af=band(-30, -60), lean=(-1, -2), expr='pain'),                   # 3 IMPACT: the seat belt is torn off
         F(t[0], an=band(-20, -40), af=band(-30, -60), lean=(-1, -2), expr='pain'),
         F(t[0], ln='sitx-near', lf='sitx-far', an=band(-40, -80), af=band(-46, -90), expr='squint'), # 5 hooks kicked off, legs out
         F(t[0], ln='sitx-near', lf='sitx-far', lean=(1, 3), an=band(-50, -90), af=band(-56, -92), expr='squint'),  # 6 sits up after him
         F(t[0], ln='sitx-near', lf='sitx-far', lean=(3, 8), an=band(-70, -100), af=band(-66, -96), expr='squint'),  # 7 leans in, reaching
         F(t[0], ln='kneel-near', lf='sitx-far', lean=(4, 10), an=band(-80, -110), af=band(-76, -106), root=(1, 0), expr='squint'),  # 8 tucks a knee, rising
         F(mt[0], bob=(15, 15, 16), lean=(4, 10), an=band(-74, -104), af=band(-70, -100), root=(3, 0), expr='squint'),  # 9 up on the knees, driving forward
         F(mt[0], bob=(14, 14, 15), lean=(3, 8), an=band(-70, -100), af=band(-66, -96), root=(3, 0), expr='squint'),   # 10 hands post on the chest
         F(mt[0], bob=(13, 13, 14), lean=(2, 6), ln='kneel-near', lf='sitx-far', an=band(-60, -96), af=band(-56, -92), root=(3, 0), expr='squint'),  # 11 swings the far knee over
         F(mt[0], bob=(12, 12, 13), lean=(1, 3), root=(2, 0)),                                         # 12 settles astride
         mt[1], mt[2], mt[3]]
    return T, B, None, flipB, 'back:0-7,sep:8-9,mount:10-'

def shoulder_walk():
    t, b, gt, gb = rng(BCT), rng(BCB), rng(GT), rng(GB)
    B = [b[0],
         F(b[0], bob=(15, 16, 15), lean=(-2, -5), an=band(-30, -90), af=band(-36, -96), expr='squint'),   # 1 slides down, shoulders to the mat
         F(b[0], bob=(17, 18, 17), lean=(-3, -7), an=band(-20, -70), af=band(-26, -80), expr='squint'),   # 2 walks the shoulders across
         F(b[0], bob=(18, 19, 18), lean=(-4, -9), an=band(20, 10), af=band(-30, -84), expr='squint'),      # 3 posts a hand, hips swing out to the side
         F(gt[0], bob=(14, 14, 15), lean=(4, 10), an=band(-70, -100), af=band(-66, -96), root=(2, 0), expr='squint'),  # 4 IMPACT: turns in, low on the knees inside the legs
         F(gt[0], bob=(14, 14, 15), lean=(4, 10), an=band(-70, -100), af=band(-66, -96), expr='squint'),
         F(gt[0], bob=(12, 12, 13), lean=(3, 8), an=band(-60, -90), af=band(-56, -86), expr='squint'),     # 6 rises on the knees
         F(gt[0], bob=(11, 11, 12), lean=(1, 4), an=band(-40, -76), af=band(-38, -78)),                    # 7 postures inside the legs
         gt[0], gt[1], gt[2], gt[3], gt[0], gt[1], gt[2], gt[3]]
    flipB = [True] * 4 + [False] * 12
    T = [t[0], t[1], t[2], t[3],
         F(t[0], lean=(-4, -10), an=band(-60, -120), af=band(-50, -110), expr='pain'),                     # 4 IMPACT: driven back, still seated
         F(t[0], lean=(-4, -10), an=band(-60, -120), af=band(-50, -110), expr='pain'),
         F(gb[0], an=band(-70, -150), af=band(-60, -140), expr='pain'),                                    # 6 falls onto the back (a quarter turn)
         F(gb[0], ln='hip-near', lf='hip-far', an=band(-50, -90), af=band(-44, -80), expr='squint'),      # 7 legs come round the waist
         gb[0], gb[1], gb[2], gb[3], gb[0], gb[1], gb[2], gb[3]]
    return T, B, None, flipB, 'back:0-5,guardswap:6-'

def break_free():
    t, b, g = rng(BCT), rng(BCB), rng(G)
    stand = lambda s, **k: F(s, ln='guard-low-rear', lf='guard-low-lead', **k)
    B = [b[0],
         F(b[0], ln='kneel-near', lf='sitx-far', an=band(25, 15), af=band(-20, -70), expr='squint'),          # 1 posts the hand, plants a foot
         stand(g[0], bob=(8, 8, 9), lean=(1, 3), an=band(20, 10), af=band(-16, -60), root=(-3, 0), expr='squint'),  # 2 walks the feet up
         stand(g[0], bob=(4, 4, 5), lean=(0, 1), an=band(-10, -30), af=band(-14, -40), root=(-5, 0), expr='squint'),  # 3 IMPACT: stands, grip breaks
         stand(g[0], bob=(4, 4, 5), lean=(0, 1), an=band(-10, -30), af=band(-14, -40), expr='squint'),
         stand(g[0], bob=(3, 3, 3), root=(-6, 0)),                                                           # 5 turns to face
         g[1], g[2], g[0], g[1], g[2], g[0], g[1], g[2]]
    flipB = [True] * 5 + [False] * 9
    T = [t[0], t[1], t[2],
         F(t[0], an=band(-90, -130), af=band(-100, -140), lean=(-1, -3), expr='pain'),                       # 3 IMPACT: the grip is broken
         F(t[0], an=band(-90, -130), af=band(-100, -140), lean=(-1, -3), expr='pain'),
         F(t[0], ln='sit-near', lf='sit-far', an=band(25, 15), af=band(-60, -90), expr='squint'),            # 5 sits up, posts
         F(fr(MT), rot=(0, 0, 0, True), bob=(10, 10, 10), lean=(0, -4), ln='kneel-near', lf='sit-far', an=band(25, 15), af=band(-50, -90), root=(-1, 0)),  # 6 technical stand-up
         stand(g[0], bob=(5, 5, 5), lean=(-1, 0), an=band(-60, -100), af=band(-70, -110), root=(-2, 0)),   # 7 rising
         stand(g[0], bob=(3, 3, 3)), g[0], g[1], g[2], g[0], g[1]]
    return T, B, None, flipB, 'back:0-4,sep:5-'

def take_back():
    """v3 (Christopher 2026-11-30: long-hair shear; the bottom just jumped into Back Control): the mounted fighter turns
    away onto the side (side-on frame 5 pasted by tools/sideon.py) and onto the belly, and the taker pulls him up and back
    onto the hips in small steps; leans kept tiny (lean is a row shear that tears long hair)."""
    mt, mb, t, b = rng(MT), rng(MB), rng(BCT), rng(BCB)
    UPR = (0, 0, 0, True)
    T = [mt[0],
         F(mt[0], an=band(-40, -100), af=band(-30, -70), lean=(1, 3)),                                         # 1 arm slides under the far shoulder
         F(mt[0], bob=(11, 11, 12), lean=(0, -1), an=band(-50, -110), af=band(-34, -80)),                      # 2 hips back
         F(mt[0], bob=(11, 11, 12), lean=(-1, -2), an=band(-70, -120), af=band(-60, -110), expr='squint'),     # 3 IMPACT: hooks the shoulder and pulls
         F(mt[0], bob=(11, 11, 12), lean=(-1, -2), an=band(-70, -120), af=band(-60, -110), expr='squint'),
         F(mt[0], lean=(1, 3), an=band(-80, -110), af=band(-74, -104), expr='squint'),                          # 5 follows him as he turns
         F(mt[0], bob=(12, 12, 13), lean=(1, 3), an=band(-74, -100), af=band(-70, -96), expr='squint'),         # 6 seat belt round the chest
         F(fr(MT), rot=UPR, ln='sit-near', lf='sit-far', bob=(14, 14, 15), lean=(0, -1), an=band(-64, -92), af=band(-60, -88), expr='squint'),  # 7 sits down, pulling him up
         F(t[0], an=band(-66, -110), af=band(-58, -98), expr='squint'),                                        # 8 drags him back onto the hips
         F(t[0], an=band(-62, -104), af=band(-54, -92), expr='squint'),                                        # 9 hooks in
         t[0], t[1], t[2], t[3], t[0], t[1]]
    B = [mb[0], mb[1], mb[2],
         F(mb[0], an=band(-90, -150), af=band(-80, -140), expr='pain'),                                      # 3 IMPACT: far shoulder hooked
         F(mb[0], an=band(-90, -150), af=band(-80, -140), expr='pain'),
         F(mb[0], expr='pain'),                                                                                # 5 ON THE SIDE, turning away: replaced after rendering by tools/sideon.py
         F(fr(SCT), rot=(270, 10, 0, True), lean=(0, 0), expr='pain'),                                                   # 6 onto the belly (quarter turn, head stays: chest-down body turned the other way + faceFlip)
         F(fr(MT), rot=UPR, bob=(14, 14, 15), lean=(1, 2), an=band(-20, -30), af=band(-16, -26), root=(-4, 0), expr='pain'),  # 7 pulled up onto the knees, back to him
         F(b[0], an=band(-60, -120), af=band(-50, -110), root=(-4, 0), expr='pain'),                        # 8 pulled back onto his hips
         F(b[0], an=band(-40, -90), af=band(-36, -86), root=(-4, 0), expr='pain'),                          # 9 hooks in
         b[1], b[2], b[3], b[0], b[1], b[2]]
    flipB = [False] * 6 + [True] * 10
    return T, B, None, flipB, "mount:0-6,back:7-"

def shoulder_walk_guard():
    """Shoulder-Walk Escape (engine jjShoulderWalk, Jiu-Jitsu, Back Control bottom -> Guard bottom): slides down and walks the
    shoulders out from under the hooks, turns in on the seat to face the taker (impact), then lies back and closes the guard.
    v1.1: no lying head-swap; the turn happens seated. Head leans <= 5 (long hair)."""
    t, b, gt, gb = rng(BCT), rng(BCB), rng(GT), rng(GB)
    B = [b[0],
         F(b[0], bob=(15, 16, 15), lean=(-1, -3), an=band(-30, -90), af=band(-36, -96), expr='squint'),   # 1 slides down, shoulders to the mat
         F(b[0], bob=(17, 18, 17), lean=(-2, -4), an=band(-20, -70), af=band(-26, -80), root=(-2, 0), expr='squint'),   # 2 walks the shoulders across, hips out
         F(b[0], bob=(16, 17, 16), lean=(-2, -5), an=band(20, 10), af=band(-30, -84), root=(-2, 0), expr='squint'),     # 3 posts a hand, hips clear of the hooks
         F(b[0], bob=(14, 14, 14), an=band(-60, -110), af=band(-50, -100), root=(-3, 0), expr='squint'),     # 4 IMPACT: turned in on the seat, facing him, hands framing
         F(b[0], bob=(14, 14, 14), an=band(-60, -110), af=band(-50, -100), expr='squint'),
         F(b[0], bob=(17, 18, 17), lean=(-2, -4), an=band(-64, -116), af=band(-54, -106), root=(3, 0), expr='squint'),  # 6 leans back, pulling him in
         F(gb[0], ln='hip-near', lf='hip-far', an=band(-64, -110), af=band(-54, -100), root=(2, 0), expr='squint'),  # 7 lies back, knees up between them
         F(gb[0], ln='hip-near', lf='hip-far', an=band(-60, -100), af=band(-50, -96)),                      # 8 legs swing round his waist
         gb[0], gb[1], gb[2], gb[3], gb[0], gb[1], gb[2]]
    flipB = [True] * 4 + [False] * 12
    T = [t[0], t[1], t[2], t[3],
         F(t[0], lean=(1, 3), an=band(-70, -100), af=band(-60, -90), expr='pain'),                         # 4 IMPACT: the hooks are lost, he tips forward after him
         F(t[0], lean=(1, 3), an=band(-70, -100), af=band(-60, -90), expr='pain'),
         F(t[0], lean=(2, 4), an=band(-80, -110), af=band(-70, -100), expr='squint'),                      # 6 pulled forward over him
         F(gt[0], bob=(15, 15, 16), lean=(1, 3), an=band(-70, -100), af=band(-66, -96), expr='squint'),     # 7 comes up onto the knees, low, inside the legs
         F(gt[0], bob=(13, 13, 14), lean=(1, 2), an=band(-60, -90), af=band(-56, -86)),                     # 8 postures as the legs close
         gt[0], gt[1], gt[2], gt[3], gt[0], gt[1], gt[2]]
    return T, B, None, flipB, 'back:0-3,sep:4-6,guard:7-'

def stand_up():
    """Stand-Up (engine wrStandUp, Wrestler, Back Control bottom -> Back Clinched): posts a hand, comes up on a knee and stands
    with the taker still locked on his back; the taker comes up with him into the standing back clinch."""
    t, b, g, kh, kd = rng(BCT), rng(BCB), rng(G), rng(BKH), rng(BKD)
    stand = lambda s, **k: F(s, ln='guard-low-rear', lf='guard-low-lead', **k)
    UPR = (0, 0, 0, True)
    B = [b[0],
         F(b[0], ln='kneel-near', lf='sitx-far', an=band(25, 15), af=band(-20, -70), expr='squint'),          # 1 posts the hand, plants a foot
         F(fr(MT), rot=UPR, bob=(11, 11, 11), lean=(0, 2), ln='kneel-near', lf='sit-far', an=band(20, 10), af=band(-30, -70), root=(-1, 0), expr='squint'),  # 2 up on a knee
         stand(g[0], bob=(7, 7, 8), lean=(0, 2), an=band(-40, -70), af=band(-44, -76), root=(-1, 0), expr='squint'),  # 3 IMPACT: up on the feet, prying at the hands
         stand(g[0], bob=(7, 7, 8), lean=(0, 2), an=band(-40, -70), af=band(-44, -76), expr='squint'),
         stand(g[0], bob=(4, 4, 5), lean=(0, 1), an=band(-36, -66), af=band(-40, -70), expr='squint'),       # 5 standing tall, fighting the hands
         kd[0], kd[1], kd[2], kd[3], kd[0], kd[1], kd[2], kd[3], kd[0], kd[1]]
    flipB = [True] * 16
    T = [t[0], t[1], t[2],
         F(t[0], lean=(1, 3), an=band(-70, -100), af=band(-66, -96), expr='pain'),                         # 3 IMPACT: the hooks slip, he leans after him
         F(t[0], lean=(1, 3), an=band(-70, -100), af=band(-66, -96), expr='pain'),
         F(fr(MT), rot=UPR, bob=(10, 10, 10), lean=(0, 2), ln='kneel-near', lf='sit-far', an=band(-60, -90), af=band(-56, -86), root=(1, 0), expr='squint'),  # 5 up on a knee, arms round the waist
         stand(g[0], bob=(6, 6, 6), lean=(1, 2), an=band(-60, -90), af=band(-56, -86), root=(2, 0), expr='squint'),   # 6 rises behind him
         F(kh[0], root=(1, 0)),                                                                              # 7 locks the body lock standing
         kh[1], kh[2], kh[3], kh[0], kh[1], kh[2], kh[3], kh[0]]
    return T, B, None, flipB, 'back:0-4,sep:5-6,back:7-'

def back_escape():
    """Back Escape (engine Back Escape, Jiu-Jitsu, Back Control bottom -> Free): shrimps the hips out from under the hooks, turns
    in on the seat to face the taker (impact), then both come up into their guard stances, apart."""
    t, b, g = rng(BCT), rng(BCB), rng(G)
    stand = lambda s, **k: F(s, ln='guard-low-rear', lf='guard-low-lead', **k)
    UPR = (0, 0, 0, True)
    B = [b[0],
         F(b[0], bob=(15, 16, 15), lean=(-1, -3), an=band(-30, -90), af=band(-36, -96), expr='squint'),   # 1 slides the hips down
         F(b[0], bob=(16, 17, 16), lean=(-2, -4), an=band(20, 10), af=band(-26, -80), root=(-2, 0), expr='squint'),   # 2 posts, shrimps the hips out
         F(b[0], bob=(14, 14, 14), an=band(-60, -110), af=band(-50, -100), root=(-3, 0), expr='squint'),     # 3 IMPACT: turned in on the seat, facing him
         F(b[0], bob=(14, 14, 14), an=band(-60, -110), af=band(-50, -100), expr='squint'),
         F(fr(MT), rot=UPR, bob=(11, 11, 11), lean=(0, -2), ln='kneel-near', lf='sit-far', an=band(-40, -80), af=band(-44, -84), root=(-2, 0), expr='squint'),  # 5 technical stand-up, backing off
         stand(g[0], bob=(6, 6, 6), lean=(0, -1), an=band(-30, -70), af=band(-34, -74), root=(-2, 0), expr='squint'),  # 6 rising
         stand(g[0], bob=(3, 3, 3), root=(-1, 0)),                                                           # 7 up
         g[1], g[2], g[0], g[1], g[2], g[0], g[1], g[2]]
    flipB = [True] * 3 + [False] * 13
    T = [t[0], t[1], t[2],
         F(t[0], lean=(1, 3), an=band(-70, -100), af=band(-60, -90), expr='pain'),                         # 3 IMPACT: the hooks are lost, he tips forward
         F(t[0], lean=(1, 3), an=band(-70, -100), af=band(-60, -90), expr='pain'),
         F(t[0], ln='sit-near', lf='sit-far', an=band(25, 15), af=band(-60, -90), expr='squint'),            # 5 sits up, posts
         F(fr(MT), rot=UPR, bob=(10, 10, 10), lean=(0, -2), ln='kneel-near', lf='sit-far', an=band(25, 15), af=band(-50, -90), root=(-1, 0)),  # 6 technical stand-up
         stand(g[0], bob=(5, 5, 5), an=band(-60, -100), af=band(-70, -110), root=(-1, 0)),                  # 7 rising
         stand(g[0], bob=(3, 3, 3)), g[0], g[1], g[2], g[0], g[1], g[2], g[0]]
    return T, B, None, flipB, 'back:0-2,sep:3-'

def elbow_knee():
    """Elbow-Knee Escape (engine jjElbowKnee, Jiu-Jitsu, Mount bottom -> Guard bottom): frames an elbow against the mounter's
    knee, shrimps the hips out (impact), slides the near knee in, shrimps again and recovers the guard. Arms and hips only:
    no bob or lean on the lying body (shear rule)."""
    mt, mb, gt, gb = rng(MT), rng(MB), rng(GT), rng(GB)
    B = [mb[0],
         F(mb[0], an=band(-20, -40), af=band(-60, -110), expr='squint'),                                    # 1 elbow down to his knee
         F(mb[0], ln='hip-near', lf='lying-far', an=band(-15, -30), af=band(-60, -110), expr='squint'),    # 2 near foot planted
         F(mb[0], ln='hip-near', lf='lying-far', an=band(-10, -20), af=band(-50, -100), root=(-3, 0), expr='squint'),  # 3 IMPACT: shrimps the hips out
         F(mb[0], ln='hip-near', lf='lying-far', an=band(-10, -20), af=band(-50, -100), expr='squint'),
         F(gb[0], ln='hip-near', lf='hip-far', an=band(-30, -60), af=band(-50, -100), root=(-3, 0), expr='squint'),  # 5 knee slides in, second shrimp
         F(gb[0], ln='hip-near', lf='hip-far', an=band(-50, -90), af=band(-50, -96), root=(-2, 0), expr='squint'),   # 6 legs come up round him
         F(gb[0], an=band(-60, -100), af=band(-50, -96), root=(-2, 0)),                                     # 7 guard closed
         gb[0], gb[1], gb[2], gb[3], gb[0], gb[1], gb[2], gb[3]]
    T = [mt[0], mt[1], mt[2],
         F(mt[0], an=band(-60, -100), af=band(-56, -96), expr='pain'),                                      # 3 IMPACT: the hips slide out from under him
         F(mt[0], an=band(-60, -100), af=band(-56, -96), expr='pain'),
         F(mt[0], an=band(-70, -110), af=band(-66, -106), expr='squint'),                                   # 5 posts, the knee is in
         F(gt[0], bob=(14, 14, 15), an=band(-70, -100), af=band(-66, -96), expr='squint'),                  # 6 drops between the legs
         F(gt[0], bob=(12, 12, 13), an=band(-60, -90), af=band(-56, -86)),                                  # 7 postures in the guard
         gt[0], gt[1], gt[2], gt[3], gt[0], gt[1], gt[2], gt[3]]
    return T, B, None, None, 'mount:0-5,guard:6-'

def upa():
    """Upa (engine jjUpa, Jiu-Jitsu, Mount bottom -> Guard top): traps an arm, bridges (impact) and bucks the mounter forward over
    the head; he rolls toward the camera onto his back (side-on frame pasted by tools/sideon.py) and the escapee rolls after him
    and comes up kneeling in his guard. The pair ends mirrored (faceFlip on both), so the engine's auto-face hands over."""
    mt, mb, gt, gb = rng(MT), rng(MB), rng(GT), rng(GB)
    UPR = (0, 0, 0, True)
    B = [mb[0],
         F(mb[0], an=band(-120, -160), af=band(-60, -100), expr='squint'),                                  # 1 traps the arm at the elbow
         F(mb[0], ln='hip-near', lf='hip-far', an=band(-130, -165), af=band(-60, -100), expr='squint'),     # 2 feet planted
         F(mb[0], rot=(270, 10, -3, False), ln='hip-near', lf='hip-far', an=band(-140, -170), af=band(-50, -90), expr='squint'),  # 3 IMPACT: bridges
         F(mb[0], rot=(270, 10, -3, False), ln='hip-near', lf='hip-far', an=band(-140, -170), af=band(-50, -90), expr='squint'),
         F(mb[0], ln='hip-near', lf='hip-far', expr='squint'),                                              # 5 ON THE SIDE rolling after him: replaced after rendering by tools/sideon.py
         F(fr(MT), rot=UPR, bob=(15, 15, 16), an=band(-80, -120), af=band(-76, -116), root=(-2, 0), expr='squint'),   # 6 comes up on the knees
         F(gt[0], bob=(14, 14, 15), an=band(-70, -100), af=band(-66, -96), expr='squint'),                  # 7 inside his legs
         F(gt[0], bob=(12, 12, 13), an=band(-60, -90), af=band(-56, -86)),                                  # 8 postures
         gt[1], gt[2], gt[3], gt[0], gt[1], gt[2], gt[3]]
    flipB = [False] * 6 + [True] * 10
    up = lambda f, **k: F(f, rot=(90, -10, 0, True), **k)
    T = [mt[0], mt[1], mt[2],
         F(mt[0], rot=(0, 0, -3, False), an=band(-110, -150), af=band(-100, -140), expr='pain'),           # 3 IMPACT: bucked up, posting forward
         F(mt[0], rot=(0, 0, -3, False), an=band(-110, -150), af=band(-100, -140), expr='pain'),
         F(fr(SCT), rot=(90, -10, -3, False), lean=(0, 0), an=band(-130, -170), af=band(-120, -165), root=(5, 0), expr='pain'),  # 5 thrown forward over the head
         F(gb[0], expr='pain', root=(5, 0)),                                                                # 6 ON THE SIDE, back to the camera: replaced after rendering by tools/sideon.py
         up(gb[0], an=band(-150, -172), af=band(-140, -168), root=(4, 0), expr='pain'),                     # 7 lands on the back
         up(gb[0], ln='hip-near', lf='hip-far', an=band(-120, -158), af=band(-110, -154), expr='squint'),   # 8 legs come up round him
         up(gb[1]), up(gb[2]), up(gb[3]), up(gb[0]), up(gb[1]), up(gb[2]), up(gb[3])]
    flipT = [False] * 7 + [True] * 9
    return T, B, flipT, flipB, 'mount:0-4,sep:5-6,guard:7-'

def stack_pass():
    """Stack Pass (engine jjStackPass, Jiu-Jitsu, Guard top -> Mount top): scoops both arms under the legs, lifts and drives
    forward, stacking the guard player onto the shoulders (impact), pushes the folded legs aside and slides a knee across into
    the mount. Kneeling body: head lean only (shear rule). Root +10 carries guard pdx 12 to mount pdx 2."""
    gt, gb, mt, mb = rng(GT), rng(GB), rng(MT), rng(MB)
    T = [gt[0],
         F(gt[0], an=band(-50, -30), af=band(-54, -34), expr='squint'),                                      # 1 scoops both arms under the legs
         F(gt[0], lean=(0, 3), an=band(-70, -40), af=band(-74, -44), root=(2, 0), expr='squint'),            # 2 lifts the legs, drives forward
         F(gt[0], lean=(0, 5), an=band(-55, -85), af=band(-60, -90), root=(3, 0), expr='squint'),          # 3 IMPACT: stacks him onto the shoulders
         F(gt[0], lean=(0, 5), an=band(-55, -85), af=band(-60, -90), expr='squint'),
         F(gt[0], lean=(0, 4), an=band(-40, -60), af=band(-36, -56), root=(2, 0), expr='squint'),          # 5 pushes the folded legs aside
         F(mt[0], root=(2, 0), expr='squint'),                                                               # 6 slides the knee across
         F(mt[0], root=(1, 0)),                                                                              # 7 settles astride
         mt[1], mt[2], mt[3], mt[0], mt[1], mt[2], mt[3], mt[0]]
    B = [gb[0], gb[1], gb[2],
         F(gb[0], rot=(270, 10, 0, True), ln='hip-near', lf='hip-far', an=band(-90, -140), af=band(-80, -130), expr='pain'),  # 3 IMPACT: stacked, knees to the face
         F(gb[0], rot=(270, 10, 0, True), ln='hip-near', lf='hip-far', an=band(-90, -140), af=band(-80, -130), expr='pain'),
         F(gb[0], ln='lying-near', lf='hip-far', an=band(-80, -130), af=band(-76, -126), expr='pain'),       # 5 legs pushed aside, one down
         F(mb[0], an=band(-90, -150), af=band(-80, -140), expr='pain'),                                      # 6 flattened under him
         mb[0], mb[1], mb[2], mb[3], mb[0], mb[1], mb[2], mb[3], mb[0]]
    return T, B, None, None, 'guard:0-4,mount:5-'

def sit_up_single():
    """Sit-Up to Single Leg (engine wrSitUpSingle, Wrestler, Guard bottom -> Clinch holder): posts an elbow, sits up on the
    posted hand, reaches round the near leg and comes up on a knee holding it (impact), drives up to the feet; the top fighter
    hops back up onto the feet and both settle in the clinch (pdx 12 -> 27: the sitter backs off 9 px as it sits up, the top is driven back 6 px)."""
    gt, gb, g, ch, cd = rng(GT), rng(GB), rng(G), rng(CLH), rng(CLD)
    stand = lambda s, **k: F(s, ln='guard-low-rear', lf='guard-low-lead', **k)
    UPR = (0, 0, 0, True)
    seat = lambda **k: F(fr(BCB), ln='sit-near', lf='sit-far', **k)
    B = [gb[0],
         F(gb[0], an=band(25, 15), af=band(-60, -100), expr='squint'),                                       # 1 opens the legs, posts an elbow
         seat(lean=(0, -2), an=band(25, 15), af=band(-50, -80), root=(-9, 0), expr='squint'),               # 2 sits up on the posted hand (seated pivot is the hip: back off the lying offset)
         seat(lean=(0, 2), an=band(25, 15), af=band(-70, -60), expr='squint'),                               # 3 reaches round the near leg
         F(fr(MT), rot=UPR, bob=(11, 11, 11), lean=(0, 3), ln='kneel-near', lf='sit-far', an=band(-60, -50), af=band(-64, -54), expr='squint'),  # 4 IMPACT: up on a knee, the leg locked
         F(fr(MT), rot=UPR, bob=(11, 11, 11), lean=(0, 3), ln='kneel-near', lf='sit-far', an=band(-60, -50), af=band(-64, -54), expr='squint'),
         stand(g[0], bob=(7, 7, 8), lean=(0, 4), an=band(-62, -56), af=band(-66, -60), expr='squint'),       # 6 drives up off the knee
         stand(g[0], bob=(4, 4, 5), lean=(0, 4), an=band(-70, -80), af=band(-76, -90), expr='squint'),       # 7 up, hands climbing to the body
         ch[0], ch[1], ch[2], ch[3], ch[0], ch[1], ch[2], ch[3]]
    T = [gt[0], gt[1], gt[2], gt[3],
         F(gt[0], lean=(0, -2), an=band(-20, -60), af=band(-30, -70), expr='pain'),                         # 4 IMPACT: the leg is grabbed, tipped back
         F(gt[0], lean=(0, -2), an=band(-20, -60), af=band(-30, -70), expr='pain'),
         F(fr(MT), rot=UPR, bob=(10, 10, 10), lean=(0, -2), ln='kneel-near', lf='sit-far', an=band(-60, -90), af=band(-56, -86), root=(-2, 0), expr='squint'),  # 6 up on a foot
         stand(g[0], bob=(5, 5, 6), lean=(0, -1), an=band(-60, -90), af=band(-56, -86), root=(-2, 0), expr='squint'),  # 7 hops back up, hands on the head
         F(cd[0], root=(-2, 0)), cd[1], cd[2], cd[3], cd[0], cd[1], cd[2], cd[3]]
    return T, B, None, None, 'guard:0-3,sep:4-7,clinchr:8-'

def seated_arm_drag():
    """Seated Arm Drag (engine jjSeatedArmDrag, Jiu-Jitsu, Guard bottom -> Back Control top): grabs the wrist, sits up and drags
    the arm across (impact); the top fighter falls forward onto the hands and is pulled past while the dragger climbs up the
    side behind him (drawn behind), turns (faceFlip) and sits in behind with the hooks in. The top crawls 14 px forward and
    the dragger 21 px the other way (9 of them backing off the lying offset as it sits up), so the pair ends in Back Control (pdx 14) with the dragger behind, both looking E-ward of
    the dragger's row."""
    gt, gb, bt, bb = rng(GT), rng(GB), rng(BCT), rng(BCB)
    UPR = (0, 0, 0, True)
    seat = lambda **k: F(fr(BCB), ln='sit-near', lf='sit-far', **k)
    B = [gb[0],
         F(gb[0], an=band(-70, -60), af=band(-40, -70), expr='squint'),                                      # 1 grabs the wrist
         seat(lean=(0, -2), an=band(-60, -40), af=band(25, 15), root=(-9, 0), expr='squint'),                              # 2 sits up on a posted hand
         seat(lean=(0, 3), an=band(10, -40), af=band(-90, -120), root=(6, 0), expr='squint'),               # 3 IMPACT: drags the arm across, reaches over the back
         seat(lean=(0, 3), an=band(10, -40), af=band(-90, -120), expr='squint'),
         F(fr(MT), rot=UPR, bob=(12, 12, 12), lean=(0, 2), an=band(-70, -100), af=band(-60, -90), root=(8, 0), expr='squint'),  # 5 up on the knees, climbing up the side (behind him)
         F(fr(MT), rot=UPR, bob=(12, 12, 12), lean=(0, 2), an=band(-70, -110), af=band(-64, -100), root=(5, 0), expr='squint'), # 6 turned behind him, arms round the chest
         F(bt[0], root=(2, 0)),                                                                              # 7 sits in behind, hooks in
         bt[1], bt[2], bt[3], bt[0], bt[1], bt[2], bt[3], bt[0]]
    flipB = [False] * 6 + [True] * 10
    T = [gt[0], gt[1], gt[2],
         F(gt[0], lean=(0, 5), an=band(-60, -60), af=band(-30, -40), root=(3, 0), expr='pain'),            # 3 IMPACT: the arm is dragged across, he pitches forward
         F(gt[0], lean=(0, 5), an=band(-60, -60), af=band(-30, -40), expr='pain'),
         F(fr(MT), rot=UPR, bob=(14, 14, 15), lean=(0, 5), an=band(-45, -45), af=band(-40, -40), root=(5, 0), expr='pain'),  # 5 falls forward onto the hands
         F(fr(MT), rot=UPR, bob=(14, 14, 15), lean=(0, 4), an=band(-42, -42), af=band(-38, -38), root=(4, 0), expr='pain'),   # 6 pulled on past
         F(bb[0], bob=(14, 15, 14), root=(2, 0), expr='pain'),                                               # 7 sits back onto the dragger's hips
         bb[1], bb[2], bb[3], bb[0], bb[1], bb[2], bb[3], bb[0]]
    return T, B, None, flipB, 'guard:0-2,sepb:3-6,backr:7-'

def _std(**k): return F(fr(G), ln='guard-low-rear', lf='guard-low-lead', **k)
UPRT = (0, 0, 0, True)

def standing_arm_drag():
    """Standing Arm Drag (engine jjStandingArmDrag, Jiu-Jitsu, Clinch holder -> Back Clinch): grips the wrist, pulls the arm down
    and across (impact) so the held fighter stumbles forward and turns away; steps in behind and locks the body lock.
    pdx 27 -> 12: the dragger steps 8 px in, the dragged fighter is pulled 7 px."""
    ch, cd, kh, kd = rng(CLH), rng(CLD), rng(BKH), rng(BKD)
    T = [ch[0],
         F(ch[0], an=band(-60, -40), af=band(-90, -120), expr='squint'),                                     # 1 grips the wrist
         F(ch[0], lean=(0, 3), an=band(-30, 10), af=band(-90, -120), root=(2, 0), expr='squint'),            # 2 pulls the arm down
         F(ch[0], lean=(0, 4), an=band(10, -20), af=band(-80, -100), root=(2, 0), expr='squint'),            # 3 IMPACT: drags it across and past
         F(ch[0], lean=(0, 4), an=band(10, -20), af=band(-80, -100), expr='squint'),
         _std(bob=(3, 3, 4), lean=(0, 3), an=band(-50, -80), af=band(-46, -76), root=(2, 0), expr='squint'),  # 5 steps in behind
         F(kh[0], root=(2, 0)),                                                                              # 6 locks the body lock
         kh[1], kh[2], kh[3], kh[0], kh[1], kh[2], kh[3], kh[0], kh[1]]
    B = [cd[0], cd[1], cd[2],
         F(cd[0], lean=(0, 5), an=band(-90, -90), af=band(-60, -80), root=(3, 0), expr='pain'),             # 3 IMPACT: the arm is dragged, he stumbles forward
         F(cd[0], lean=(0, 5), an=band(-90, -90), af=band(-60, -80), expr='pain'),
         _std(bob=(3, 3, 4), lean=(0, 2), an=band(-20, -50), af=band(-24, -56), root=(3, 0), expr='pain'),  # 5 turned away
         F(kd[0], root=(1, 0)),                                                                              # 6 locked up from behind
         kd[1], kd[2], kd[3], kd[0], kd[1], kd[2], kd[3], kd[0], kd[1]]
    return T, B, None, [False] * 5 + [True] * 11, 'clinch:0-4,bclinch:5-'

def sit_to_back():
    """Sit to Back Control (engine jjSitToBack, Jiu-Jitsu, Back Clinch controller -> Back Control top): drops the hips and sits
    down with the body lock (impact), pulling the held fighter back onto the hips; hooks in. pdx 12 -> 14."""
    kh, kd, bt, bb = rng(BKH), rng(BKD), rng(BCT), rng(BCB)
    A = dict(an=band(-35, -70), af=band(-40, -75))
    T = [kh[0], kh[1],
         _std(bob=(6, 6, 7), lean=(0, 3), expr='squint', **A),                                               # 2 drops the hips
         F(fr(MT), rot=UPRT, bob=(10, 10, 10), lean=(0, 3), ln='kneel-near', lf='sit-far', root=(-1, 0), expr='squint', **A),  # 3 IMPACT: sits down hard, pulling him
         F(fr(MT), rot=UPRT, bob=(10, 10, 10), lean=(0, 3), ln='kneel-near', lf='sit-far', expr='squint', **A),
         F(bt[0], **A),                                                                                      # 5 on the seat, hooks going in
         bt[1], bt[2], bt[3], bt[0], bt[1], bt[2], bt[3], bt[0], bt[1], bt[2]]
    B = [kd[0], kd[1], kd[2],
         _std(bob=(6, 6, 7), lean=(0, -3), an=band(-20, -60), af=band(-24, -64), root=(-1, 0), expr='pain'),  # 3 IMPACT: pulled back off balance
         _std(bob=(6, 6, 7), lean=(0, -3), an=band(-20, -60), af=band(-24, -64), expr='pain'),
         F(fr(MT), rot=UPRT, bob=(12, 12, 13), lean=(0, -3), ln='kneel-near', lf='sit-far', an=band(-30, -80), af=band(-36, -86), expr='pain'),  # 5 down to a knee
         F(bb[0], expr='pain'),                                                                              # 6 sat onto the hips
         bb[1], bb[2], bb[3], bb[0], bb[1], bb[2], bb[3], bb[0], bb[1]]
    return T, B, None, [True] * 16, 'bclinch:0-4,back:5-'

def mat_return():
    """Mat Return (engine wrMatReturn, Wrestler, Back Clinch controller -> Back Control top): sinks the hips, lifts the held
    fighter off the floor (impact), swings him down to the mat, drops to a knee and sits in behind with the hooks. pdx 12 -> 14."""
    kh, kd, bt, bb = rng(BKH), rng(BKD), rng(BCT), rng(BCB)
    A = dict(an=band(-35, -70), af=band(-40, -75))
    T = [kh[0],
         _std(bob=(6, 6, 7), lean=(0, 3), expr='squint', **A),                                               # 1 sinks the hips under him
         _std(bob=(2, 2, 3), lean=(0, -2), expr='squint', **A),                                              # 2 lifts
         _std(bob=(1, 1, 2), lean=(0, -3), expr='squint', **A),                                              # 3 IMPACT: off the floor
         _std(bob=(1, 1, 2), lean=(0, -3), expr='squint', **A),
         F(fr(MT), rot=UPRT, bob=(10, 10, 10), lean=(0, 3), ln='kneel-near', lf='sit-far', expr='squint', **A),  # 5 returns him to the mat, dropping to a knee
         F(fr(MT), rot=UPRT, bob=(12, 12, 12), lean=(0, 2), root=(-1, 0), expr='squint', **A),               # 6 both knees down
         F(bt[0], **A),                                                                                      # 7 sits in, hooks in
         bt[1], bt[2], bt[3], bt[0], bt[1], bt[2], bt[3], bt[0]]
    B = [kd[0], kd[1], kd[2],
         F(kd[0], bob=(-1, -1, -1), ln='mr-lift-n', lf='mr-lift-f', an=band(-30, -70), af=band(-36, -76), expr='pain'),  # 3 IMPACT: lifted, feet off the floor (frame top limits the lift)
         F(kd[0], bob=(-1, -1, -1), ln='mr-lift-n', lf='mr-lift-f', an=band(-30, -70), af=band(-36, -76), expr='pain'),
         F(kd[0], bob=(2, 2, 2), ln='mr-swing-n', lf='mr-swing-f', an=band(-40, -90), af=band(-46, -96), expr='pain'),  # 5 swung down (v1.1 2026-12-17: seated legs on a standing torso left the legs 8-10 px below the hips)
         F(fr(MT), rot=UPRT, bob=(12, 12, 13), an=band(-30, -80), af=band(-36, -86), root=(-1, 0), expr='pain'),  # 6 lands on the knees
         F(bb[0], expr='pain'),                                                                              # 7 pulled onto the hips
         bb[1], bb[2], bb[3], bb[0], bb[1], bb[2], bb[3], bb[0]]
    return T, B, None, [True] * 16, 'bclinch:0-6,back:7-'

def sit_to_guard():
    """Sit to Guard (engine jjSitToGuard, Jiu-Jitsu, Back Clinched -> Guard bottom): drops the hips and sits to the mat away from
    the body lock, turns in on the seat to face him (impact), lies back and pulls him into the closed guard. The seated pivot is
    the hip, so it shuffles 9 px out while sitting and the lying pose takes them back: pdx stays 12."""
    kh, kd, gt, gb = rng(BKH), rng(BKD), rng(GT), rng(GB)
    B = [kd[0],
         _std(bob=(6, 6, 7), lean=(0, -2), an=band(-20, -50), af=band(-24, -56), expr='squint'),             # 1 drops the hips
         F(fr(MT), rot=UPRT, bob=(11, 11, 11), ln='kneel-near', lf='sit-far', an=band(-30, -60), af=band(-34, -66), root=(-4, 0), expr='squint'),  # 2 down to a knee
         F(fr(BCB), ln='sit-near', lf='sit-far', lean=(0, -2), an=band(25, 15), af=band(-40, -70), root=(-5, 0), expr='squint'),  # 3 on the seat
         F(fr(BCB), ln='sit-near', lf='sit-far', lean=(0, 2), an=band(-60, -100), af=band(-50, -96), expr='squint'),   # 4 IMPACT: turns in to face him
         F(fr(BCB), ln='sit-near', lf='sit-far', lean=(0, 2), an=band(-60, -100), af=band(-50, -96), expr='squint'),
         F(gb[0], ln='hip-near', lf='hip-far', an=band(-60, -100), af=band(-50, -96), root=(9, 0), expr='squint'),     # 6 lies back, knees up
         gb[0], gb[1], gb[2], gb[3], gb[0], gb[1], gb[2], gb[3], gb[0]]
    T = [kh[0], kh[1], kh[2], kh[3],
         _std(bob=(4, 4, 5), lean=(0, 4), an=band(-70, -90), af=band(-66, -86), expr='pain'),               # 4 IMPACT: the lock breaks, pulled forward
         _std(bob=(4, 4, 5), lean=(0, 4), an=band(-70, -90), af=band(-66, -86), expr='pain'),
         F(fr(MT), rot=UPRT, bob=(10, 10, 10), lean=(0, 3), ln='kneel-near', lf='sit-far', an=band(-60, -90), af=band(-56, -86), expr='squint'),  # 6 drops to a knee
         gt[0], gt[1], gt[2], gt[3], gt[0], gt[1], gt[2], gt[3], gt[0]]
    return T, B, None, [True] * 4 + [False] * 12, 'bclinch:0-3,sep:4-5,guard:6-'

def shoulder_slip():
    """Shoulder Slip and Spin (engine wrShoulderSlip, Wrestler, Back Clinched -> Clinch holder): drops a level, slips the shoulder
    out of the lock and spins to face (impact), pummels in to the clinch. pdx 12 -> 27: steps out 12 px, the other gives 3."""
    kh, kd, ch, cd = rng(BKH), rng(BKD), rng(CLH), rng(CLD)
    B = [kd[0],
         F(kd[0], bob=(5, 5, 6), an=band(-60, -30), af=band(-40, -60), expr='squint'),                       # 1 drops a level
         _std(bob=(6, 6, 7), an=band(20, 10), af=band(-60, -30), root=(-3, 0), expr='squint'),               # 2 slips the shoulder out, stepping away
         _std(bob=(4, 4, 5), an=band(-70, -100), af=band(-60, -90), root=(-4, 0), expr='squint'),            # 3 IMPACT: spun to face him
         _std(bob=(4, 4, 5), an=band(-70, -100), af=band(-60, -90), expr='squint'),
         _std(bob=(2, 2, 3), an=band(-80, -110), af=band(-76, -106), root=(-3, 0)),                          # 5 pummels in
         F(ch[0], root=(-2, 0)),
         ch[1], ch[2], ch[3], ch[0], ch[1], ch[2], ch[3], ch[0], ch[1]]
    T = [kh[0], kh[1], kh[2],
         F(kh[0], lean=(0, 4), an=band(-80, -60), af=band(-76, -56), expr='pain'),                           # 3 IMPACT: the lock slips open
         F(kh[0], lean=(0, 4), an=band(-80, -60), af=band(-76, -56), expr='pain'),
         _std(bob=(3, 3, 4), an=band(-60, -100), af=band(-56, -96), root=(-1, 0), expr='squint'),            # 5 squares up
         F(cd[0], root=(-2, 0)),
         cd[1], cd[2], cd[3], cd[0], cd[1], cd[2], cd[3], cd[0], cd[1]]
    return T, B, None, [True] * 3 + [False] * 13, 'bclinch:0-2,sep:3-5,clinchr:6-'

def standing_switch():
    """Standing Switch (engine wrStandingSwitch, Wrestler, Back Clinched -> Back Clinch controller): posts a hand on his thigh,
    sits out low reaching back between them, switches round behind him (impact) as he is turned away, and comes up with the
    body lock. Roles reverse in place (pdx 12): the switcher turns to face him, he turns away (faceFlip swap)."""
    kh, kd = rng(BKH), rng(BKD)
    B = [kd[0],
         F(kd[0], bob=(4, 4, 5), an=band(20, 10), af=band(-40, -80), expr='squint'),                         # 1 posts a hand back on his thigh
         _std(bob=(7, 7, 8), lean=(0, -3), an=band(40, 30), af=band(30, 20), root=(-2, 0), expr='squint'),   # 2 sits out low, reaching back
         _std(bob=(6, 6, 7), lean=(0, 3), an=band(-60, -90), af=band(-56, -86), expr='squint'),              # 3 IMPACT: switched round behind him
         _std(bob=(6, 6, 7), lean=(0, 3), an=band(-60, -90), af=band(-56, -86), expr='squint'),
         _std(bob=(3, 3, 4), lean=(0, 3), an=band(-40, -72), af=band(-44, -76), root=(2, 0), expr='squint'),  # 5 comes up behind
         kh[0], kh[1], kh[2], kh[3], kh[0], kh[1], kh[2], kh[3], kh[0], kh[1]]
    T = [kh[0], kh[1], kh[2],
         _std(bob=(4, 4, 5), lean=(0, 4), an=band(-40, -60), af=band(-44, -66), expr='pain'),               # 3 IMPACT: arm trapped, turned away
         _std(bob=(4, 4, 5), lean=(0, 4), an=band(-40, -60), af=band(-44, -66), expr='pain'),
         _std(bob=(3, 3, 4), lean=(0, 2), an=band(-20, -50), af=band(-24, -56), expr='pain'),
         kd[0], kd[1], kd[2], kd[3], kd[0], kd[1], kd[2], kd[3], kd[0], kd[1]]
    return T, B, [False] * 3 + [True] * 13, [True] * 3 + [False] * 13, 'bclinch:0-2,bclinchr:3-'

MOVES = [
    ('backControlPeel', peel, 'victim', 'Peel', 'everyone', 'backControlBottom', 'mountBottom', 'backControlTop', 'mountTop',
     'Peel from the bottom of Back Control (one step back = Mount): both hands strip the seat-belt wrist off the chest on the impact frame 3 (held on 4), kicks the hooks loose, turns in to face the taker and falls flat on the back into the mountBottom idle.',
     'The taker, peeled: holds the backControlTop idle until the impact frame 3 (the seat belt is torn off, held), the hooks are kicked loose and he climbs up onto his knees astride into the mountTop idle.'),
    ('backControlEscapeToTop', shoulder_walk, 'victim', 'Escape to Top', 'Jiu-Jitsu', 'backControlBottom', 'guardTop', 'backControlTop', 'guardBottom',
     'Escape to Top from the bottom of Back Control (Jiu-Jitsu, engine jjEscapeToTop; was the Shoulder Walk v2 clip): slides down and walks the shoulders across the mat, then on the impact frame 4 turns in and comes up on the knees inside the taker\'s legs (held on 5), posturing in the guardTop idle.',
     'The taker, escaped to the top: holds the backControlTop idle until the impact frame 4, is driven back (held) and falls onto his back, wraps the legs round the waist and settles in the guardBottom idle.'),
    ('backControlShoulderWalk', shoulder_walk_guard, 'victim', 'Shoulder-Walk Escape', 'Jiu-Jitsu', 'backControlBottom', 'guardBottom', 'backControlTop', 'guardTop',
     'Shoulder-Walk Escape from the bottom of Back Control (Jiu-Jitsu, engine jjShoulderWalk, one step back = Guard bottom): slides down, walks the shoulders across the mat and swings the hips out from under the hooks, then on the impact frame 4 turns in on the seat to face the taker (held on 5), lies back with the knees up and the legs close round his waist into the guardBottom idle.',
     'The taker, shoulder-walked: holds the backControlTop idle until the impact frame 4 (the hooks are lost and he tips forward after him, held), comes up onto his knees inside the legs and postures into the guardTop idle.'),
    ('backControlStandUp', stand_up, 'victim', 'Stand-Up', 'Wrestler', 'backControlBottom', 'backClinchHeld', 'backControlTop', 'backClinchHold',
     'Stand-Up from the bottom of Back Control (Wrestler, engine wrStandUp, one step back = Back Clinched): posts a hand and plants a foot, drives up and on the impact frame 3 is up on the feet prying at the hands (held on 4), stands tall with the taker locked on his back and settles into the backClinchHeld idle.',
     'The taker, stood up on: holds the backControlTop idle until the impact frame 3 (the hooks slip, he leans after him, held), sits up with the arms still round the waist, comes up on a knee and rises behind him into the backClinchHold idle.'),
    ('backControlBackEscape', back_escape, 'victim', 'Back Escape', 'Jiu-Jitsu', 'backControlBottom', 'guard', 'backControlTop', 'guard',
     'Back Escape from the bottom of Back Control (Jiu-Jitsu, engine Back Escape, straight to Free): slides and shrimps the hips out from under the hooks, on the impact frame 3 turns in on the seat to face the taker (held on 4), then backs off with a technical stand-up into the guard.',
     'The taker, escaped: holds the backControlTop idle until the impact frame 3 (the hooks are lost and he tips forward, held), sits up behind a posted hand, does a technical stand-up and settles in the guard.'),
    ('backControlBreakFree', break_free, 'victim', 'Break Free', 'Wrestler', 'backControlBottom', 'guard', 'backControlTop', 'guard',
     'Break Free from the bottom of Back Control (Wrestler, straight to Free, usable anywhere): posts a hand and plants a foot, drives up and on the impact frame 3 stands and breaks the grip (held on 4), turns to face and settles in the guard.',
     'The taker, walked off: holds the backControlTop idle until the impact frame 3 (the grip is broken, held), sits up behind a posted hand, does a technical stand-up and settles in the guard.'),
    ('mountElbowKnee', elbow_knee, 'victim', 'Elbow-Knee Escape', 'Jiu-Jitsu', 'mountBottom', 'guardBottom', 'mountTop', 'guardTop',
     'Elbow-Knee Escape from the bottom of the Mount (Jiu-Jitsu, engine jjElbowKnee, one step back = Guard bottom): frames an elbow against the mounter\'s knee, plants the near foot and on the impact frame 3 shrimps the hips out (held on 4), slides the knee in, shrimps again and closes the guard (guardBottom idle).',
     'The mounter, elbow-kneed: holds the mountTop idle until the impact frame 3 (the hips slide out from under him, held), posts, drops between the legs and postures in the guardTop idle.'),
    ('mountUpa', upa, 'victim', 'Upa', 'Jiu-Jitsu', 'mountBottom', 'guardTop', 'mountTop', 'guardBottom',
     'Upa from the bottom of the Mount (Jiu-Jitsu, engine jjUpa, to Guard top): traps the arm at the elbow, plants the feet and on the impact frame 3 bridges (held on 4), rolls after the mounter toward the camera and comes up kneeling inside his legs into the guardTop idle (mirrored).',
     'The mounter, bucked: holds the mountTop idle until the impact frame 3 (bucked up, posting, held), is thrown forward over the head, rolls onto the back toward the camera and wraps the legs round the escapee (guardBottom idle, mirrored).'),
    ('mountTakeTheBack', take_back, 'taker', 'Take the Back', 'everyone', 'mountTop', 'backControlTop', 'mountBottom', 'backControlBottom',
     'Take the Back from the top of the Mount: slides an arm under the far shoulder, shifts the hips back, then on the impact frame 3 hooks the shoulder and pulls (held on 4); the mounted fighter turns away onto the belly, the taker belts the chest, sits down and drags him back onto the hips as the hooks go in, settling in the backControlTop idle (v3).',
     'The mounted fighter, back taken: holds the mountBottom idle until the impact frame 3, turns away onto the side and the belly, is pulled up onto the knees with the back to the taker and dragged back onto the hips over three frames, settling in the backControlBottom idle (v3).'),
    ('guardStackPass', stack_pass, 'taker', 'Stack Pass', 'Jiu-Jitsu', 'guardTop', 'mountTop', 'guardBottom', 'mountBottom',
     'Stack Pass from the top of the Guard (Jiu-Jitsu, engine jjStackPass, to Mount top): scoops both arms under the legs, lifts and drives forward, and on the impact frame 3 stacks the guard player onto the shoulders (held on 4), pushes the folded legs aside and slides a knee across into the mountTop idle.',
     'The guard player, stacked: holds the guardBottom idle until the impact frame 3, is rolled up onto the shoulders with the knees to the face (held on 4), the legs are pushed aside and he is flattened into the mountBottom idle.'),
    ('guardSitUpSingle', sit_up_single, 'victim', 'Sit-Up to Single Leg', 'Wrestler', 'guardBottom', 'clinchHold', 'guardTop', 'clinchHeld',
     'Sit-Up to Single Leg from the bottom of the Guard (Wrestler, engine wrSitUpSingle, to the clinch): opens the legs, posts an elbow, sits up on the posted hand and reaches round the near leg, then on the impact frame 4 comes up on a knee with the leg locked (held on 5), drives up to the feet and settles in the clinchHold idle.',
     'The top fighter, single-legged: holds the guardTop idle until the impact frame 4 (the leg is grabbed and he tips back, held), comes up on a foot, hops back up onto the feet with the hands on the head and settles in the clinchHeld idle.'),
    ('guardSeatedArmDrag', seated_arm_drag, 'victim', 'Seated Arm Drag', 'Jiu-Jitsu', 'guardBottom', 'backControlTop', 'guardTop', 'backControlBottom',
     'Seated Arm Drag from the bottom of the Guard (Jiu-Jitsu, engine jjSeatedArmDrag, to Back Control top): grabs the wrist, sits up on a posted hand and on the impact frame 3 drags the arm across and reaches over the back (held on 4), climbs up the side behind the top fighter, turns and sits in behind with the hooks in (backControlTop idle).',
     'The top fighter, arm-dragged: holds the guardTop idle until the impact frame 3 (the arm is dragged across and he pitches forward, held), falls onto the hands, is pulled on past and sits back onto the dragger\'s hips into the backControlBottom idle.'),
    ('clinchStandingArmDrag', standing_arm_drag, 'taker', 'Standing Arm Drag', 'Jiu-Jitsu', 'clinchHold', 'backClinchHold', 'clinchHeld', 'backClinchHeld',
     'Standing Arm Drag from the clinch (Jiu-Jitsu, engine jjStandingArmDrag, to Back Clinch): grips the wrist, pulls the arm down and on the impact frame 3 drags it across and past (held on 4), steps in behind and locks the body lock (backClinchHold idle).',
     'The held fighter, arm-dragged: holds the clinchHeld idle until the impact frame 3 (the arm is dragged and he stumbles forward, held), is turned away and locked up from behind (backClinchHeld idle).'),
    ('backClinchSitToBack', sit_to_back, 'taker', 'Sit to Back Control', 'Jiu-Jitsu', 'backClinchHold', 'backControlTop', 'backClinchHeld', 'backControlBottom',
     'Sit to Back Control from the back clinch (Jiu-Jitsu, engine jjSitToBack): drops the hips and on the impact frame 3 sits down hard with the body lock (held on 4), pulling him back onto the hips as the hooks go in (backControlTop idle).',
     'The held fighter, sat down on: holds the backClinchHeld idle until the impact frame 3 (pulled back off balance, held), drops to a knee and is sat onto the hips (backControlBottom idle).'),
    ('backClinchMatReturn', mat_return, 'taker', 'Mat Return', 'Wrestler', 'backClinchHold', 'backControlTop', 'backClinchHeld', 'backControlBottom',
     'Mat Return from the back clinch (Wrestler, engine wrMatReturn): sinks the hips, lifts and on the impact frame 3 has him off the floor (held on 4), swings him down to the mat, drops to the knees and sits in behind with the hooks (backControlTop idle).',
     'The held fighter, returned to the mat: holds the backClinchHeld idle until the impact frame 3 (lifted off the floor, held), is swung down onto the knees and pulled onto the hips (backControlBottom idle).'),
    ('backClinchSitToGuard', sit_to_guard, 'victim', 'Sit to Guard', 'Jiu-Jitsu', 'backClinchHeld', 'guardBottom', 'backClinchHold', 'guardTop',
     'Sit to Guard from the back clinch (Jiu-Jitsu, engine jjSitToGuard): drops the hips, down to a knee and onto the seat, on the impact frame 4 turns in to face him (held on 5), lies back and closes the guard (guardBottom idle).',
     'The controller, sat out on: holds the backClinchHold idle until the impact frame 4 (the lock breaks and he is pulled forward, held), drops to a knee and into the guard (guardTop idle).'),
    ('backClinchShoulderSlip', shoulder_slip, 'victim', 'Shoulder Slip and Spin', 'Wrestler', 'backClinchHeld', 'clinchHold', 'backClinchHold', 'clinchHeld',
     'Shoulder Slip and Spin from the back clinch (Wrestler, engine wrShoulderSlip, to the clinch): drops a level, slips the shoulder out stepping away and on the impact frame 3 spins to face him (held on 4), pummels in to the clinchHold idle.',
     'The controller, slipped: holds the backClinchHold idle until the impact frame 3 (the lock slips open, held), squares up and is pummelled into the clinchHeld idle.'),
    ('backClinchStandingSwitch', standing_switch, 'victim', 'Standing Switch', 'Wrestler', 'backClinchHeld', 'backClinchHold', 'backClinchHold', 'backClinchHeld',
     'Standing Switch from the back clinch (Wrestler, engine wrStandingSwitch, roles reverse): posts a hand back on his thigh, sits out low reaching back between them, and on the impact frame 3 switches round behind him (held on 4), coming up with the body lock (backClinchHold idle).',
     'The controller, switched: holds the backClinchHold idle until the impact frame 3, when the arm is trapped and he is turned away (held), and ends locked up from behind (backClinchHeld idle).'),
]

IMP = {'backControlEscapeToTop': 4, 'backControlShoulderWalk': 4, 'guardSitUpSingle': 4, 'backClinchSitToGuard': 4}
LOF = {'mountTakeTheBack': 3, 'guardSeatedArmDrag': 7, 'backClinchSitToBack': 5, 'backClinchMatReturn': 7}
LAY_K, LAY_C = BKH['pair']['layering'], CLH['pair']['layering']
def pdx(*states):
    for pre, d in (('backControl', 14), ('guard', 12), ('backClinch', 12), ('clinch', 27)):
        if any(x.startswith(pre) for x in states): return d
    return 2
def lay0(lay):
    seg = lay.split(':')[0]
    return {'back': LAY_B, 'guard': LAY_G, 'bclinch': LAY_K, 'bclinchr': LAY_K, 'clinch': LAY_C, 'clinchr': LAY_C}.get(seg, LAY_M)

def run():
    out = []
    for name, fn, actor, move, who, a0, a1, h0, h1, intent, hit in MOVES:
        T, B, flipT, flipB, lay = fn()
        n = len(T); assert n == len(B) == len(flipB or B), (name, len(T), len(B)); I = IMP.get(name, IMPACT)
        e = [{'frame': i, 'type': 'startup' if i < I else 'active' if i == I else 'recovery'} for i in range(n)]
        e[I].update({'move': move, 'damage': 'none', 'effect': '%s -> %s (%s)' % (a0, a1, who), 'impactHold': 2})
        ev = {'rule': 'per-frame gameplay data per facing; frame %d is the impact, held on frame %d' % (I, I + 1), 'E': e, 'W': copy.deepcopy(e)}
        pair = {'rule': 'paired transition; preview layering by frame: ' + lay, 'partnerDx': pdx(a0, h0),
                'layering': lay0(lay), 'transitionLayering': lay}
        if lay.startswith('back:'): pair['legsOver'] = dict(BCT['pair']['legsOver'], untilFrame=int(lay.split(',')[0].split('-')[1]))
        elif name in LOF: pair['legsOverFrom'] = LOF[name]
        # the E-row fighter (taker side for back moves, mounter for take the back) is 'T'; actor state gets the base name
        tname, bname = (name + 'Hit', name) if actor == 'victim' else (name, name + 'Hit')
        tb, bb = (h0, a0) if actor == 'victim' else (a0, h0)
        tn, bn = (h1, a1) if actor == 'victim' else (a1, h1)
        texts = {name: intent, name + 'Hit': hit}
        for st, frames, start, end, flip in ((tname, T, tb, tn, flipT), (bname, B, bb, bn, flipB)):
            spec = load(D + start + '.json')
            extra = {'faceFlip': flip} if flip and any(flip) else None
            s = build(base(spec), st, frames, status=CAND.format('%s%s: %s -> %s' % (move, '' if st == name else ', partner side', start, end)), intent=texts[st],
                      pair=dict(pair, partner=tname if st == bname else bname, top='self' if st == tname else 'partner'),
                      clips={'rule': 'plays from %s; ends %s' % (start, end), st: {'frames': list(range(n)), 'fps': 10, 'next': end}},
                      events=ev if st == name else None, rmRule='per-frame step (screen px)', rotRule='quarter turns only', fx=None, extra=extra)
            if not extra: s.pop('faceFlip', None)
            save(stamp(s), D + st + '.json'); out.append(st)
    return out

if __name__ == '__main__':
    print(' '.join(run()))
