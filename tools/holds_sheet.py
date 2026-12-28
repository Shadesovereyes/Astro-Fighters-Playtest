"""Balance sheet v1 group 9: control holds (2026-12-28). Study: /mnt/project-files/balance-sheet/control-holds-study-v1.md.

Zero-damage positional controls. Each row is a paired clip that starts on the idle of its real position, sets the hold on
the impact frame and ends on a short loop. States hold<Row> (the user, Pair A, drawn E) and hold<Row>Hit (the receiver, W).
Built on the subs_sheet.py machinery; render with SHEET=holds_sheet.py tools/subs_pipeline.sh <Row>.

usage: python3 holds_sheet.py <Row> [...]"""
import sys
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
import subs_sheet as S
from subs_sheet import F, Pair, band, BCT, BCB, BCT0, BCLAY, PDX, grip, lp, own_arm, strain, clasp_far

HOLDS = {}


def hold(row, name, pos, order, spot='plain', dx=None, **xpair):
    """register a builder: fn(p) fills the pair and returns (impact frame, hold frames, user fx)"""
    def deco(fn):
        def run():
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


if __name__ == '__main__':
    for r in sys.argv[1:] or list(HOLDS): print(*S.emit(r, 'hold', 'control hold', 'hold'))
