"""Balance-sheet group 8 escapes and turnovers (part 4 thread, 2026-12-23; homes ruled by Christopher 14:11 ET:
"Real homes, small engine change"). CANDIDATES v1, E/W, impact frame 3 held on 4 (impactHold 2).
Stand-Up, Upa and Elbow-Knee Escape reuse the approved 2026-12-02 clips (backControlStandUp, mountUpa, mountElbowKnee).
New here:
  backControlSitOut   Wrestling, Back Control bottom -> Guard top (engine shSitOut): posts the far hand, plants the near
                      foot, sits through and turns in on the impact, comes up on the knees inside the taker's legs; the
                      taker is driven back and closes the guard (guardBottom). No fx (position transition).
  backControlSwitch   Wrestling, Back Control bottom -> Back Control top (engine shSwitch): reaches back over the taker's
                      arm, hip-heists out on the impact and circles round behind him on his knees (v3.2, approved
                      Christopher 2026-12-28 13:18 ET); the pair swaps places (midpoint kept), so the engine swaps the
                      cells after shSwitch. No fx.
  (Lace Turn dropped, Christopher 2026-12-28: it starts from a face-down prone position the engine does not have and
  should not get; v1 Side Control and v2 Back Control clips removed.)
  sideControlLaceTurn Freestyle (REMOVED), Side Control top, position kept (stamina drain 8): laces both arms round the legs,
                      pries them up and over on the impact (hips turned up off the mat, exposure), lets them drop and
                      settles back across into the Side Control idle. Impact star in open space.
  (Gut Wrench dropped as Lace Turn, Christopher 2026-12-28 11:56 ET: face-down start; clips removed.)
  sideControlGutWrench Greco (REMOVED), Side Control top, position kept (6 dmg, drain 6): locks the hands round the waist, heaves
                      the hips up and turns him on the impact, dumps him back on the mat and settles. Impact star in open
                      space, dust where his back lands.
Rules: the target holds its idle until the impact frame; elbows band(a, e) with e <= a; arms clear of faces; quarter turns.
usage: python3 -I escapes8.py [name ...]"""
import copy, sys
sys.path.insert(0, '/mnt/project-files/hex-sprites/tools')
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
from gen import build, save, load
from approvals import stamp
from guardmoves import fr, F, band, D, GT, GB, MT, MB, fxrec, P
from backmoves import rng, base, BCT, BCB, LAY_B, LAY_G, SCT
SCB = load(D + 'sideControlBottom.json')
CAND = 'E/W candidate v1 2026-12-23 ({}), awaiting user approval; S/N to author'
IMPACT = 3
UPR = (0, 0, 0, True)
LAY_S = SCT['pair']['layering']
# lying leg poses for the Lace Turn (lying frame: local +x = sky, lower row = toward the head)
LACE = [P('lace-up-n', 32, 42, 43, 41, 53, 39, 'pointDR'), P('lace-up-f', 31, 42, 42, 41, 52, 38, 'pointDR'),   # laced legs lifted to the sky
        P('lace-over-n', 32, 42, 42, 37, 49, 30, 'pointDR'), P('lace-over-f', 31, 42, 41, 36, 48, 29, 'pointDR')]  # pried over toward his head

def sit_out():
    t, b, gt, gb = rng(BCT), rng(BCB), rng(GT), rng(GB)
    B = [b[0],
         F(b[0], an=band(-30, -70), af=band(30, 10), lean=(0, 2), expr='squint'),                                  # 1 posts the far hand behind the hip
         F(b[0], ln='kneel-near', lf='sitx-far', an=band(-30, -70), af=band(30, 10), bob=(11, 12, 11), lean=(1, 3), expr='squint'),  # 2 plants the near foot, hips lift
         F(fr(MT), rot=UPR, bob=(12, 12, 13), lean=(1, 2), ln='kneel-near', lf='kneel-far', an=band(-25, -40), af=band(-22, -36), root=(-12, 0), expr='squint'),  # 3 IMPACT: sits through and turns in to face him
         F(fr(MT), rot=UPR, bob=(12, 12, 13), lean=(1, 2), ln='kneel-near', lf='kneel-far', an=band(-25, -40), af=band(-22, -36), expr='squint'),
         F(gt[0], bob=(13, 13, 14), lean=(1, 3), an=band(-40, -70), af=band(-36, -66), root=(12, 0), expr='squint'),  # 5 drives into him on the knees
         F(gt[0], bob=(12, 12, 13), lean=(1, 3), an=band(-40, -76), af=band(-36, -74), root=(2, 0), expr='squint'),  # 6 settles inside the legs
         F(gt[0], bob=(11, 11, 12), lean=(1, 3), an=band(-40, -76), af=band(-38, -78)),                            # 7 postures
         gt[0], gt[1], gt[2], gt[3], gt[0], gt[1], gt[2], gt[3]]
    flipB = [True] * 3 + [False] * 13
    T = [t[0], t[1], t[2],
         F(t[0], lean=(1, 2), an=band(-50, -80), af=band(-46, -76), expr='pain'),                                 # 3 IMPACT: the hooks are lost, he is pulled forward
         F(t[0], lean=(1, 2), an=band(-50, -80), af=band(-46, -76), expr='pain'),
         F(t[0], ln='sitx-near', lf='sitx-far', lean=(-4, -10), an=band(-60, -110), af=band(-50, -100), expr='pain'),  # 5 driven back, still seated
         F(gb[0], an=band(-70, -140), af=band(-60, -130), expr='pain'),                                            # 6 falls onto the back (a quarter turn)
         F(gb[0], ln='hip-near', lf='hip-far', an=band(-50, -90), af=band(-44, -80), expr='squint'),               # 7 legs come round the waist
         gb[0], gb[1], gb[2], gb[3], gb[0], gb[1], gb[2], gb[3]]
    return T, B, None, flipB, 'back:0-2,sep:3-5,guardswap:6-'

R5, R6, R7, R8 = -1, 8, 15, 6   # screen path of the escapee round the far side (net 14 with -16 and +2)
def switch():
    """v2 (Christopher 2026-12-28: v1 "seems lacking"; the taker spun to give his back): the real switch. The escapee
    reaches back over the seat-belt arm and plants the hand inside the taker's thigh, then on the impact hip-heists out
    to the side; the arm over the shoulder is a lever and the taker is pulled forward and down onto his hands. The
    escapee swings round the far side and comes up behind him. The taker never turns: he ends seated in front facing E,
    the escapee seated behind facing E. The pair swaps places (escapee -14 px, taker +14 px on screen, midpoint kept), so
    the engine swaps their cells at wiring (as Berimbolo)."""
    # v3 (Christopher 2026-12-28 12:23 ET: "overly simplified, there shouldnt just be a position swap"): the travel round
    # him is animated in stages (out, over his back, round, down behind) while he is levered down onto his hands and fights
    # back up; smaller root steps per frame
    t, b = rng(BCT), rng(BCB)
    KN = lambda **k: F(fr(MT), rot=UPR, ln='kneel-near', lf='kneel-far', **k)
    B = [b[0],
         F(b[0], an=band(70, 40), af=band(-40, -70), expr='squint'),                                               # 1 reaches back over the seat-belt arm
         F(b[0], lean=(-1, -2), an=band(60, 30), af=band(30, 10), expr='squint'),                                  # 2 hand inside his thigh, far hand posted
         KN(bob=(12, 12, 13), lean=(1, 2), an=band(50, 20), af=band(60, 30), root=(-16, 0), expr='squint'),        # 3 IMPACT: hip heist out to the side, both arms levering back on his shoulder
         KN(bob=(12, 12, 13), lean=(1, 2), an=band(50, 20), af=band(60, 30), expr='squint'),
         F(fr(MT), rot=(0, 0, -2, True), ln='kneel-near', lf='kneel-far', bob=(12, 12, 13), lean=(2, 5), an=band(-50, -80), af=band(-46, -76), root=(R5, 0), expr='squint'),  # 5 turns to circle round the far side of him, a hand on his back
         F(fr(MT), rot=(0, 0, -3, True), ln='kneel-near', lf='kneel-far', bob=(12, 12, 13), lean=(2, 5), an=band(-50, -80), af=band(-46, -76), root=(R6, 0), expr='squint'),  # 6 on the knees behind him (far side), circling
         F(fr(MT), rot=(0, 0, -2, True), ln='kneel-near', lf='kneel-far', bob=(12, 12, 13), lean=(2, 5), an=band(-56, -86), af=band(-52, -82), root=(R7, 0), expr='squint'),  # 7 comes round to his back and turns to face it
         KN(bob=(11, 11, 12), lean=(1, 3), an=band(-66, -96), af=band(-60, -90), root=(R8, 0), expr='squint'),     # 8 squares up behind, arms round the chest
         F(t[0], lean=(2, 5), an=band(-70, -100), af=band(-66, -96), root=(2, 0), expr='squint'),                 # 9 sits in behind
         F(t[0], lean=(1, 4), an=band(-66, -106), af=band(-62, -100), expr='squint'),                              # 10 hooks in
         t[0], t[1], t[2], t[3], t[0]]
    T = [t[0], t[1], t[2],
         F(t[0], lean=(4, 10), ln='sitx-near', lf='sitx-far', an=band(-60, -90), af=band(-56, -86), root=(2, 0), expr='pain'),  # 3 IMPACT: levered forward, the grip broken
         F(t[0], lean=(4, 10), ln='sitx-near', lf='sitx-far', an=band(-60, -90), af=band(-56, -86), expr='pain'),
         F(b[0], lean=(7, 16), an=band(0, -5), af=band(2, -3), root=(4, 0), expr='pain'),                         # 5 folded forward, hands posted on the mat
         F(b[0], lean=(7, 16), an=band(0, -5), af=band(2, -3), root=(3, 0), expr='pain'),                         # 6 pinned down under the weight on his back
         F(b[0], lean=(4, 9), an=band(-10, -20), af=band(-8, -18), root=(3, 0), expr='pain'),                     # 7 pushes up off the hands
         F(b[0], lean=(2, 4), an=band(-30, -60), af=band(-34, -66), root=(2, 0), expr='pain'),                    # 8 sits back up, the man now behind him
         F(b[0], expr='pain'),
         b[1], b[2], b[3], b[0], b[1], b[2]]
    return T, B, None, [True] * 5 + [False] * 2 + [True] * 9, 'back:0-2,sep:3-4,round:5-6,backswap:7-'

def lace_turn():
    t, b = rng(SCT), rng(SCB)
    T = [t[0],
         F(t[0], an=band(-40, -80), af=band(-36, -76), root=(-4, 0)),                                              # 1 slides back toward the legs
         F(t[0], an=band(36, 16), af=band(32, 12), root=(-5, 0)),                                                    # 2 laces the arms round the ankles
         F(t[0], rot=(90, -10, -2, False), an=band(56, 30), af=band(52, 26), expr='squint'),                       # 3 IMPACT: pries the legs up and over
         F(t[0], rot=(90, -10, -2, False), an=band(56, 30), af=band(52, 26), expr='squint'),
         F(t[0], an=band(36, 16), af=band(32, 12)),                                                                  # 5 lets the legs drop
         F(t[0], an=band(-60, -110), af=band(-56, -106), root=(5, 0)),                                             # 6 slides back across his chest
         F(t[0], root=(4, 0)), t[2], t[3], t[0], t[1], t[2], t[3], t[0], t[1]]
    B = [b[0], b[1],
         F(b[0], ln='lace-up-n', lf='lace-up-f'),                                                                  # 2 the laced legs are lifted (he has not been hit yet)
         F(b[0], rot=(270, 10, -3, True), ln='lace-over-n', lf='lace-over-f', an=band(-50, -90), af=band(-44, -80), expr='pain'),  # 3 IMPACT: pried over, hips off the mat
         F(b[0], rot=(270, 10, -3, True), ln='lace-over-n', lf='lace-over-f', an=band(-50, -90), af=band(-44, -80), expr='pain'),
         F(b[0], ln='lace-up-n', lf='lace-up-f', expr='pain'),                                                     # 5 the legs come down
         F(b[0], expr='pain'),
         b[3], b[0], b[1], b[2], b[3], b[0], b[1], b[2], b[3]]
    return T, B, None, None, 'side:0-'

def lace_turn_back():
    """v2 (Christopher 2026-12-28 "fix it": in Side Control he is already on his back, so the v1 turn achieved nothing):
    from Back Control top, where the man has his back to the taker: the taker reaches down and laces the ankles, then on
    the impact rolls back and takes him over onto his back, legs pried up (back exposure), rolls up again into the hooks."""
    t, b, gb = rng(BCT), rng(BCB), rng(GB)
    T = [t[0],
         F(t[0], lean=(2, 6), an=band(-40, -60), af=band(-36, -56)),                                               # 1 reaches down his legs
         F(t[0], lean=(1, 4), an=band(-50, -70), af=band(-46, -66), expr='squint'),                                # 2 laces the ankles, sits back
         F(gb[0], ln='hip-near', lf='hip-far', an=band(-40, -60), af=band(-36, -56), expr='squint'),               # 3 IMPACT: rolls back (a quarter turn), the laced legs pulled over
         F(gb[0], ln='hip-near', lf='hip-far', an=band(-40, -60), af=band(-36, -56), expr='squint'),
         F(t[0], lean=(-2, -5), an=band(-60, -100), af=band(-56, -96), expr='squint'),                             # 5 rolls back up, arms round the waist
         F(t[0], lean=(-1, -2), expr='squint'),
         t[1], t[2], t[3], t[0], t[1], t[2], t[3], t[0], t[1]]
    B = [b[0], b[1], b[2],
         F(fr(MB), rot=(270, 10, 8, False), ln='lace-over-n', lf='lace-over-f', an=band(-50, -90), af=band(-44, -80), expr='pain'),  # 3 IMPACT: turned onto his back, legs pried up over him
         F(fr(MB), rot=(270, 10, 8, False), ln='lace-over-n', lf='lace-over-f', an=band(-50, -90), af=band(-44, -80), expr='pain'),
         F(b[0], lean=(-2, -4), an=band(-30, -70), af=band(-34, -76), expr='pain'),                                # 5 rolled back up to sitting
         F(b[0], expr='pain'),
         b[3], b[0], b[1], b[2], b[3], b[0], b[1], b[2], b[3]]
    return T, B, None, [True] * 3 + [False] * 2 + [True] * 11, 'back:0-2,lace:3-4,back:5-'

def gut_wrench():
    t, b = rng(SCT), rng(SCB)
    T = [t[0],
         F(t[0], an=band(-120, -170), af=band(-110, -165)),                                                        # 1 arms under the far side
         F(t[0], an=band(-140, -175), af=band(-130, -170), lean=(-1, 2)),                                          # 2 locks the hands round the waist
         F(t[0], rot=(90, -10, -2, False), an=band(-150, -178), af=band(-140, -175), expr='squint'),  # 3 IMPACT: heaves and turns him
         F(t[0], rot=(90, -10, -2, False), an=band(-150, -178), af=band(-140, -175), expr='squint'),
         F(t[0], rot=(90, -10, 2, False), an=band(-110, -170), af=band(-100, -165)),                  # 5 drives him back down
         F(t[0], an=band(-100, -175), af=band(-95, -170)),
         t[1], t[2], t[3], t[0], t[1], t[2], t[3], t[0], t[1]]
    B = [b[0], b[1], b[2],
         F(b[0], rot=(270, 10, -5, True), an=band(-50, -90), af=band(-44, -80), expr='pain'),    # 3 IMPACT: hips heaved off the mat, turned
         F(b[0], rot=(270, 10, -5, True), an=band(-50, -90), af=band(-44, -80), expr='pain'),
         F(b[0], an=band(-60, -150), af=band(-40, -100), expr='pain'),                                             # 5 dumped back on the mat
         F(b[0], expr='pain'),
         b[3], b[0], b[1], b[2], b[3], b[0], b[1], b[2], b[3]]
    return T, B, None, None, 'side:0-'

# name, fn, actor, move, who, a0, a1, h0, h1, intent, hit, fx (star, dust) or None, damage
MOVES = [
    ('backControlSitOut', sit_out, 'victim', 'Sit-Out', 'Wrestling', 'backControlBottom', 'guardTop', 'backControlTop', 'guardBottom',
     'Sit-Out from the bottom of Back Control (Wrestling, engine shSitOut, lands in the Guard on top): posts the far hand behind the hip, plants the near foot and lifts the hips, then on the impact frame 3 sits through and turns in to face the taker (held on 4), drives into him on the knees and postures in the guardTop idle.',
     'The taker, sat out on: holds the backControlTop idle until the impact frame 3 (the hooks are lost and he is pulled forward, held), is driven back, falls onto his back and wraps the legs round the waist into the guardBottom idle.', None, 'none'),
    ('backControlSwitch', switch, 'victim', 'Switch', 'Wrestling', 'backControlBottom', 'backControlTop', 'backControlTop', 'backControlBottom',
     'Switch from the bottom of Back Control (Wrestling, engine shSwitch, takes the back) v2: reaches back over the taker\'s seat-belt arm and plants the hand inside his thigh, then on the impact frame 3 hip-heists out to the side, the arm levering his shoulder (held on 4), swings round the far side of him and comes up behind with the arms round his chest and the hooks in (backControlTop idle, facing E; the pair has swapped places).',
     'The taker, switched (v2): holds the backControlTop idle until the impact frame 3, is levered forward and the grip breaks (held), is broken down onto his hands, sits back up with the man now behind him and settles into the backControlBottom idle, still facing E.', None, 'none'),
]

def run(only=None):
    out = []
    for name, fn, actor, move, who, a0, a1, h0, h1, intent, hit, fx, dmg in MOVES:
        if only and name not in only: continue
        T, B, flipT, flipB, lay = fn()
        n = len(T); assert n == len(B) == 16, (name, len(T), len(B))
        e = [{'frame': i, 'type': 'startup' if i < IMPACT else 'active' if i == IMPACT else 'recovery'} for i in range(n)]
        e[IMPACT].update({'move': move, 'damage': dmg, 'effect': '%s -> %s (%s)' % (a0, a1, who), 'impactHold': 2})
        ev = {'rule': 'per-frame gameplay data per facing; frame %d is the impact, held on frame %d' % (IMPACT, IMPACT + 1), 'E': e, 'W': copy.deepcopy(e)}
        side = lay.startswith('side')
        pair = {'rule': 'paired %s; preview layering by frame: %s' % ('Side Control attack, position kept' if side else 'Back Control escape', lay),
                'partnerDx': 4 if side else 14, 'layering': LAY_S if side else LAY_B, 'transitionLayering': lay}
        if side: pair['topBehind'] = True
        else: pair['legsOver'] = dict(BCT['pair']['legsOver'], untilFrame=2)
        if name == 'backControlSwitch': pair['throwerOverFrames'] = list(range(5, 16))   # preview: the escapee (W) goes round the far side and is then the one behind
        tname, bname = (name + 'Hit', name) if actor == 'victim' else (name, name + 'Hit')
        tb, bb = (h0, a0) if actor == 'victim' else (a0, h0)
        tn, bn = (h1, a1) if actor == 'victim' else (a1, h1)
        texts = {name: intent, name + 'Hit': hit}
        fxT = None
        if fx:
            star, land = fx
            d = {IMPACT: [('hitStar', list(star))], IMPACT + 1: [('hitStar', list(star))]}
            if land: d[land] = [('puff', [60, 62])]
            fxT = fxrec(d, 'impact star in open space above the pair on the impact frame and its hold' + ('; a puff of dust where his back lands' if land else ''), top=True)
        for st, frames, start, end, flip in ((tname, T, tb, tn, flipT), (bname, B, bb, bn, flipB)):
            spec = load(D + start + '.json')
            extra = {'faceFlip': flip} if flip and any(flip) else None
            bs = base(spec)
            bs['legs']['poses'] += copy.deepcopy(LACE)
            s = build(bs, st, frames, status=CAND.format('%s%s: %s -> %s' % (move, '' if st == name else ', partner side', start, end)), intent=texts[st],
                      pair=dict(pair, partner=tname if st == bname else bname, top='self' if st == tname else 'partner'),
                      clips={'rule': 'plays from %s; ends %s' % (start, end), st: {'frames': list(range(n)), 'fps': 10, 'next': end}},
                      events=ev if st == name else None, rmRule='per-frame step (screen px)', rotRule='quarter turns only',
                      fx=fxT if st == name else None, extra=extra)
            if not extra: s.pop('faceFlip', None)
            if name == 'backControlSwitch' and st == name: s.setdefault('overlays', {})['noLagFrames'] = [5, 6, 7, 8]   # no hair lag across the turn round him
            s.pop('approved', None)
            if side or st == 'backControlSitOutHit': s['cell'] = {'size': 96}   # the lying taker's hair passes the 64 px frame
            save(stamp(s), D + st + '.json'); out.append(st)
    return out

if __name__ == '__main__':
    print(' '.join(run(sys.argv[1:] or None)))
