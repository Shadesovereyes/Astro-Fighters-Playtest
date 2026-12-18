"""Balance sheet v1 group 6: submissions (2026-12-17). Breakdowns: /mnt/project-files/balance-sheet/submissions-breakdowns-v1.md.

Each row is a paired clip that starts on a position's idle pair (Mount, Guard, Side Control, Back Control, North-South,
Front Headlock), takes the lock on the impact frame (held) and ends on a short hold loop that the testbed repeats while the
Maintained Submission stands (spec pair.holdFrames). States sub<Row> (the user, drawn E) and sub<Row>Hit (the receiver, W).
Built on the throws_sheet.py pair machinery (Pair, contact solving, position frame helpers).

usage: python3 subs_sheet.py <Row> [...]"""
import math, sys
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
import throws_sheet as TS
from throws_sheet import (Pair, F, band, build, save, D, HT, HB, NEW_A, NEW_B, MTOP, MBOT, GTOP, GBOT, SCTOP, SCBOT,
                          MLAY, GLAY, SCLAY, PDX, flips, nolag, events, fxrec, WIDE, CT)

CAND = 'E/W candidate v1 2026-12-17 ({}), awaiting user approval; S/N to author'
SUBS = {}      # row -> builder
INTENT = {}
HOLD = {}      # row -> hold loop frames
SPOT = {}      # row -> (position, user side, layering order, bottomOver)
BFX = {}       # row -> {frame: [(pattern, (x, y) receiver E-frame)]}: strain marks at the locked joint (as the approved mountArmbarHit)
STRAIN = ['#.#', '...', '#.#']
CT_LOG = []


def strain(p, row, local, frames, who='b'):
    """strain marks at a receiver point (his upright local frame) on the given frames (E-frame coordinates after his rotation)"""
    for k in frames:
        x, y = CT.to_pair((p.b if who == 'b' else p.a)[k], local, 'A', (0, 0))
        BFX.setdefault(row, {}).setdefault(k, []).append(('strain', (round(x) - 1, round(y) - 1)))



def hand_pt(fr, arm):
    """frame-local point of a band arm's hand (shoulder + 8 px upper arm + ~6 px forearm to the grip)."""
    sx, sy = CT.shoulder(fr)
    a = math.radians(arm['angle']); e = math.radians(arm['elbow']['angle']); u = arm['elbow']['at']
    ex, ey = sx - math.sin(a) * u, sy + math.cos(a) * u
    return ex - math.sin(e) * 6, ey + math.cos(e) * 6


def elbow_pt(fr, arm):
    sx, sy = CT.shoulder(fr)
    a = math.radians(arm['angle']); u = arm['elbow']['at']
    return sx - math.sin(a) * u, sy + math.cos(a) * u


def grip(p, who, arm, tgt_who, tgt_arm, off=(0, 0), bend=1, label=''):
    """put `who`'s hand on the other fighter's hand (wrist control) on the last frame"""
    to = (p.b if tgt_who == 'b' else p.a)[-1]
    h = hand_pt(to, to[tgt_arm])
    if who == tgt_who:   # own wrist (figure-four): same frame, render coordinates straight into arm_to
        to[arm] = CT.arm_to(to, (h[0] + off[0], h[1] + off[1]), bend)
        CT_LOG.append((p.row, len(p.a) - 1, label)); return
    # hand_pt is in render coordinates (the shoulder carries the arms bob); Pair.hand takes a body point, to which
    # to_pair adds the body bob: take that bob back off
    bob = to.get('bob') or (0, 0, 0)
    y = h[1] - bob[0]; y = y if y >= 21 else h[1] - bob[1]
    p.hand(who, arm, tgt_who, (h[0] + off[0], y + off[1]), bend=bend, label=label or 'wrist')


def grip_pt(p, who, arm, tgt_who, pt_fn, bend=1, label=''):
    to = (p.b if tgt_who == 'b' else p.a)[-1]
    p.hand(who, arm, tgt_who, pt_fn(to), bend=bend, label=label)


# ------------------------------------------------ shoulder locks ------------------------------------------------------
PDX['Americana'] = 2   # mountTop / mountBottom partnerDx
BOT_DY = 15  # the lying bottom, not ground-snapped (contacts need its real place): 15 = the snapped idle's rows (back on row 63)


def lp(fr, pt):
    """a body point moved by the frame's lean (shear): rows above the hip shift by lean[1] in proportion up to the shoulder"""
    l = (fr.get('lean') or (0, 0))[1]
    return (pt[0] + l * max(0.0, min(1.0, (44 - pt[1]) / 21)), pt[1])


def fs(a, e, at=3):
    """foreshortened arm (v3 readability): the upper arm points at the camera (out to the side, abducted 90), drawn only
    `at` px long; the forearm keeps its full length in the picture plane, so shoulder rotation reads as the forearm
    turning about the elbow (external rotation: toward the head; internal: toward the hips / behind the back)"""
    return {'construction': 'band', 'angle': a, 'elbow': {'at': at, 'angle': e}, 'band': {'length': at + 8, 'wrapFrom': at + 3, 'handFrom': at + 6}}


def own_arm(p, who, arm, local, bend=1):
    """pose a fighter's own arm to a point in its own frame (render coords), e.g. his pinned hand on the mat"""
    fr = (p.a if who == 'a' else p.b)[-1]; fr[arm] = CT.arm_to(fr, local, bend)


def grip_elbow(p, who, arm, tgt_who, tgt_arm, bend=1, label='elbow'):
    to = (p.b if tgt_who == 'b' else p.a)[-1]
    e = elbow_pt(to, to[tgt_arm]); bob = to.get('bob') or (0, 0, 0)
    y = e[1] - bob[0]; y = y if y >= 21 else e[1] - bob[1]
    p.hand(who, arm, tgt_who, (e[0], y), bend=bend, label=label)


def americana():
    """Americana (keylock, Mount top, user = mountTop), v3 (readability, staged in the air like the approved Mount
    Armbar): the user stays kneeling upright and the lock happens above his face, against open space. His near arm is
    pushing on the user's chest (idle). The user takes the wrist and peels the arm off the chest: his upper arm stands
    straight up from the shoulder, the elbow bends 90 and the forearm is turned over toward his head (keylock L, external
    rotation). The far arm threads behind his upper arm and grips the user's own wrist (figure-four around his arm). The
    lock: the user drives the hand down toward the mat beyond his head while the figure-four holds the elbow up, so
    the forearm levers past level (shoulder cranked); his shoulder strains, his free hand pushes the user's knee, his
    hips bridge. Hold loop: lever pulses, bridge 1 px."""
    p = Pair('Americana')
    up = lambda k, db=0, dl=0, **o: F(MTOP(k), bob=tuple(v + db for v in MTOP(k)['bob']), lean=(0, MTOP(k)['lean'][1] + dl), **o)
    bot = lambda k, dy=0, **o: F(MBOT(k), rot=(270, 10, BOT_DY + dy, False), **o)
    L = AM['lean']; A = AM['arm']
    p.add(up(0), bot(0))
    # 1 he pushes on the user's chest; the user's near hand takes the wrist
    p.add(up(1, *L[0]), bot(1, expr='squint'))
    p.hand('b', 'an', 'a', (37, 30), label='push'); grip(p, 'a', 'an', 'b', 'an')
    # 2 the arm peeled off the chest, elbow bending; 3 keylock L: upper arm straight up, forearm toward his head
    for k, (arm, l) in ((2, (A[0], L[1])), (3, (A[1], L[2]))):
        p.add(up(k, *l), bot(k % 2, expr='squint', an=arm))
        grip(p, 'a', 'an', 'b', 'an', label='wrist'); grip(p, 'a', 'af', 'b', 'an', off=(-1, 1), label='wrist 2')
    # 4 the far hand leaves the wrist and threads behind his upper arm; 5 figure-four on the user's own wrist
    p.add(up(0, *L[2]), bot(0, expr='squint', an=A[1]))
    grip(p, 'a', 'an', 'b', 'an', label='wrist'); grip_elbow(p, 'a', 'af', 'b', 'an', label='behind the elbow')
    for k, (arm, l, ex) in ((1, (A[1], L[2], 'squint')), (2, (A[2], L[3], 'pain'))):
        # 6 (k=2) the user settles the weight forward, the lever starts; his free hand pushes the user's knee
        p.add(up(k, *l), bot(k % 2, expr=ex, an=arm))
        grip(p, 'a', 'an', 'b', 'an', label='wrist'); grip(p, 'a', 'af', 'a', 'an', off=(1, 2), bend=-1, label='figure-four')
        if k == 2: p.hand('b', 'af', 'a', (36, 48), label='push knee')
    # 7 anticipation: the user's shoulders rise over the wrist
    p.add(up(3, *L[2]), bot(1, expr='pain', an=A[2]))
    grip(p, 'a', 'an', 'b', 'an', label='wrist'); grip(p, 'a', 'af', 'a', 'an', off=(1, 2), bend=-1, label='figure-four')
    p.hand('b', 'af', 'a', (36, 48), label='push knee')
    # 8 IMPACT: the hand driven down beyond his head, forearm past level; 9-11 hold (10 bridges 1 px)
    for k, (arm, bdy) in enumerate([(A[3], 0), (A[4], 0), (A[5], -1), (A[4], 0)]):
        p.add(up(k % 4, *L[4]), bot(k % 2, bdy, expr='pain', an=arm))
        grip(p, 'a', 'an', 'b', 'an', label='wrist'); grip(p, 'a', 'af', 'a', 'an', off=(1, 2), bend=-1, label='figure-four')
        p.hand('b', 'af', 'a', (36, 48), label='push knee')
    strain(p, 'Americana', (46, 13), [8, 9, 11])
    HOLD['Americana'] = [9, 10, 11]
    SPOT['Americana'] = ('Mount', 'top', MLAY, None)
    return p.a, p.b, 8, 'Americana', {}


# his near arm (lying, local: -90 = sky, 180 = toward his head, 90 = the mat)
AM = dict(lean=[(1, 1), (1, 3), (2, 5), (2, 6), (3, 8)],
          arm=[band(-80, -120), band(-90, -150), band(-92, -165), band(-97, 168), band(-95, 174), band(-99, 162)])

NEW_A += [q for q in TS.NEW_B if q['name'] in ('fhb-near', 'fhb-far')]


SUBS['Americana'] = americana; INTENT['Americana'] = americana.__doc__

PDX['Kimura'] = 12   # guardTop / guardBottom partnerDx


def kimura():
    """Kimura (Guard bottom, user = guardBottom, drawn W; he is guardTop, drawn E), v3 (readability): he stays up on his
    knees and the lock is drawn against open space behind his back (a hammerlock V), like the approved Mount Armbar
    keeps its arm in the air. His near hand is posted on the user's belly (idle). The user's near hand takes that wrist
    and drives it to the mat beside her hip; the guard opens and his posture breaks forward. Side crunch: her shoulders
    come up off the mat, the far arm reaching over his near shoulder onto the triceps; the far hand grips her own wrist
    (figure-four), his elbow bent 90 at her chest. The crank: she turns his forearm back past his hip and up behind his
    back (internal rotation), the hand rising above his back line; he bows forward. IMPACT: the hand pushed on toward
    his head, forearm over his back, shoulder strained. Hold loop: crank pulses."""
    p = Pair('Kimura')
    top = lambda k, db=0, dl=0, **o: F(GTOP(k), bob=tuple(v + db for v in GTOP(k)['bob']), lean=(0, GTOP(k)['lean'][1] + dl), **o)
    bot = lambda k, crunch=0, **o: F(GBOT(k), rot=(270, 10, BOT_DY - 1, False), lean=(0, crunch), **o)
    down = lambda k, **o: F(GTOP(k), bob=(0, 0, 0), lean=(0, 0), ln='fhb-near', lf='fhb-far', af=band(-80, -60),
                            rot=(90, KIM['dx'], KIM['dy'], False), **o)
    opn = dict(ln='scb-near', lf='scb-far')      # guard opened: knees up, feet on the mat
    post, mat, C = KIM['post'], KIM['mat'], KIM['crunch']
    ff = lambda: grip(p, 'b', 'af', 'b', 'an', off=(1, 2), bend=-1, label='figure-four')
    p.add(top(0), bot(0))
    # 1 the user's near hand takes his posted wrist
    p.add(top(1), bot(1, expr='squint'))
    p.hand('a', 'an', 'b', post, label='post'); grip(p, 'b', 'an', 'a', 'an')
    # 2 she drives the wrist to the mat beside her hip and opens the guard; his posture breaks forward
    p.add(top(2, *KIM['brk']), bot(0, expr='squint', **opn))
    p.hand('a', 'an', 'b', lp(p.b[-1], mat), label='pinned'); grip(p, 'b', 'an', 'a', 'an')
    # 3 side crunch: shoulders up, far arm reaching over his near shoulder onto the triceps
    p.add(top(3, KIM['brk'][0] + 1, KIM['brk'][1]), bot(1, C, root=(KIM['hipout'], 0), expr='squint', **opn))
    p.hand('a', 'an', 'b', lp(p.b[-1], mat), label='pinned'); grip(p, 'b', 'an', 'a', 'an'); grip_elbow(p, 'b', 'af', 'a', 'an', label='over the triceps')
    # 4 figure-four: far hand on her own wrist; his arm off the mat, elbow 90 at her chest
    p.add(top(0, 3, 3), bot(0, C, expr='squint', **opn))
    p.hand('a', 'an', 'b', lp(p.b[-1], KIM['trap']), bend=KIM['trapbend'], label='trapped'); grip(p, 'b', 'an', 'a', 'an'); ff()
    # 5 the crank starts: forearm turned back past his hip; she starts back down, he is yanked forward (kneeling over)
    p.add(top(1, *KIM['bow'], an=KIM['crank'][0], expr='squint'), bot(1, C - 2, expr='squint', **opn))
    grip(p, 'b', 'an', 'a', 'an'); ff()
    # 6 he is pulled down chest-first (quarter turn), the arm behind his back; legs close over his back
    # 7 forearm up off his back into the air; 8 IMPACT: the hand pushed on toward his head; 9-11 hold
    for j, (k, arm, ex, cr) in enumerate([(2, 1, 'pain', 6), (3, 2, 'pain', 9), (0, 3, 'pain', 9), (1, 4, 'pain', 8), (2, 5, 'pain', 9), (3, 4, 'pain', 8)]):
        p.add(down(k, an=KIM['crank'][arm], expr=ex, root=(KIM['aside'], 0) if j == 0 else (0, 0)), bot(j % 2, cr, expr='squint'))
        grip(p, 'b', 'an', 'a', 'an'); ff()
    strain(p, 'Kimura', (32, 23), [8, 9, 11], who='a')
    HOLD['Kimura'] = [9, 10, 11]
    SPOT['Kimura'] = ('Guard', 'bottom', GLAY, {'bottomOver': True, 'bottomArmsOverFrom': 4})
    return p.a, p.b, 8, 'Kimura', {}


# his near arm (E fighter, upright: negative = forward toward her, positive = back)
KIM = dict(crunch=9, hipout=4, trap=(39, 34), trapbend=-1, post=(46, 35), mat=(38, 44), brk=(4, 5), bow=(6, 9), dx=-8, dy=4, aside=-8,
           # 5 upright: past his hip; 6-11 turned chest-down (local back = the sky): along his back, up into the air, toward his head
           crank=[band(20, 70), band(25, 150), band(30, 100), band(30, 122), band(28, 128), band(32, 116)])


SUBS['Kimura'] = kimura; INTENT['Kimura'] = kimura.__doc__

PDX['UdeGarami'] = 4   # sideControlTop / sideControlBottom partnerDx
SC_DY = 15             # the bottom unsnapped (same rows as the snapped idle)


def udegarami():
    """Ude Garami (reverse keylock / Kimura grip from Side Control top, user = sideControlTop), v3 (readability, staged
    in the air like the approved Mount Armbar): his near arm is framing on the user's neck (idle). The user's near hand
    catches that wrist and the user posts up off his chest onto the knees (kneeling beside him, torso up), peeling the
    arm off the neck: his upper arm stands straight up from the shoulder, elbow bent 90, forearm turned toward his hips
    (the mirror of the Americana: internal rotation). The far arm threads behind his upper arm onto the user's own
    wrist (figure-four). The lock: the user drives his hand down toward the mat beside his hip while the figure-four
    lifts the elbow; his shoulder strains and rolls up, his hips bridge. Hold loop: lever pulses, bridge 1 px."""
    p = Pair('UdeGarami')
    flat = lambda k, **o: F(SCTOP(k), **o)
    up = lambda k, db=0, dl=0, **o: F(SCTOP(k), rot=(0, 0, 0, False), ln='kneel-near', lf='kneel-far', bob=(10 + db, 10 + db, 11 + db),
                                      lean=(0, 4 + dl), root=UG['post'] if k == -1 else (0, 0), **o)
    bot = lambda k, dy=0, roll=0, **o: F(SCBOT(k), rot=(270, 10, SC_DY + dy, False), lean=(0, roll), **o)
    A, L = UG['arm'], UG['lean']
    ff = lambda: grip(p, 'a', 'af', 'a', 'an', off=(1, 2), bend=-1, label='figure-four')
    p.add(flat(0), bot(0))
    # 1 he pushes on the user's neck; the user's near hand catches the wrist
    p.add(flat(1), bot(1, expr='squint'))
    p.hand('b', 'an', 'a', (33, 19), label='frame'); grip(p, 'a', 'an', 'b', 'an')
    # 2 the user posts up onto the knees (quarter turn up), peeling the arm off the neck; 3 the inverted L
    p.add(up(-1, *L[0], af=band(-45, -100)), bot(0, expr='squint', an=A[0]))
    grip(p, 'a', 'an', 'b', 'an')
    p.add(up(2, *L[1]), bot(1, expr='squint', an=A[1]))
    grip(p, 'a', 'an', 'b', 'an'); grip(p, 'a', 'af', 'b', 'an', off=(1, 1), label='wrist 2')
    # 4 the far hand threads behind his upper arm; 5 figure-four; 6 settle, lever starts; 7 anticipation
    p.add(up(3, *L[1]), bot(0, expr='squint', an=A[1]))
    grip(p, 'a', 'an', 'b', 'an'); grip_elbow(p, 'a', 'af', 'b', 'an', label='behind the elbow')
    for k, arm, l, ex in ((0, A[1], L[1], 'squint'), (1, A[2], L[2], 'pain'), (2, A[2], L[3], 'pain')):
        p.add(up(k, *l), bot(k % 2, expr=ex, an=arm))
        grip(p, 'a', 'an', 'b', 'an'); ff()
    # 8 IMPACT: his hand driven down toward the mat by his hip, elbow levered up, shoulder rolling; 9-11 hold (10 bridges)
    for k, (arm, dy, roll) in enumerate([(A[3], 0, 2), (A[4], 0, 1), (A[5], -1, 2), (A[4], 0, 1)]):
        p.add(up(k % 4, *L[4]), bot(k % 2, dy, roll, an=arm, expr='pain'))
        grip(p, 'a', 'an', 'b', 'an'); ff()
    strain(p, 'UdeGarami', (44, 19), [8, 9, 11])
    HOLD['UdeGarami'] = [9, 10, 11]
    # before the post-up as the Side Control idle pair; from frame 2 the user's arms over everything (grips on his wrist)
    SPOT['UdeGarami'] = ('SideControl', 'top', SCLAY, {'fromFrame': 99, 'aArmsLastFrom': 2})
    return p.a, p.b, 8, 'Ude Garami', {}


# his near arm (lying, local: -90 = sky, 0 = toward his hips, 90 = the mat)
UG = dict(post=(-6, 0), lean=[(3, 2), (1, 3), (2, 5), (2, 6), (3, 7)],
          arm=[band(-80, -60), band(-90, -30), band(-88, -12), band(-84, 10), band(-86, 4), band(-82, 16)])


SUBS['UdeGarami'] = udegarami; INTENT['UdeGarami'] = udegarami.__doc__



def bfx(row):
    if row not in BFX: return None
    r = fxrec(BFX[row], 'strain marks at the locked joint (the approved mountArmbarHit pattern) on the lock and hold frames')
    r['patterns'] = dict(r['patterns'], strain=STRAIN); r['top'] = True
    return r


NEXT = {'Mount': ('mountTop', 'mountBottom'), 'Guard': ('guardTop', 'guardBottom'), 'SideControl': ('sideControlTop', 'sideControlBottom')}


def emit(row):
    """a-list = the E fighter (Pair A), b-list = the W fighter. The user is A when SPOT side is 'top' (Mount/SC/BC tops),
    B when it is 'bottom' (Guard bottom subs): the state names follow the user (sub<Row>) and receiver (sub<Row>Hit)."""
    a, b, act, name_, afx = SUBS[row]()
    n = len(a); assert len(b) == n
    name = 'sub' + row
    for fl in (a, b):
        dy = sum(f['root'][1] for f in fl)
        if dy: fl[-1] = F(fl[-1], root=(fl[-1]['root'][0], fl[-1]['root'][1] - dy))
    pos, side, order, bover = SPOT[row]
    user_is_a = side == 'top'
    na, nb = (name, name + 'Hit') if user_is_a else (name + 'Hit', name)
    hold = HOLD[row]
    pair = lambda other, top: {'rule': f'paired submission from {pos} (user {side}); starts on the {pos} idle pair', 'partner': other, 'partnerDx': PDX[row],
                               'top': top, 'layering': order,
                               **({} if bover == 'plain' else {'mountLayering': {'fromFrame': 0, 'order': order, **({'bottomOver': True} if bover is True else (bover or {}))}}),
                               'position': pos, 'holdFrames': hold, 'holdRule': 'frames looped while the Maintained Submission stands'}
    nxt = NEXT[pos]
    role = lambda st: ('user' if st == name else 'receiver')
    for lst, st, other, tpl, newp, idle in ((a, na, nb, HT, NEW_A, nxt[0]), (b, nb, na, HB, NEW_B, nxt[1])):
        r = role(st)
        s = build(tpl, st, lst, newPoses=newp, status=CAND.format(name_ + ', ' + r), intent=name_ + f' ({r}): ' + INTENT[row].strip(),
                  pair=pair(other, 'self' if lst is a else 'partner'),
                  clips={'rule': f'plays from {idle}; the partner plays {other}; hold loops while the submission stands',
                         st: {'frames': list(range(n)), 'fps': 10, 'next': 'hold'}, 'hold': {'frames': hold, 'fps': 6, 'loop': True}},
                  events=events(n, act, name, f'{name_}: Maintained Submission from {pos} (hold frames loop)') if r == 'user' else None,
                  fx=(bfx(row) if r == 'receiver' else (fxrec(afx, 'squeeze at the joint') if afx else None)),
                  rmRule='per-frame step (screen px)', bobRule='per frame (see intent)')
        s.pop('approved', None)
        if s.get('events') is None: s.pop('events', None)
        if r == 'user': s['sheetRow'] = name_
        flips(s, lst)
        if lst is b: nolag(s, lst)
        s['cell'] = WIDE; save(s, D + st + '.json')
    # upright runs per state (the kneeling/sitting fighter's seat gets hipfill + seatfill there)
    for lst, st in ((a, na), (b, nb)):
        up = [k for k, f in enumerate(lst) if not (f.get('rot') and f['rot'][0])]
        runs = []
        for k in up:
            if runs and runs[-1][1] == k - 1: runs[-1][1] = k
            else: runs.append([k, k])
        if runs: print('FILL', st, *['%d-%d' % tuple(r) for r in runs])
    return na, nb, n


if __name__ == '__main__':
    for r in sys.argv[1:] or list(SUBS): print(*emit(r))
