"""Balance sheet v1 group 10: ground strikes (2026-12-29). Study: /mnt/project-files/balance-sheet/ground-strikes-study-v1.md.

Paired strike clips: strike<Row> (the user) and strike<Row>Hit (the receiver). Each starts and ends on the idle of its real
position (position unchanged). Two beats: the first strike makes him cover, the second goes where the cover left a gap.
Guard Strikes (top) reuses the approved guardGroundStrike. The receiver holds his idle until the first impact frame.
Render with SHEET=ground_strikes.py tools/subs_pipeline.sh <Row>. usage: python3 ground_strikes.py <Row> [...]"""
import sys, json
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
import subs_sheet as S, holds_sheet as H
from holds_sheet import shift, kneeling, lying, posed, lifted, HN, HF, BC, HOOKS
from subs_sheet import (F, Pair, band, BCT, BCB, BCT0, BCLAY, PDX, grip, lp, own_arm, MBOT, SCTOP, SCBOT, SCLAY, GTOP, GBOT, GLAY,
                        BOT_DY, CT)

ROWS, SECOND = {}, {}


def strike(row, name, pos, side, order, spot='plain', dx=None, **xpair):
    """builder fn(p) returns (first impact, second impact, stars): stars = {frame: point in the receiver's upright frame}"""
    def deco(fn):
        def run():
            S.CT.BEND = True
            p = Pair(row); act, act2, stars = fn(p); S.HOLD[row] = [len(p.a) - 1]; SECOND[row] = act2
            S.BFX[row] = {}
            hit = p.b if side == 'top' else p.a
            for k, pt in stars.items():
                x, y = CT.to_pair(hit[k], pt, 'A', (0, 0))
                S.BFX[row][k] = [('hitStar', (round(x), round(y)))]
            return p.a, p.b, act, name, {}
        S.SUBS[row] = run; S.INTENT[row] = fn.__doc__; S.SPOT[row] = (pos, side, order, spot)
        S.XPAIR[row] = xpair; PDX[row] = dx; ROWS[row] = run
        return fn
    return deco


def elbow(p, who, arm, a, fold=125):
    """a folded arm: upper arm at angle a, the forearm folded back on it (the point of the elbow leads)"""
    (p.a if who == 'a' else p.b)[-1][arm] = band(a, a - fold)


@strike('Back', 'Back Strikes', 'BackControl', 'top', BCLAY, **BC)
def back(p):
    """Back Strikes (Boxing; short punches from Back Control), v1: hooks stay in and the far arm stays under his armpit,
    holding him on the chest. The near arm lets go of the seat belt, the user leans off to make room and cocks the fist
    beside the ear. IMPACT 1: a short hook round the side of his head lands on the cheek. He covers his face with both
    hands, which lifts the elbows off the ribs. The fist drops, IMPACT 2: a second hook digs into the open ribs. The
    near arm goes back over and the seat belt closes again."""
    under = lambda y=32: p.hand('a', 'af', 'b', lp(p.b[-1], (37, y)), bend=1, label='under the far armpit')
    p.add(shift(BCT, 0), shift(BCB, 0))
    p.add(shift(BCT, 1, 0, -2, an=band(-35, -110)), shift(BCB, 1)); under()
    p.add(shift(BCT, 2, 0, -5, an=band(60, -100), expr='squint'), shift(BCB, 2)); under()
    p.add(shift(BCT, 3, 0, 1, an=band(-70, -150), expr='squint'), shift(BCB, 3)); under()
    for j in range(2):                                                       # 4 IMPACT, 5 held
        p.add(shift(BCT, 0, 0, 5, expr='squint'), shift(BCB, 0, 0, 5, an=band(-40, -70), af=band(-45, -75), expr='pain')); under()
        p.hand('a', 'an', 'b', lp(p.b[-1], (38, 15)), bend=1, label='hook to the cheek')
    cover = dict(an=band(-75, -165), af=band(-80, -165))
    p.add(shift(BCT, 1, 0, 0, an=band(10, -110)), shift(BCB, 1, 0, 6, **cover, expr='squint')); under()      # 6 he covers up
    p.add(shift(BCT, 2, 0, -4, an=band(70, -30), expr='squint'), shift(BCB, 2, 0, 5, **cover, expr='squint')); under()  # 8 drops the fist
    for j in range(2):                                                       # 8 IMPACT 2, 9 held
        p.add(shift(BCT, 3, 0, 2, expr='squint'), shift(BCB, 3, 0, 8, an=band(-60, -150), af=band(-65, -150), expr='pain')); under()
        p.hand('a', 'an', 'b', lp(p.b[-1], (37, 31)), bend=1, label='hook to the ribs')
    p.add(shift(BCT, 0, 0, 1, an=band(-20, -100)), shift(BCB, 0, 0, 3, an=band(-45, -100), af=band(-50, -105), expr='squint')); under()
    p.add(shift(BCT, 1), shift(BCB, 1, 0, 1, expr='squint'))
    p.add(shift(BCT, 2), shift(BCB, 2))
    return 4, 8, {4: (47, 10), 5: (47, 10), 8: (48, 42), 9: (48, 42)}


# chest-down legs (hip 33,42; +x is the mat, +y the feet). near = the camera-side leg, the one that strikes; far stays planted
KNEE = dict(back=((33, 42), (38, 53), (33, 57), 'pointDR'), swing=((33, 42), (44, 46), (39, 55), 'pointDR'), drive=((33, 42), (46, 34), (49, 44), 'pointDR'),
            post=((31, 42), (39, 51), (45, 57), 'pointDR'))


@strike('Side', 'Side Strikes', 'SideControl', 'top', SCLAY, {'fromFrame': 0}, dx=4)
def side(p):
    """Side Strikes (Universal; knee and elbow from Side Control), v2: the arms stay clamped round his head and near arm
    while the user lifts the hips and draws the camera-side leg back past the planted far leg. It swings through in front of the far leg
    and IMPACT 1: the camera-side knee drives into his ribs. He curls round it
    and his arms drop to the ribs, which opens the head. The user posts up on the knees with the elbow cocked by the ear,
    then drops the whole trunk behind it. IMPACT 2: the point of the elbow lands on his cheek. The user settles again."""
    down = lambda k, dy=0, **o: F(SCTOP(k % 4), rot=(90, -10, 1 + dy, False), **o)
    chest = lambda: p.hand('a', 'af', 'b', (37, 28), bend=1, label='posts on the chest')
    p.add(F(SCTOP(0)), lying(SCBOT, 0))
    p.add(down(1, -1, expr='squint'), lying(SCBOT, 1))
    p.add(down(2, -4, expr='squint'), lying(SCBOT, 0))                       # 2 the hips lift, the near leg draws back
    posed(p, 'a', ln=KNEE['back'])
    p.add(down(3, -5, expr='squint'), lying(SCBOT, 1))                       # 3 the near knee swings through in front
    posed(p, 'a', ln=KNEE['swing'], lf=KNEE['post'])
    for j in range(2):                                                       # 4 IMPACT knee, 5 held
        p.add(down(3, -5, root=((3, 0) if not j else (0, 0)), expr='squint'), lying(SCBOT, 1, 0, 5, expr='pain'))
        posed(p, 'a', ln=KNEE['drive'], lf=KNEE['post'])
    guard = dict(an=band(-10, -50), af=band(-5, -45))                        # his arms are down round the ribs
    p.add(kneeling(0, 0, 2, root=(-5, 0), an=band(-20, -60)), lying(SCBOT, 0, 0, 5, **guard, expr='squint')); chest()
    p.add(kneeling(1, -2, -4, expr='squint'), lying(SCBOT, 1, 0, 2, **guard, expr='squint')); chest(); elbow(p, 'a', 'an', 170, 120)   # 7 cocked
    p.add(kneeling(2, 1, 14, root=(3, 0), expr='squint'), lying(SCBOT, 0, 0, 1, **guard, expr='squint')); chest(); elbow(p, 'a', 'an', -60, 115)   # 8 drops
    for j in range(2):                                                       # 9 IMPACT elbow, 10 held
        p.add(down(0, -3, root=((3, 0) if not j else (0, 0)), expr='squint'), lying(SCBOT, 0, 0, 0, an=band(-30, -70), af=band(-25, -60), expr='pain')); elbow(p, 'a', 'an', -108, 130)
    p.add(down(1, -3, root=(-2, 0)), lying(SCBOT, 1, expr='squint'))
    p.add(F(SCTOP(2), root=(-2, 0)), lying(SCBOT, 0, expr='squint'))
    p.add(F(SCTOP(3)), lying(SCBOT, 1))
    return 4, 9, {4: (62, 28), 5: (62, 28), 9: (52, 3), 10: (52, 3)}


@strike('Bottom', 'Bottom Strikes', 'Guard', 'bottom', GLAY, True, dx=12)
def bottom(p):
    """Bottom Strikes (Muay Thai; elbows from the closed Guard), v1: the far hand holds his wrist on the belly, the near
    hand hooks behind his neck, and arms and legs together pull his posture down as the shoulders curl off the mat. The
    near hand lets go and the elbow cocks beside the ear. IMPACT 1: the elbow slices across the side of his head. He rocks
    back up; the user sits up after him and IMPACT 2: a straight punch meets the chin. The user lies back and takes the
    wrists again."""
    top = lambda k, db=0, dl=0, **o: F(GTOP(k), bob=tuple(v + db for v in GTOP(k)['bob']), lean=(0, GTOP(k)['lean'][1] + dl), **o)
    bot = lambda k, c=0, **o: F(GBOT(k), rot=(270, 10, BOT_DY - 1, False), lean=(0, c), **o)
    wrist = lambda: grip(p, 'b', 'af', 'a', 'an', label='wrist')
    neck = lambda: p.hand('b', 'an', 'a', lp(p.a[-1], (29, 19)), bend=1, label='behind the neck')
    p.add(top(0), bot(0))
    p.add(top(1, 0, 2), bot(1, 8, expr='squint')); wrist(); neck()
    p.add(top(2, 1, 7), bot(2, 11, expr='squint')); wrist(); neck()
    p.add(top(3, 2, 16), bot(3, 12, expr='squint')); wrist(); neck()
    p.add(top(0, 2, 17), bot(0, 13, expr='squint')); wrist(); elbow(p, 'b', 'an', -150, 120)       # 4 cocked
    for j in range(2):                                                       # 5 IMPACT, 6 held
        p.add(top(0, 2, 18, expr='pain'), bot(0, 24, expr='squint')); wrist(); elbow(p, 'b', 'an', -88, 130)
    p.add(top(1, 0, 7, expr='squint', an=band(-30, -70), af=band(-40, -90)), bot(1, 21, an=band(30, -110), expr='squint')); 
    for j in range(2):                                                       # 8 IMPACT 2, 9 held
        p.add(top(2, 0, 5 - 4 * j, expr='pain', an=band(-20, -50), af=band(-30, -60)), bot(2, 23, expr='squint')); p.hand('b', 'an', 'a', lp(p.a[-1], (40, 18)), bend=1, label='punch to the chin')
    p.add(top(3, 0, -4, expr='squint', an=band(-40, -110), af=band(-45, -110)), bot(3, 12, expr='squint'))
    p.add(top(0, 0, -1, expr='squint'), bot(0, 4)); p.add(top(1), bot(1)); p.add(top(2), bot(2))
    return 5, 8, {5: (54, 21), 6: (54, 21), 8: (55, 18), 9: (55, 18)}


def finish(names):
    e, w, n = names
    for st in (e, w):
        f = S.D + st + '.json'; s = json.load(open(f)); row = st.replace('strike', '').replace('Hit', '')
        nxt = S.NEXT[S.SPOT[row][0]][0 if st == e else 1]
        s['clips'].pop('hold', None); s['clips'][st].update(next=nxt, fps=12); s['clips']['rule'] = f'plays from {nxt} and returns to it; the partner plays the matching clip on the same frames'
        for k in ('holdFrames', 'holdRule'): s['pair'].pop(k, None)
        if s.get('fx'):
            s['fx']['patterns']['hitStar'] = json.load(open(S.D + 'guardGroundStrikeHit.json'))['fx']['patterns']['hitStar']; s['fx']['rule'] = 'hit star in open space beside the contact on both impact frames and their held frames'
        if s.get('events'):
            for side_ in ('E', 'W'):
                for ev in s['events'][side_]:
                    if ev['frame'] == S.SUBS[row]()[2]: ev.update(impactHold=2, move=s['sheetRow'], damage='strike', effect='two strikes on one resolution; position unchanged')
                    if ev['frame'] == SECOND[row]: ev.update(type='active', secondBeat=True, impactHold=2)
            s['events']['rule'] = 'first impact resolves the attack; the second beat is visual (same resolution)'
        s.setdefault('overlays', {})['noLagFrames'] = list(range(n))        # no trailing cloth pixels when the trunk moves fast
        if st == 'strikeSide': s['overlays']['nearLegOver'] = [2, 3, 4, 5]          # the striking leg is in front of the belt ends
        json.dump(s, open(f, 'w'), indent=1)
    return names


if __name__ == '__main__':
    for r in sys.argv[1:] or list(ROWS): print(*finish(S.emit(r, 'strike', 'ground strike', 'exchange')))
