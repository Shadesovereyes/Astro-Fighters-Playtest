"""Balance sheet v1 group 9: control holds (2026-12-28). Study: /mnt/project-files/balance-sheet/control-holds-study-v1.md.

Zero-damage positional controls. Each row is a paired clip that starts on the idle of its real position, sets the hold on
the impact frame and ends on a short loop. States hold<Row> (the user, Pair A, drawn E) and hold<Row>Hit (the receiver, W).
Built on the subs_sheet.py machinery; render with SHEET=holds_sheet.py tools/subs_pipeline.sh <Row>.

usage: python3 holds_sheet.py <Row> [...]"""
import sys
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
import subs_sheet as S
from subs_sheet import (F, Pair, band, BCT, BCB, BCT0, BCLAY, PDX, grip, lp, own_arm, strain, clasp_far, MTOP, MBOT, MLAY,
                        SCTOP, SCBOT, SCLAY, NST, NSB, NST0, NSLAY,
                        FHTOP3, FHLAY, wrap, fhl_start, THROAT_FH)
from throws_sheet import T, U, HT0, FHBOT, LAPEL, SLEEVE

S.CT.BEND = True                  # rigid trunk tilted at the hip in every hold (renderer lean.bend 'hip')
HOLDS = {}


def hold(row, name, pos, order, spot='plain', dx=None, **xpair):
    """register a builder: fn(p) fills the pair and returns (impact frame, hold frames, user fx)"""
    def deco(fn):
        def run():
            S.CT.BEND = row != 'ChinStrap'     # the front headlock keeps its approved flat back
            p = Pair(row); act, loop, afx = fn(p); S.HOLD[row] = loop
            return p.a, p.b, act, name, afx
        S.SUBS[row] = run; S.INTENT[row] = fn.__doc__; S.SPOT[row] = (pos, 'top', order, spot)
        S.XPAIR[row] = xpair; PDX[row] = dx; HOLDS[row] = run
        return fn
    return deco


def shift(idle, k, db=0, dl=0, **o):
    f = idle(k % 4)
    return F(f, bob=tuple(v + db for v in f['bob']), lean=(f['lean'][0], f['lean'][1] + dl), **o)


# ------------------------------------------------ Back Control --------------------------------------------------------
# User points are in his own upright frame; receiver points in his (facing +x). The receiver's belly front is x 38.
HOOKS = dict(BCT0['pair']['legsOver'], fromFrame=0)
BC = dict(dx=BCT0['pair']['partnerDx'], legsOver=HOOKS)


@hold('Seatbelt', 'Seatbelt', 'BackControl', BCLAY, **BC)
def seatbelt(p):
    """Seatbelt (Jiu-Jitsu; over-under control from Back Control), v1: he leans away and pries the arms open. The user's
    near arm goes up and over his near shoulder while the far arm stays under his far armpit; the chest follows him. The
    over arm drops diagonally across his chest and the far hand locks its wrist at the sternum. IMPACT: the user sits
    back and hauls him tight, back glued to chest, head beside his. Hold: he strains forward, is pulled back in."""
    under = lambda y=30: p.hand('a', 'af', 'b', lp(p.b[-1], (37, y)), bend=1, label='under the far armpit')
    over = lambda dy=0: (p.hand('a', 'an', 'b', lp(p.b[-1], (37, 30 + dy)), bend=1, label='over the shoulder to the sternum'), clasp_far(p, 10))
    pry = lambda: (grip(p, 'b', 'an', 'a', 'an', off=(-3, 3), label='pries at the wrist'), grip(p, 'b', 'af', 'a', 'an', off=(-5, 3), label='pries 2'))
    p.add(shift(BCT, 0), shift(BCB, 0))
    # 1 he leans forward out of the grip, hands reaching for the mat; the user's near arm is stripped off
    p.add(shift(BCT, 1, 0, 1, an=band(-40, -70)), shift(BCB, 1, 0, 5, an=band(-50, -70), af=band(-55, -80))); under()
    # 2-3 the near arm swings up and over his near shoulder, the user's chest chasing his back
    p.add(shift(BCT, 2, -1, 3, an=band(-120, -135)), shift(BCB, 2, 0, 7, an=band(-45, -60), af=band(-50, -70))); under()
    p.add(shift(BCT, 3, -2, 6, an=band(-105, -110)), shift(BCB, 3, 0, 7, an=band(-45, -60), af=band(-50, -70), expr='squint')); under(); p.hand('a', 'an', 'b', lp(p.b[-1], (33, 23)), bend=1, label='over his shoulder')
    # 4 it drops across the chest, 5 the far hand locks the wrist
    p.add(shift(BCT, 0, -1, 6), shift(BCB, 0, 0, 5, an=band(-50, -90), af=band(-55, -95), expr='squint')); under(); p.hand('a', 'an', 'b', lp(p.b[-1], (37, 27)), bend=1, label='across the chest')
    p.add(shift(BCT, 1, -1, 5), shift(BCB, 1, 0, 4, expr='squint')); over()
    # 6 IMPACT hauls him back; 7 held; 8-10 he strains forward and is pulled in again
    for k, (db, dl, bl, ex) in enumerate([(0, -6, -6, 'pain'), (0, -5, -5, 'pain'), (0, -1, 0, 'squint'), (0, 0, 1, 'squint'), (0, -3, -3, 'pain')]):
        p.add(shift(BCT, k, db, dl), shift(BCB, k, 0, bl, expr=ex)); over(); pry()
    strain(p, p.row, (46, 24), [6, 7])
    return 6, [8, 9, 10], {}


def tri_legs(p, far, near):
    """leg poses of a triangle stage: far = the shin that crosses his belly, near = the leg that locks over its ankle"""
    for side, (hip, knee, ankle, foot) in (('lf', far), ('ln', near)):
        fr = p.a[-1]
        if isinstance(hip, str): fr[side] = hip; continue
        nm = p.pose_name('a', side)
        S.NEW_A.append({'name': nm, 'construction': 'band', 'hipX': hip[0], 'hipRow': hip[1], 'kneeX': knee[0], 'kneeRow': knee[1], 'ankle': list(ankle), 'foot': foot})
        fr[side] = nm


HN, HF = (33, 52), (31, 52)
K_ = lambda n: (n, 0, 0, 0)
TRI = dict(cross=(HF, (47, 41), (54, 42), 'levelR'), up=(HN, (46, 41), (56, 36), 'pointUR'), chop=(HN, (49, 42), (55, 47), 'pointDR'),
           lock=(HN, (52, 43), (43, 50), 'pointDL'), squeeze=(HN, (51, 42), (41, 48), 'pointDL'))


@hold('BodyTriangle', 'Body Triangle', 'BackControl', BCLAY, **BC)
def bodytriangle(p):
    """Body Triangle (Jiu-Jitsu; leg figure-four round the waist from Back Control), v1: the far hook comes out and its
    shin is laid high across his belly; the user's near hand reaches down and pulls the ankle through. The near leg swings
    up over it and chops down, the crook of the knee closing on the shin, the near foot tucked back behind his hip.
    IMPACT: knees pinch, the hips drive in and his belly folds round the shin. Hold: squeeze pulses, hands at the shin."""
    chest = lambda: p.hand('a', 'af', 'b', lp(p.b[-1], (37, 27)), bend=1, label='far arm keeps the chest')
    pull = lambda: p.hand('a', 'an', 'b', lp(p.b[-1], (39, 36)), bend=1, label='pulls the ankle through')
    push = lambda: (own_arm(p, 'b', 'an', (38, 41), 1), own_arm(p, 'b', 'af', (40, 40), 1))
    p.add(shift(BCT, 0), shift(BCB, 0))
    p.add(shift(BCT, 1, 0, -1), shift(BCB, 1, 0, 0)); tri_legs(p, TRI['cross'], K_('hook-near'))
    p.add(shift(BCT, 2, 0, 2), shift(BCB, 2, 0, 0, expr='squint')); tri_legs(p, TRI['cross'], K_('hook-near')); chest(); pull()
    p.add(shift(BCT, 3, 0, -4), shift(BCB, 3, 0, -1, expr='squint')); tri_legs(p, TRI['cross'], TRI['up'])
    p.add(shift(BCT, 0, 0, -3), shift(BCB, 0, 0, 0, expr='squint')); tri_legs(p, TRI['cross'], TRI['chop'])
    p.add(shift(BCT, 1, 0, 0), shift(BCB, 1, 0, 1, expr='squint')); tri_legs(p, TRI['cross'], TRI['lock'])
    for k, (dl, bl, st, ex) in enumerate([(3, 4, 'squeeze', 'pain'), (3, 4, 'squeeze', 'pain'), (1, 2, 'lock', 'pain'), (2, 3, 'squeeze', 'pain'), (3, 4, 'squeeze', 'pain')]):
        p.add(shift(BCT, k, 0, dl), shift(BCB, k, 0, bl, expr=ex)); tri_legs(p, TRI['cross'], TRI[st]); chest(); push()
    strain(p, p.row, (54, 32), [6, 7])
    return 6, [8, 9, 10], {}


RIDE = dict(lace=(HN, (46, 45), (53, 49), 'pointDR'), hook=(HN, (46, 45), (56, 46), 'pointDR'), lift=(HN, (46, 43), (57, 41), 'levelR'), stretch=(HN, (46, 42), (58, 38), 'pointUR'))


@hold('LegRide', 'Leg Ride', 'BackControl', BCLAY, **BC)
def legride(p):
    """Leg Ride (Catch; grapevine from Back Control), v1: the arms drop to a tight waist lock, the near leg laces inside
    his near leg and the foot hooks over the shin. IMPACT: the user lies back, loads his hips and extends: his near leg is
    lifted and stretched straight in open space while the far hook holds the other leg down, so he cannot base or stand.
    Hold: he tries to pull the leg back in and it is stretched again."""
    waist = lambda: (p.hand('a', 'an', 'b', lp(p.b[-1], (38, 36)), bend=1, label='waist lock'), clasp_far(p, 8))
    def his(knee, ankle, foot='levelR'):
        nm = p.pose_name('b', 'ln')
        S.NEW_B.append({'name': nm, 'construction': 'band', 'hipX': 33, 'hipRow': 52, 'kneeX': knee[0], 'kneeRow': knee[1], 'ankle': list(ankle), 'foot': foot}); p.b[-1]['ln'] = nm
    post = lambda: (own_arm(p, 'b', 'an', (24, 49), 1), own_arm(p, 'b', 'af', (26, 49), 1))
    p.add(shift(BCT, 0), shift(BCB, 0))
    p.add(shift(BCT, 1, 0, 0), shift(BCB, 1, 0, 1)); waist()
    p.add(shift(BCT, 2, 0, 1), shift(BCB, 2, 0, 1, expr='squint')); waist(); tri_legs(p, K_('hook-far'), RIDE['lace']); his((42, 49), (50, 54))
    p.add(shift(BCT, 3, 0, 0), shift(BCB, 3, 0, 1, expr='squint')); waist(); tri_legs(p, K_('hook-far'), RIDE['hook']); his((43, 49), (52, 52))
    p.add(shift(BCT, 0, 0, 1), shift(BCB, 0, 0, 2, expr='squint')); waist(); tri_legs(p, K_('hook-far'), RIDE['hook']); his((43, 49), (52, 51))
    for k, (dl, bl, st, kn, an) in enumerate([(-7, -5, 'stretch', (43, 46), (54, 40)), (-7, -5, 'stretch', (43, 46), (54, 40)), (-5, -3, 'lift', (43, 47), (54, 44)),
                                           (-6, -4, 'lift', (43, 47), (54, 43)), (-7, -5, 'stretch', (43, 46), (54, 40))]):
        p.add(shift(BCT, k + 1, 0, dl), shift(BCB, k + 1, 0, bl, expr='pain')); waist(); tri_legs(p, K_('hook-far'), RIDE[st]); his(kn, an, 'pointUR' if st == 'stretch' else 'levelR')
    strain(p, p.row, (60, 30), [5, 6])
    return 5, [7, 8, 9], {}


# ------------------------------------------------ ground pins ---------------------------------------------------------
# The man on his back is drawn unsnapped (rot dy 15 puts his back on row 63); in his frame +x is the sky, -y is toward his
# head, +y toward his feet.
def posed(p, who, **legs):
    """explicit leg poses on the last frame: ln / lf = (hip, knee, ankle, foot) or an idle pose name"""
    fr, new = ((p.a, S.NEW_A) if who == 'a' else (p.b, S.NEW_B)); fr = fr[-1]
    for side, q in legs.items():
        if isinstance(q, str): fr[side] = q; continue
        hip, knee, ankle, foot = q; nm = p.pose_name(who, side)
        new.append({'name': nm, 'construction': 'band', 'hipX': hip[0], 'hipRow': hip[1], 'kneeX': knee[0], 'kneeRow': knee[1], 'ankle': list(ankle), 'foot': foot})
        fr[side] = nm


def lying(idle, k, dy=0, roll=0, **o): return F(idle(k % 2), **{'rot': (270, 10, 15 + dy, False), 'lean': (0, roll), **o})
def bridge(p, h, sc=False):
    """the man on his back bridges h px on the last frame: hips up, shoulders and planted feet stay on the mat"""
    fb = p.b[-1]; fb['rot'] = (270, 10, 15 - h, False); fb['lean'] = (0, fb['lean'][1] - h)
    kn = (44, 42) if sc else (41, 39)
    posed(p, 'b', ln=((32, 42), (kn[0] - h // 2, 48), (36 - h, 57), 'pointDL'), lf=((31, 42), (kn[1] - h // 2, 48), (35 - h, 57), 'pointDL'))


def kneeling(k, db=0, dl=0, **o):
    """upright on the knees (the Mount top's own frame: its outfit layers sit on the hips; a turned-up Side Control frame's do not)"""
    return F(MTOP(k % 4), **{**dict(bob=(10 + db, 10 + db, 11 + db), lean=(0, 4 + dl), an=SCTOP(0)['an'], af=SCTOP(0)['af']), **o})
def dust(p, k, *xs): return {k: [('puff', (x, 62)) for x in xs], k + 1: [('speck', (x + (4 if x > 32 else -2), 60)) for x in xs]}


KG = dict(near=(HN, (43, 49), (46, 57), 'levelR'), far=(HF, (24, 55), (15, 57), 'levelL'), slide=(HN, (42, 53), (50, 58), 'levelR'), seat=36,
          arm=[band(-95, -100), band(-100, -115), band(-105, -125)])


@hold('KesaGatame', 'Kesa Gatame', 'SideControl', SCLAY, {'fromFrame': 2}, dx=4)
def kesagatame(p):
    """Kesa Gatame (Judo; scarf hold from Side Control), v1: the user catches the arm framing at the neck and posts up on
    the knees with it, then sits through beside his ribs, legs split front and back as a base. The near arm goes round
    behind his head, the far arm hugs his trapped arm to the chest. IMPACT: the hip drops, the weight comes on his ribs
    and his head is pulled up off the mat. Hold: he bridges and kicks, the user rides it and settles again."""
    scarf = lambda: p.hand('a', 'an', 'b', (30, 15), bend=1, label='arm round the head')
    trap = lambda: grip(p, 'a', 'af', 'b', 'an', label='his arm at the chest')
    def sit(k, near, seat, db=0, dl=0, dy=0, roll=0, arm=0, expr='squint'):
        p.add(kneeling(k, db, dl), lying(SCBOT, k, 0, roll, expr=expr, an=KG['arm'][arm])); bridge(p, dy, True)
        p.place_a((32, 52), p.pt_b((32, seat))); posed(p, 'a', ln=near, lf=KG['far'])
    p.add(F(SCTOP(0)), lying(SCBOT, 0))
    p.add(F(SCTOP(1)), lying(SCBOT, 1, expr='squint')); p.hand('b', 'an', 'a', (33, 19), label='frame'); grip(p, 'a', 'an', 'b', 'an', label='catches the wrist')
    p.add(kneeling(2, 0, 2, root=(-6, 0)), lying(SCBOT, 0, an=KG['arm'][0], expr='squint')); grip(p, 'a', 'an', 'b', 'an'); trap()
    sit(3, KG['slide'], 38, 0, -2, arm=1); trap(); p.a[-1]['an'] = band(-38, -62)
    sit(0, KG['near'], KG['seat'], 0, 4, arm=1); trap(); scarf()
    sit(1, KG['near'], KG['seat'], -2, 3, arm=1); trap(); scarf()
    for k, (db, dl, dy, roll, ex) in enumerate([(2, 10, 0, 5, 'pain'), (2, 10, 0, 5, 'pain'), (0, 7, 3, 5, 'pain'), (1, 9, 1, 5, 'pain'), (2, 10, 0, 5, 'pain')]):
        sit(k, KG['near'], KG['seat'], db, dl, dy, roll, 2, ex); trap(); scarf()
    return 6, [8, 9, 10], dust(p, 6, 8, 46)


TS = dict(knees=((33, 42), (43, 37), (45, 49), 'pointDR'), kneesf=((31, 42), (42, 38), (44, 50), 'pointDR'))


@hold('TateShiho', 'Tate Shiho Gatame', 'Mount', MLAY, {}, dx=2)
def tateshiho(p):
    """Tate Shiho Gatame (Judo; four-corner hold from the Mount), v1: he pushes at the chest. The user clears the hands,
    walks the knees up high beside his ribs, reaches round behind his neck and folds down. IMPACT: chest drops on chest,
    head beside his, arms locked round the neck, knees clamped at his armpits. Hold: he bridges, the user rides it flat."""
    p.add(F(MTOP(0)), lying(MBOT, 0))
    p.add(shift(MTOP, 1, 0, 2), lying(MBOT, 1, expr='squint')); grip(p, 'a', 'an', 'b', 'an', label='clears the hand')
    p.add(shift(MTOP, 2, 0, 5, root=(3, 0)), lying(MBOT, 0, expr='squint', an=band(-100, -150), af=band(-95, -150))); grip(p, 'a', 'an', 'b', 'an'); grip(p, 'a', 'af', 'b', 'af')
    p.add(shift(MTOP, 3, 1, 10, root=(2, 0)), lying(MBOT, 1, expr='squint', an=band(-120, -165), af=band(-115, -165))); p.hand('a', 'an', 'b', (33, 14), bend=1, label='reaches round the neck'); p.hand('a', 'af', 'b', (35, 15), bend=1)
    for k, (dy, hy, ex) in enumerate([(-4, 0, 'squint'), (0, 0, 'pain'), (0, 0, 'pain'), (-3, 3, 'pain'), (-1, 1, 'pain'), (0, 0, 'pain')]):
        p.add(F(SCTOP(k % 4), rot=(90, -10, 1 + dy, False), root=(0, 0)), lying(MBOT, k, 0, 0, expr=ex, an=band(-20, -60), af=band(-15, -50))); bridge(p, hy)
        if k == 0: p.a[-1]['root'] = (-9, 0); p.oa = (p.oa[0] - 9, p.oa[1])
        posed(p, 'a', ln=TS['knees'], lf=TS['kneesf'])
        p.hand('a', 'an', 'b', (30, 15), bend=1, label='round the neck'); p.hand('a', 'af', 'b', (31, 14), bend=1)
    return 5, [7, 8, 9], dust(p, 5, 6, 54)


KS = dict(legs=[((33, 42), (38, 48), (43, 54), 'toe30k'), ((31, 42), (35, 48), (41, 55), 'toe30k')])
NSM = {k: v for k, v in NST0['pair']['mountLayering'].items() if k not in ('fromFrame', 'order')}


@hold('KamiShiho', 'Kami Shiho Gatame', 'NorthSouth', NSLAY, NSM, dx=NST0['pair']['partnerDx'])
def kamishiho(p):
    """Kami Shiho Gatame (Judo; upper four-corner hold from North-South), v1: he frames and lifts the user's chest. The user
    raises the hips, slides both arms under his shoulders and takes the belt on each side. IMPACT: the legs shoot back,
    the hips drop to the mat and the chest flattens him. Hold: he bridges and pedals, the belt grip pulls him back down."""
    belt = lambda y=40: (p.hand('a', 'an', 'b', (37, y), bend=1 if y < 40 else -1, label='belt'), p.hand('a', 'af', 'b', (39, y), bend=1 if y < 40 else -1, label='belt 2'))
    top = lambda k, dy=0, dl=0, **o: F(NST(k % 4), rot=(270, 10, 1 + dy, False), lean=(0, 7 + dl), **o)
    p.add(top(0), lying(NSB, 0))
    p.add(top(1, -3, -2), lying(NSB, 1, an=band(-85, -100), af=band(-80, -95)))
    p.add(top(2, -5, -4, an=band(-60, -110), af=band(-55, -105)), lying(NSB, 0, an=band(-80, -95), af=band(-75, -90)))
    p.add(top(3, -4, -2), lying(NSB, 1, an=band(-60, -80), af=band(-55, -75))); belt(34)
    p.add(top(0, -3, 0), lying(NSB, 0)); belt()
    for k, (dy, hy, sprawl) in enumerate([(1, 0, 1), (1, 0, 1), (-2, 3, 1), (0, 1, 1), (1, 0, 1)]):
        p.add(top(k, dy, 0), lying(NSB, k, an=band(-30, -60), af=band(-25, -55))); bridge(p, hy, True); belt(); posed(p, 'a', ln=KS['legs'][0], lf=KS['legs'][1])
    return 5, [7, 8, 9], dust(p, 5, 40, 58)


@hold('MountControl', 'Mount Control', 'Mount', MLAY, {}, dx=2)
def mountcontrol(p):
    """Mount Control (Jiu-Jitsu; the base of the Mount), v1: he bridges and the user is tipped forward. The user catches
    both wrists out of the air and rides the bridge with the knees clamped. IMPACT: the hips sink and both wrists are
    driven to the mat above his head. Hold: he bucks, the user's weight stays over the pinned wrists."""
    def wrists(an, af): p.b[-1]['an'], p.b[-1]['af'] = an, af; grip(p, 'a', 'an', 'b', 'an', label='pins the wrist'); grip(p, 'a', 'af', 'b', 'af', label='pins the wrist 2')
    p.add(F(MTOP(0)), lying(MBOT, 0))
    p.add(shift(MTOP, 1, -3, 3), lying(MBOT, 1, expr='squint')); bridge(p, 4)
    p.add(shift(MTOP, 2, -4, 5), lying(MBOT, 0, expr='squint')); bridge(p, 5); wrists(band(-80, -110), band(-72, -102))
    p.add(shift(MTOP, 3, -2, 5), lying(MBOT, 1, expr='squint')); bridge(p, 3); wrists(band(-95, -130), band(-88, -122))
    p.add(shift(MTOP, 0, -1, 7), lying(MBOT, 0, expr='squint')); bridge(p, 1); wrists(band(-120, -160), band(-112, -152))
    for k, (db, dl, dy, a) in enumerate([(3, 14, 0, 0), (3, 14, 0, 0), (3, 13, 2, 0), (3, 14, 1, 0), (3, 14, 0, 0)]):
        p.add(shift(MTOP, k, db, dl, expr='squint'), lying(MBOT, k, expr='pain')); bridge(p, dy); wrists(band(-150, -185), band(-142, -180))
    return 5, [7, 8, 9], dust(p, 5, 0)


CR = dict(half=[(HL := (32, 42), (44, 38), (49, 45), 'levelR'), (HL2 := (31, 42), (43, 39), (48, 46), 'levelR')], fold=[(HL, (46, 32), (51, 39), 'levelR'), (HL2, (45, 33), (50, 40), 'levelR')],
          tight=[(HL, (47, 27), (51, 34), 'levelR'), (HL2, (46, 28), (50, 35), 'levelR')], arms=(band(45, 25), band(-10, -25)))


@hold('Cradle', 'Cradle', 'SideControl', SCLAY, {'fromFrame': 99, 'aArmsLastFrom': 2, 'topUpperOverFrom': 2, 'topUpperOverRow': 46}, dx=4)
def cradle(p):
    """Cradle (Catch; from Side Control), v1: the user posts up on the knees beside him, one arm hooks under the crook of his
    knee and the other goes round behind his neck. The knee is walked up toward his face until the hands meet and lock.
    IMPACT: the elbows close, knee to forehead, his back rounds and the hips come off the mat. Hold: he tries to kick the
    leg straight and is folded again."""
    def fold(legs, knee_dx=0):
        posed(p, 'b', ln=CR[legs][0], lf=CR[legs][1]); fb = p.b[-1]
        fb['an'], fb['af'] = CR['arms']
        k = CR[legs][0][1]
        p.hand('a', 'af', 'b', lp(p.b[-1], (31, 16)), bend=1, label='round the neck'); p.hand('a', 'an', 'b', (k[0] - 1, k[1] + 3), bend=1, label='under the knee')
    p.add(F(SCTOP(0)), lying(SCBOT, 0))
    p.add(F(SCTOP(1)), lying(SCBOT, 1, expr='squint'))
    p.add(kneeling(2, 0, 6, root=(-13, 0)), lying(SCBOT, 0, expr='squint')); fold('half')
    p.add(kneeling(3, 0, 6, root=(3, 0)), lying(SCBOT, 1, expr='squint')); fold('half')
    p.add(kneeling(0, 0, 8, root=(4, 0)), lying(SCBOT, 0, 0, 5, expr='squint')); fold('fold')
    p.add(kneeling(1, -1, 9), lying(SCBOT, 1, 0, 7, expr='squint')); fold('fold')
    for k, (db, dl, roll, lg) in enumerate([(1, 11, 13, 'tight'), (1, 11, 13, 'tight'), (0, 9, 8, 'fold'), (0, 10, 10, 'fold'), (1, 11, 13, 'tight')]):
        p.add(kneeling(k, db, dl), lying(SCBOT, k, 0, roll, expr='pain')); fold(lg)
    return 6, [8, 9, 10], dust(p, 6, 2)


# ------------------------------------------------ standing ties -------------------------------------------------------
# Clinch: the user is clinchHold (E), the man clinchHeld (W); his root +x steps toward the user.
S.NEXT['Clinch'] = ('clinchHold', 'clinchHeld'); CL = HT0['pair']['layering']
def tie(k, db=0, dl=0, **o): return shift(T, 0, db + k % 2, dl, **{'root': (0, 0), **o})
def held(k, db=0, dl=0, **o): return shift(U, 0, db + k % 2, dl, **{'root': (0, 0), **o})
def feet(p, who, near, far):
    """both feet by their place on the mat (pair x of the ankle), so a planted foot stays put while the body travels. The near
    leg is the REAR leg of both stances and the far leg the lead, as in the clinch idles (swapped, the thighs cross and the
    seat breaks up). A foot is x, or (x, 'toe') on the ball of the foot, or (x, 'air') in mid-step."""
    fr, new = (p.a[-1], S.NEW_A) if who == 'a' else (p.b[-1], S.NEW_B)
    sink = max(0, min(fr['bob'][0], 8)); hip = 42 + min(sink, 6)
    for side, hx, w in (('ln', 31, near), ('lf', 32, far)):
        w, how = w if isinstance(w, tuple) else (w, 'flat')
        fx = round(w - p.oa[0] - 2) if who == 'a' else round(61 - (w - p.ob[0]))
        row, foot = {'flat': (56, 'flat'), 'toe': (54, 'toe60'), 'air': (52, 'toe60')}[how]
        nm = p.pose_name(who, 'feet-' + side)
        new.append({'name': nm, 'construction': 'band', 'hipX': hx, 'hipRow': hip, 'kneeX': round((hx + fx) / 2) + 1 + sink // 3 + (1 if how == 'air' else 0),
                    'kneeRow': round((hip + row) / 2) + (0 if how == 'air' else 1), 'footX': fx, 'wrapRow': row, 'foot': foot}); fr[side] = nm
def lifted(p, up, near=27, far=34):
    """he is off the mat: the whole body rises `up` px, legs hanging with the toes down (local foot x)"""
    fb = p.b[-1]; fb['rot'] = (0, 0, -up, False)
    for side, hx, fx in (('ln', 31, near), ('lf', 32, far)):
        nm = p.pose_name('b', 'hang-' + side)
        S.NEW_B.append({'name': nm, 'construction': 'band', 'hipX': hx, 'hipRow': 42, 'kneeX': round((hx + fx) / 2) + 1, 'kneeRow': 49, 'footX': fx, 'wrapRow': 54, 'foot': 'toe60'}); fb[side] = nm
RF, LF, RB, LB = 27, 39, 63, 51      # the idle feet on the mat: user rear and lead, his rear and lead


@hold('BodyLock', 'Body Lock', 'Clinch', CL, dx=27, throwerOverFrames=list(range(2, 13)))
def bodylock(p):
    """Body Lock (Wrestling; from the Clinch), v2: the user lets go of the head, folds at the hip and drops the level. The lead
    foot steps between his feet, the arms shoot past his ribs, the rear foot is dragged up under the hips and the hands lock at
    the small of his back. The user sinks, then IMPACT: the hips drive up and in, he is lifted off the mat with the back
    arched and the arms thrown up. He comes down on his toes. Hold: he pushes at the shoulders, the lock squeezes and lifts."""
    lock = lambda: (p.hand('a', 'an', 'b', lp(p.b[-1], (27, 36)), bend=1, label='locks at the small of the back'), p.hand('a', 'af', 'b', lp(p.b[-1], (28, 35)), bend=1))
    push = lambda: (p.hand('b', 'an', 'a', lp(p.a[-1], (31, 28)), bend=1, label='pushes at the shoulder'), p.hand('b', 'af', 'a', lp(p.a[-1], (33, 28)), bend=1))
    p.add(T(0), U(0, root=(0, 0)))
    p.add(tie(1, 2, 2, an=band(-52, -88), af=band(-58, -94)), held(1)); feet(p, 'a', RF, LF)
    p.add(tie(0, 5, 7, root=(2, 0), an=band(-18, -72), af=band(-26, -80)), held(0)); feet(p, 'a', RF, (44, 'air'))
    p.add(tie(0, 7, 7, root=(3, 0), expr='squint'), held(1)); feet(p, 'a', (RF, 'toe'), 48)
    p.hand('a', 'an', 'b', (33, 37), label='past the ribs'); p.hand('a', 'af', 'b', (34, 36))
    p.add(tie(0, 6, 5, root=(3, 0), expr='squint'), held(0, 0, -2, expr='squint')); feet(p, 'a', (33, 'air'), 48)
    p.hand('a', 'an', 'b', lp(p.b[-1], (28, 37)), label='round the waist'); p.hand('a', 'af', 'b', lp(p.b[-1], (29, 36)))
    p.add(tie(0, 5, 0, root=(3, 0), expr='squint'), held(0, 0, -7, expr='squint')); feet(p, 'a', 36, 47); lock(); push()
    p.add(tie(0, 8, 0, expr='squint'), held(0, 1, -8, expr='squint')); feet(p, 'a', 36, 47); lock(); push()
    for k, (up, bl) in enumerate([(5, -11), (4, -10)]):
        p.add(tie(0, 0 if k == 0 else 1, -5, root=(1 - k, 0), expr='squint'), held(0, 0, bl, root=(4 * (1 - k), 0), expr='pain', an=band(132, 108), af=band(-168, -195))); feet(p, 'a', 36, 47); lifted(p, up); lock()
    p.add(tie(0, 3, -2, expr='squint'), held(0, 0, -10, expr='pain', an=band(100, 70), af=band(-150, -180))); feet(p, 'a', 36, 47); lifted(p, 2); lock()
    for db, dl, bb, bl, ex in [(4, -2, 0, -9, 'squint'), (5, -1, 0, -7, 'squint'), (2, -4, 0, -12, 'pain')]:
        p.add(tie(0, db, dl, expr='squint'), held(0, bb, bl, expr=ex)); feet(p, 'a', 36, 47); lifted(p, 2 if ex == 'pain' else 0); lock(); push()
    return 7, [10, 11, 12], dust(p, 7, 14)


@hold('RussianTie', 'Russian Tie', 'Clinch', CL, dx=27)
def russiantie(p):
    """Russian Tie (Wrestling; two-on-one from the Clinch), v2: the user's near hand catches the wrist of his near arm and strips
    it off the neck, the far hand slides under it and clamps above the elbow. The user steps in chest to shoulder and stands
    tall. IMPACT: a drop step back with the whole weight on the arm: it is dragged down to the user's hip, he folds at the hip
    over it and his lead foot stumbles in. Hold: he heaves up to free the arm and is sat back down by it."""
    def two(): grip(p, 'a', 'an', 'b', 'an', label='wrist'); S.grip_elbow(p, 'a', 'af', 'b', 'an', label='clamps above the elbow')
    def tohip(pt=(37, 40)): p.hand('b', 'an', 'a', pt, bend=1, label='the wrist at the hip'); two()
    free = dict(af=band(-14, -30))
    p.add(T(0), U(0, root=(0, 0)))
    p.add(tie(1), held(1)); grip(p, 'a', 'an', 'b', 'an', label='catches the wrist')
    p.add(tie(0, 1, -3, root=(-1, 0)), held(0, 0, 0, an=band(-72, -84), expr='squint')); grip(p, 'a', 'an', 'b', 'an'); feet(p, 'a', RF, LF)
    p.add(tie(0, 2, 0, root=(1, 0)), held(1, 0, 1, an=band(-66, -78), expr='squint')); two(); feet(p, 'a', RF, LF)
    p.add(tie(0, 3, -1, root=(1, 0)), held(0, 0, 1, an=band(-66, -76), expr='squint')); two(); feet(p, 'a', RF, (42, 'air'))
    p.add(tie(0, 3, -2, root=(0, 0)), held(1, 0, 1, an=band(-64, -76), expr='squint')); two(); feet(p, 'a', (RF, 'toe'), 43)
    p.add(tie(0, 0, -4, expr='squint'), held(0, 0, 2, an=band(-68, -80), expr='squint')); two(); feet(p, 'a', RF, 43)
    p.add(tie(0, 7, 0, root=(-4, 0), expr='squint'), held(0, 4, 9, expr='pain', **free)); tohip(); feet(p, 'a', 16, 33); feet(p, 'b', (RB, 'toe'), 47)
    p.add(tie(0, 8, 0, expr='squint'), held(0, 5, 10, expr='pain', **free)); tohip(); feet(p, 'a', 16, 33); feet(p, 'b', (RB, 'toe'), 47)
    p.add(tie(0, 6, -2, root=(-2, 0), expr='squint'), held(0, 4, 8, expr='pain', root=(2, 0), **free)); tohip(); feet(p, 'a', 16, 31); feet(p, 'b', (60, 'air'), 47)
    for db, dl, bb, bl, ex, pt in [(5, 1, 2, 4, 'squint', (39, 36)), (6, 0, 3, 7, 'squint', (38, 38)), (8, -2, 5, 10, 'pain', (37, 41))]:
        p.add(tie(0, db, dl, expr='squint'), held(0, bb, bl, expr=ex, **free)); tohip(pt); feet(p, 'a', 16, 31); feet(p, 'b', 58, 47)
    return 7, [10, 11, 12], dust(p, 7, 1)


@hold('Kuzushi', 'Kuzushi', 'Clinch', CL, dx=27)
def kuzushi(p):
    """Kuzushi (Judo; breaking the balance from the Clinch), v2: the user takes the lapel, then the sleeve, and steps in with a
    push that rocks him onto his heels. He pushes back. The user gives way with a long step back until both arms are taut.
    IMPACT: the user sits back and pulls, his hips come out in front of his feet and he hangs forward on his toes, held up only
    by the grips. A hop of the lead foot does not catch up. Hold: he teeters, the user keeps him there."""
    def grips(sl=None):
        if sl: p.hand('b', 'an', 'a', sl, bend=1, label='the sleeve arm is drawn out')
        p.hand('a', 'af', 'b', lp(p.b[-1], (LAPEL[0], LAPEL[1])), label='lapel'); grip(p, 'a', 'an', 'b', 'an', label='sleeve')
    p.add(T(0), U(0, root=(0, 0)))
    p.add(tie(1, 0, -1), held(1)); p.hand('a', 'af', 'b', lp(p.b[-1], LAPEL), label='takes the lapel')
    p.add(tie(0, 1, -1), held(0, an=band(-66, -92))); grips(); feet(p, 'a', RF, LF)
    p.add(tie(0, 2, 3, root=(2, 0)), held(0, 1, -5, expr='squint', an=band(-44, -70))); grips(); feet(p, 'a', (RF, 'toe'), (43, 'air'))
    p.add(tie(0, 3, 3, root=(1, 0)), held(0, 1, -8, root=(-1, 0), expr='squint', an=band(-44, -72))); grips(); feet(p, 'a', (RF, 'toe'), 44); feet(p, 'b', RB, LB)
    p.add(tie(0, 3, -3, root=(-3, 0)), held(0, 2, 2, root=(1, 0), expr='squint', an=band(-62, -92))); grips(); feet(p, 'a', RF, 44); feet(p, 'b', (RB, 'toe'), LB)
    p.add(tie(0, 4, -3, root=(-4, 0)), held(0, 2, 4, root=(1, 0), expr='squint', an=band(-72, -86))); grips(); feet(p, 'a', (20, 'air'), 40); feet(p, 'b', (RB, 'toe'), LB)
    p.add(tie(0, 6, -7, root=(-4, 0), expr='squint'), held(0, 0, 6, root=(5, 0), expr='pain')); grips((40, 32)); feet(p, 'a', 14, 32); feet(p, 'b', (RB - 1, 'toe'), (LB, 'toe'))
    p.add(tie(0, 7, -8, expr='squint'), held(0, 0, 7, root=(1, 0), expr='pain')); grips((40, 33)); feet(p, 'a', 14, 32); feet(p, 'b', (RB - 1, 'toe'), (LB, 'toe'))
    p.add(tie(0, 6, -7, root=(-1, 0), expr='squint'), held(0, 0, 6, root=(1, 0), expr='pain')); grips((40, 32)); feet(p, 'a', 14, 32); feet(p, 'b', (RB - 2, 'toe'), (46, 'air'))
    for db, dl, bl, ex in [(5, -6, 4, 'squint'), (6, -7, 6, 'pain'), (7, -9, 8, 'pain')]:
        p.add(tie(0, db, dl, expr='squint'), held(0, 0, bl, expr=ex)); grips((40, 32)); feet(p, 'a', 14, 32); feet(p, 'b', (RB - 2, 'toe'), (46, 'toe'))
    return 7, [10, 11, 12], dust(p, 7, 8)


@hold('ChinStrap', 'Chin Strap', 'FrontHeadlock', FHLAY, dx=54, throwerOverFrames=list(range(13)))
def chinstrap(p):
    """Chin Strap (Catch; the front headlock grip), v2: he posts on straight arms and pushes up, the user rides it. The near hand
    slides down the jaw and cups the chin, the far hand hooks behind the upper arm, and the user walks the feet in and piles
    the hips up high. IMPACT: the user sprawls, the chest drops on the back of his head and the chin is dragged in: his arms
    buckle and he is pulled forward onto his elbows. Hold: he pushes up again and is sat back down."""
    def legs(up, up_b, walk=0):      # knees and toes stay on the mat while the bodies rise
        posed(p, 'a', ln=((33, 44), (36 + (up + walk) // 2, 51), (min(40 + up, 45), 58 - walk), 'levelR'), lf=((31, 44), (35 + (up + walk) // 2, 52), (min(38 + up, 44), 60 - walk // 2), 'levelR'))
        if up_b > 0: posed(p, 'b', ln=((33, 42), (41 + up_b, 43), (42 + up_b, 54), 'levelR'), lf=((31, 42), (39 + up_b, 44), (40 + up_b, 55), 'levelR'))
    fhl_start(p)
    top = lambda k, up=0, **o: F(FHTOP3(), rot=(90, 0, 6 - up, False), **{'root': (0, 0), **o})
    bot = lambda up=0, **o: F(FHBOT(), rot=(90, 0, 9 - up, False), **{'root': (0, 0), **o})
    post = dict(an=band(-90, -90), af=band(-94, -94)); fold = dict(an=band(-66, -134), af=band(-72, -134))
    chin = lambda: wrap(p, (THROAT_FH[0] + 2, THROAT_FH[1] - 4))
    tri = lambda: S.grip_elbow(p, 'a', 'af', 'b', 'an', label='behind the upper arm')
    p.add(top(1, 1), bot(1, an=band(-86, -92), af=band(-90, -94))); legs(1, 1)
    p.add(top(2, 3), bot(3, **post)); legs(3, 3)
    p.add(top(3, 3), bot(3, **post)); chin(); legs(3, 3)
    p.add(top(0, 4), bot(4, **post)); chin(); tri(); legs(4, 4, 3)
    p.add(top(0, 5, root=(1, 0)), bot(4, **post)); chin(); tri(); legs(5, 4, 6)
    p.add(top(0, 6, root=(1, 0), expr='squint'), bot(4, **post)); chin(); tri(); legs(6, 4, 8)
    p.add(top(0, 0, root=(-4, 0), expr='squint'), bot(0, root=(3, 0), **fold)); chin(); tri()
    p.add(top(0, 0, root=(-1, 0), expr='squint'), bot(0, root=(1, 0), **fold)); chin(); tri()
    p.add(top(0, 0), bot(0, an=band(-74, -118), af=band(-80, -118))); chin(); tri()
    for up, arms in [(2, dict(an=band(-82, -100), af=band(-86, -100))), (3, post), (0, fold)]:
        p.add(top(0, up, **({} if up else dict(expr='squint'))), bot(up, **arms)); chin(); tri(); legs(up, up)
    return 7, [10, 11, 12], dust(p, 7, -6)


if __name__ == '__main__':
    for r in sys.argv[1:] or list(HOLDS): print(*S.emit(r, 'hold', 'control hold', 'hold'))
