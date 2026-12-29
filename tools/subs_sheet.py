"""Balance sheet v1 group 6: submissions (2026-12-17). Breakdowns: /mnt/project-files/balance-sheet/submissions-breakdowns-v1.md.

Each row is a paired clip that starts on a position's idle pair (Mount, Guard, Side Control, Back Control, North-South,
Front Headlock), takes the lock on the impact frame (held) and ends on a short hold loop that the testbed repeats while the
Maintained Submission stands (spec pair.holdFrames). States sub<Row> (the user, drawn E) and sub<Row>Hit (the receiver, W).
Built on the throws_sheet.py pair machinery (Pair, contact solving, position frame helpers).

usage: python3 subs_sheet.py <Row> [...]"""
import math, sys, copy
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
import throws_sheet as TS
from throws_sheet import (Pair, F, band, build, save, D, HT, HB, NEW_A, NEW_B, MTOP, MBOT, GTOP, GBOT, SCTOP, SCBOT,
                          MLAY, GLAY, SCLAY, PDX, flips, nolag, events, fxrec, WIDE, CT, BCT, BCB, BCT0, SEATED)

CAND = 'E/W candidate v1 2026-12-17 ({}), awaiting user approval; S/N to author'
SUBS = {}      # row -> builder
INTENT = {}
HOLD = {}      # row -> hold loop frames
SPOT = {}      # row -> (position, user side, layering order, bottomOver)
XPAIR = {}     # row -> extra pair keys (Back Control: legsOver for the idle frames)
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
    if CT.BEND: return CT.bent(fr, pt)
    l = (fr.get('lean') or (0, 0))[1]
    nk = fr.get('neck', 0) if pt[1] <= 22 else 0          # the head kinked at the neck (lean.neck): head points only
    return (pt[0] + l * max(0.0, min(1.0, (44 - pt[1]) / 21)) + nk, pt[1])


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
    strain(p, 'Kimura', (22, 37), [8, 9, 11], who='a')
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


NEXT = {'Mount': ('mountTop', 'mountBottom'), 'Guard': ('guardTop', 'guardBottom'), 'SideControl': ('sideControlTop', 'sideControlBottom'),
        'BackControl': ('backControlTop', 'backControlBottom')}


def emit(row, prefix='sub', noun='submission', stands='Maintained Submission'):
    """a-list = the E fighter (Pair A), b-list = the W fighter. The user is A when SPOT side is 'top' (Mount/SC/BC tops),
    B when it is 'bottom' (Guard bottom subs): the state names follow the user (sub<Row>) and receiver (sub<Row>Hit)."""
    a, b, act, name_, afx = SUBS[row]()
    n = len(a); assert len(b) == n
    name = prefix + row
    for fl in (a, b):
        dy = sum(f['root'][1] for f in fl)
        if dy: fl[-1] = F(fl[-1], root=(fl[-1]['root'][0], fl[-1]['root'][1] - dy))
    pos, side, order, bover = SPOT[row]
    user_is_a = side == 'top'
    na, nb = (name, name + 'Hit') if user_is_a else (name + 'Hit', name)
    hold = HOLD[row]
    pair = lambda other, top: {'rule': f'paired {noun} from {pos} (user {side}); starts on the {pos} idle pair', 'partner': other, 'partnerDx': PDX[row],
                               'top': top, 'layering': order,
                               **({} if bover == 'plain' else {'mountLayering': {'fromFrame': 0, 'order': order, **({'bottomOver': True} if bover is True else (bover or {}))}}),
                               'position': pos, 'holdFrames': hold, 'holdRule': f'frames looped while the {stands} stands',
                               **XPAIR.get(row, {})}
    nxt = NEXT[pos]
    role = lambda st: ('user' if st == name else 'receiver')
    for lst, st, other, tpl, newp, idle in ((a, na, nb, HT, NEW_A, nxt[0]), (b, nb, na, HB, NEW_B, nxt[1])):
        r = role(st)
        s = build(tpl, st, lst, newPoses=newp, status=CAND.format(name_ + ', ' + r), intent=name_ + f' ({r}): ' + INTENT[row].strip(),
                  pair=pair(other, 'self' if lst is a else 'partner'),
                  clips={'rule': f'plays from {idle}; the partner plays {other}; hold loops while the {noun} stands',
                         st: {'frames': list(range(n)), 'fps': 10, 'next': 'hold'}, 'hold': {'frames': hold, 'fps': 6, 'loop': True}},
                  events=events(n, act, name, f'{name_}: {stands} from {pos} (hold frames loop)') if r == 'user' else None,
                  fx=(bfx(row) if r == 'receiver' else (fxrec(afx, 'squeeze at the joint') if afx else None)),
                  rmRule='per-frame step (screen px)', bobRule='per frame (see intent)')
        s.pop('approved', None)
        if s.get('events') is None: s.pop('events', None)
        if r == 'user': s['sheetRow'] = name_
        flips(s, lst)
        if lst is b or prefix != 'sub': nolag(s, lst)   # the user's hip plates and cloth do not trail through a quarter turn either
        if prefix != 'sub' and lst[-1].get('rot', (0,))[0] and not lst[0].get('rot', (0,))[0]:   # nor from the turned last frame into frame 0
            ov = s.setdefault('overlays', {}); ov['noLagFrames'] = sorted({0, 1, *ov.get('noLagFrames', [])})
        if any(f.get('neck') for f in lst):     # head kinked at the neck (character-posed lean.neck)
            s['lean'] = dict(s.get('lean') or {}, neck=[f.get('neck', 0) for f in lst])
        if CT.BEND and s.get('lean'): s['lean'].update(bend='hip', pelvisUpright=True)      # rigid trunk: never a sheared torso (Christopher 2026-12-29)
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


# ------------------------------------------------ arm bars ------------------------------------------------------------
PDX['BackArmBar'] = BCT0['pair']['partnerDx']   # backControlTop / backControlBottom partnerDx (14)


def place_bx(p, local_pt, x):
    """move the receiver along x only so his local point sits on pair-space x"""
    fb = p.b[-1]; P = CT.to_pair(fb, local_pt, 'B', p.ob); ddx = round(x - P[0])
    r = fb.get('root', (0, 0)); fb['root'] = (r[0] - ddx, r[1]); p.ob = (p.ob[0] + ddx, p.ob[1])


def backarmbar():
    """Back Arm Bar (juji gatame from Back Control, user = backControlTop), v1: from the seat belt the user strips his
    near wrist off the chest with both hands (two-on-one, thumbs up) and lifts it across his face; the user's hips slide
    out from behind him and he falls back, his head and shoulders dropping into the user's lap. The user's near leg kicks
    up high and comes down over his face, the far leg over his chest; the user stays sitting up, knees pinched, his arm
    straight up between the thighs with the wrist hugged to the user's chest (thumb up). IMPACT: the user leans back and
    lifts the hips into the elbow (the arm in open space above him, like the approved Mount Armbar); strain beside the
    elbow, his free hand grabs at the user's shin, his heels dig. Hold loop: lean and hip lift pulse."""
    p = Pair('BackArmBar')
    sit = lambda k, db=0, dl=0, **o: F(BCT(k), bob=tuple(v + db for v in BCT(k)['bob']), lean=(0, BCT(k)['lean'][1] + dl), **o)
    lie = lambda k, **o: F(MBOT(k), flip=True, rot=(90, 0, BA['dy'], False), **o)
    # the legs arch over his head (knees up), heels down on his chest either side of the arm: his face shows under the arch
    legs = lambda raise_=False: dict(ln=p.leg('a', 'ba-up', BA['hipn'], BA['kick'], 'pointDR', 1) if raise_ else 'hook-near', lf='hook-far')
    two = lambda: (grip(p, 'a', 'an', 'b', 'an', label='wrist'), grip(p, 'a', 'af', 'b', 'an', off=(-1, 2), label='wrist 2'))
    p.add(sit(0), BCB(0))
    # 1 both hands strip his near wrist off the seat belt (two-on-one)
    p.add(sit(1), BCB(1, expr='squint'))
    two()
    # 2 the wrist lifted across his face; the user's hips slide out (root back), he starts to tip back
    p.add(sit(2, 0, -2, root=(BA['slide'], 0), ln='sitx-near', lf='hook-far'), BCB(2, expr='squint', lean=(-2, -6), an=BA['arm'][0]))
    two()
    # 3 he falls back, head and shoulders into the user's lap; the arm comes up straight
    p.add(sit(3, 1, -1, ln='sitx-near', lf='hook-far'), lie(0, expr='pain', an=BA['arm'][1]))
    place_bx(p, BA['sh'], p.pt_a(BA['hipn'])[0] + BA['shx'])
    two()
    # 4 the near leg kicks up high over his face
    f = sit(0, 1, 0); f.update(legs(True)); p.add(f, lie(1, expr='pain', an=BA['arm'][1]))
    two()
    # 5 the leg chops down over his face, the far leg over his chest, knees pinched on the arm
    f = sit(1, 1, 1); f.update(legs()); p.add(f, lie(0, expr='pain', an=BA['arm'][1]))
    two()
    # 6 anticipation: hugging the wrist to the chest
    f = sit(2, 1, 2); f.update(legs()); p.add(f, lie(1, expr='pain', an=BA['arm'][1]))
    two()
    # 7 IMPACT: leans back, hips up into the elbow; 8-10 hold (lean and hip pulse)
    for j, (dl, hy) in enumerate([(BA['back'], -BA['lift']), (BA['back'] + 1, 0), (BA['back'], -BA['lift']), (BA['back'] + 1, 0)]):
        f = sit(j % 4, 1, 0); f['lean'] = (0, dl); f['root'] = (0, hy - (p.a[-1]['root'][1] if j else 0)); f.update(legs())
        p.add(f, lie(j % 2, expr='pain', an=BA['arm'][2 + j % 2], af=BA['free']))
        two()
    for k in (7, 9):   # beside the elbow, on the side of his hips (open space above his chest)
        e = elbow_pt(p.b[k], p.b[k]['an']); strain(p, 'BackArmBar', (e[0] + BA['strain'][0], e[1] + BA['strain'][1]), [k])
    HOLD['BackArmBar'] = [8, 9, 10]
    # the Back Control idle layering (hooks over his waist) until he lies back; from frame 3 the Mount order
    # (his body, the user's body and legs over him, his arms, the user's arms)
    SPOT['BackArmBar'] = ('BackControl', 'top', MLAY, {'fromFrame': 3})
    XPAIR['BackArmBar'] = {'legsOver': dict(BCT0['pair']['legsOver'], fromFrame=0)}
    return p.a, p.b, 7, 'Back Arm Bar', {}


# taker seated upright (local +x = forward/E); his near arm while lying: -90 = the sky
BA = dict(slide=-4, dy=16, sh=(32, 23), shx=19, hipn=(33, 52), kick=(46, 45),
          back=-3, lift=0, arm=[band(-150, -170), band(-100, -100), band(-106, -106), band(-102, -102)], free=band(-60, -20), strain=(3, 19))

SUBS['BackArmBar'] = backarmbar; INTENT['BackArmBar'] = backarmbar.__doc__

PDX['Omoplata'] = 12   # guardTop / guardBottom partnerDx


def omoplata():
    """Omoplata (Guard bottom, user = guardBottom, drawn W; he is guardTop, drawn E), v1: his near hand is posted on
    the user's belly (idle). She takes the wrist and pins it to the mat by her hip, opens the guard and hip-escapes out
    to that side; her near leg swings up over his near shoulder and chops down, so he is driven chest-down onto the mat
    with the arm trapped under her leg. She sits up beside his hips facing the way he faces, legs over his shoulder
    toward his head, her near arm across his back holding his far hip so he can't roll. His trapped arm is bent at the
    elbow: the upper arm stands up off his shoulder, the forearm runs back toward her hip (internal rotation, the
    Kimura line), an inverted L above his back in open space. IMPACT: she leans forward toward his head and her legs
    drive the elbow forward while the hand stays at her hip: the shoulder cranks; strain beside the shoulder, his free
    hand posts. Hold loop: lean pulses."""
    p = Pair('Omoplata')
    top = lambda k, db=0, dl=0, **o: F(GTOP(k), bob=tuple(v + db for v in GTOP(k)['bob']), lean=(0, GTOP(k)['lean'][1] + dl), **o)
    bot = lambda k, **o: F(GBOT(k), rot=(270, 10, BOT_DY - 1, False), **o)
    down = lambda k, **o: F(GTOP(k), **{**dict(bob=(0, 0, 0), lean=(0, 0), ln='fhb-near', lf='fhb-far', af=band(-80, -60),
                                               rot=(90, OM['dx'], OM['dy'], False)), **o})
    # flattened out: chest on the mat, legs straight back (the quarter turn of the standing legs)
    flat = lambda k, **o: down(k, **{**dict(ln='lying-near', lf='lying-far', rot=(90, OM['dx'], OM['fdy'], False)), **o})
    sit = lambda k, dl=0, **o: F(BCB(k), lean=(-1, OM['lean'] + dl), ln=p.leg('b', 'om-n', OM['hipn'], OM['legn'], 'levelR', 1),
                                 lf=p.leg('b', 'om-f', OM['hipf'], OM['legf'], 'levelR', -1), **o)
    opn = dict(ln='scb-near', lf='scb-far')
    A = OM['arm']
    p.add(top(0), bot(0))
    # 1 she takes his posted wrist
    p.add(top(1), bot(1, expr='squint'))
    p.hand('a', 'an', 'b', KIM['post'], label='post'); grip(p, 'b', 'an', 'a', 'an')
    # 2 pins it to the mat by her hip, the guard opens, his posture breaks forward
    p.add(top(2, *KIM['brk']), bot(0, expr='squint', **opn))
    p.hand('a', 'an', 'b', lp(p.b[-1], KIM['mat']), label='pinned'); grip(p, 'b', 'an', 'a', 'an')
    # 3 hip escape out to the side, the near leg swings up over his near shoulder
    p.add(top(3, KIM['brk'][0] + 1, KIM['brk'][1] + 1), bot(1, root=(OM['hipout'], 0), expr='squint', lf='scb-far',
                                                          ln=p.leg('b', 'om-swing', (31, 40), OM['swing'], 'toe30k', 1)))
    p.hand('a', 'an', 'b', lp(p.b[-1], KIM['mat']), label='pinned'); grip(p, 'b', 'an', 'a', 'an')
    # 4 the leg chops down: he is driven chest-down, the arm folded under her leg (upper arm up, forearm back)
    p.add(down(0, an=A[0], expr='pain', root=(OM['aside'], 0)), bot(0, expr='squint', lf='scb-far',
                                                                    ln=p.leg('b', 'om-chop', (31, 40), OM['chop'], 'toe30k', 1)))
    # 5 she sits up beside his hips facing his head, legs over his shoulder
    p.add(flat(1, an=A[1], expr='pain'), sit(0, -2, expr='squint'))
    place_bx(p, OM['seat'], p.pt_a(OM['his_sh'])[0] - OM['gap'])
    # 6 her near hand across his back to the far hip; anticipation
    p.add(flat(2, an=A[1], expr='pain'), sit(1, 0, expr='squint'))
    p.hand('b', 'an', 'a', OM['back'], label='far hip')
    # 7 IMPACT: she leans toward his head, the elbow driven forward, the hand stays at her hip; 8-10 hold
    for j in range(4):
        p.add(flat(j % 4, an=A[2 + j % 2], af=OM['post'], expr='pain'), sit(j % 4, OM['crank'] - (j % 2), expr='squint'))
        p.hand('b', 'an', 'a', OM['back'], label='far hip')
    for k in (7, 9):   # beside the elbow, on the head side (open space over his shoulder)
        e = elbow_pt(p.a[k], p.a[k]['an']); strain(p, 'Omoplata', (e[0] + OM['strain'][0], e[1] + OM['strain'][1]), [k], who='a')
    HOLD['Omoplata'] = [8, 9, 10]
    # guard idle order (her legs over him) until she sits up; from 5: her body, his body, her hips and legs again over
    # him (rows >= legrow: sitting beside him on the camera side, legs across his shoulder), her arms (across his back),
    # his arms last (the bent arm in the air)
    SPOT['Omoplata'] = ('Guard', 'bottom', GLAY, {'bottomOver': True, 'bottomOverUntil': 5, 'bottomLegsOverFrom': 5, 'bottomLegsOverRow': OM['legrow']})
    return p.a, p.b, 7, 'Omoplata', {}


# he is chest-down (local: 0 = toward his hips, 90 = the sky, 180 = toward his head); she sits upright facing E
OM = dict(dx=-8, dy=4, fdy=12, aside=-6, legrow=47, hipout=4, swing=(43, 31), chop=(45, 40), lean=3, crank=6,
          seat=(31, 50), his_sh=(32, 23), gap=10, hipn=(33, 52), hipf=(31, 52), legn=(45, 44), legf=(46, 46), back=(26, 36),
          arm=[band(110, 60), band(140, 95), band(158, 100), band(162, 96)], post=band(-60, -90), strain=(1, -6))

SUBS['Omoplata'] = omoplata; INTENT['Omoplata'] = omoplata.__doc__


# ------------------------------------------------ leg locks -----------------------------------------------------------
PDX['StraightAnkleLock'] = 12   # guardTop / guardBottom partnerDx
PDX['ToeHold'] = 12


def legpt(fr, leg):
    """the ankle point of a lying fighter's leg pose (its own frame)"""
    return tuple(next(q for q in NEW_B + NEW_A if q['name'] == leg)['ankle']) if isinstance(leg, str) else tuple(leg['ankle'])


def straightanklelock():
    """Straight Ankle Lock (Guard top, user = guardTop, drawn E), v1: the user posts both hands on her hips and opens
    the closed guard; her near leg comes up and the user scoops it, the near arm wrapping under the Achilles so her foot
    sits in the user's near armpit. The user falls back to sit, the near foot on her hip, and locks a figure-four (near
    hand on his own far wrist) under her heel. Her leg is straight from her hip to the user's armpit, in open space
    between them. IMPACT: the user arches back, the forearm blade drives up into the Achilles: the foot is cranked
    (plantar flexion); strain beside her ankle, her free foot pushes on the user's knee. Hold loop: arch pulses."""
    p = Pair('StraightAnkleLock')
    top = lambda k, db=0, dl=0, **o: F(GTOP(k), bob=tuple(v + db for v in GTOP(k)['bob']), lean=(0, GTOP(k)['lean'][1] + dl), **o)
    bot = lambda k, dy=0, **o: F(GBOT(k), rot=(270, 10, BOT_DY - 1 + dy, False), **o)
    sit = lambda k, dl=0, **o: F(BCT(k), lean=(0, SA['lean'] + dl), lf='sitx-far',
                                 ln=p.leg('a', 'sa-hip', SA['hipn'], SA['foot'], 'levelR', -1), **o)
    opn = dict(ln='scb-near', lf='scb-far')
    up = lambda tag, ank: p.leg('b', tag, (32, 42), ank, 'toe30k', 1)
    p.add(top(0), bot(0))
    # 1 both hands on her hips, the guard breaking open
    p.add(top(1, 1, 1), bot(1, expr='squint'))
    p.hand('a', 'an', 'b', SA['hips'], label='hips'); p.hand('a', 'af', 'b', SA['hips'], label='hips 2')
    # 2 guard open, her near leg comes up; the near arm scoops it
    lg = up('sa-rise', SA['rise'])
    p.add(top(2, 1, 2), bot(0, expr='squint', ln=lg, lf='scb-far'))
    p.hand('a', 'an', 'b', SA['rise'], label='under the heel'); p.hand('a', 'af', 'b', SA['hips'], label='hips')
    # 3 falls back to sit, her foot in his armpit: the leg straight up to him, her hips lifting
    for k, (lean, ank, ex, bdy) in enumerate([(-1, SA['lock'], 'squint', -1), (0, SA['lock'], 'squint', -1), (1, SA['lock'], 'squint', -1),
                                               (SA['arch'], SA['crank'], 'pain', -2), (SA['arch'] + 1, SA['lock'], 'pain', -1),
                                               (SA['arch'], SA['crank'], 'pain', -2), (SA['arch'] + 1, SA['lock'], 'pain', -1)]):
        lg = up('sa-leg', ank)
        p.add(sit(k % 4, lean, root=(SA['back'], 0) if k == 0 else (0, 0), expr='squint' if k < 3 else 'pain'),
              bot(k % 2, bdy, expr=ex, ln=lg, lf='scb-far', af=band(-40, -60)))
        if k == 0: place_bx(p, (32, 42), p.pt_a((33, 52))[0] + SA['gap'])
        p.hand('a', 'an', 'b', ank, bend=-1, label='blade under the Achilles')
        if k >= 1: grip(p, 'a', 'af', 'a', 'an', off=(1, 1), bend=-1, label='figure-four')
        else: p.hand('a', 'af', 'b', ank, label='heel')
    for k in (6, 8):
        q = p.pt_b(SA['crank']); x, y = CT.to_local(p.b[k], (q[0], q[1]), 'B', p.ob) if False else SA['crank']
        strain(p, 'StraightAnkleLock', (x + SA['strain'][0], y + SA['strain'][1]), [k])
    HOLD['StraightAnkleLock'] = [7, 8, 9]
    SPOT['StraightAnkleLock'] = ('Guard', 'top', GLAY, True)
    return p.a, p.b, 6, 'Straight Ankle Lock', {}


# the user (E, upright / seated); her near leg while lying (local: +x = the sky, +y = toward her feet = toward the user)
SA = dict(hips=(30, 44), rise=(42, 50), lock=(44, 47), crank=(45, 46), back=-6, gap=12, lean=-3, arch=-6, hipn=(33, 52), foot=(45, 47),
          strain=(9, -2))

SUBS['StraightAnkleLock'] = straightanklelock; INTENT['StraightAnkleLock'] = straightanklelock.__doc__


def toehold():
    """Toe Hold (Guard top, user = guardTop, drawn E), v1: the user opens the closed guard with both hands on her knees;
    her near foot drops beside the user's hip. The user's far hand takes the top of that foot (toes), the knee folds up
    and the foot is lifted to the user's chest; the near arm threads under her ankle and grips the user's own far wrist
    (figure-four on the foot, like a Kimura on the ankle). Her bent leg stands in open space in front of the user's
    chest. IMPACT: the user turns the shoulders away and drives the toes down and in toward her seat (plantar flexion and
    inversion: the foot twists); strain beside the ankle, her far foot pushes the user's hip. Hold loop: twist pulses."""
    p = Pair('ToeHold')
    top = lambda k, db=0, dl=0, **o: F(GTOP(k), bob=tuple(v + db for v in GTOP(k)['bob']), lean=(0, GTOP(k)['lean'][1] + dl), **o)
    bot = lambda k, dy=0, **o: F(GBOT(k), rot=(270, 10, BOT_DY - 1 + dy, False), **o)
    def fold(tag, ank):   # the scb-near thigh (knee up toward the sky), the shin out level toward the user, foot in his hands
        q = {'name': p.pose_name('b', tag), 'construction': 'band', 'hipX': 32, 'hipRow': 42, 'kneeX': TH['kneeup'][0], 'kneeRow': TH['kneeup'][1],
             'ankle': list(ank), 'foot': 'pointDL'}
        NEW_B.append(q); return q['name']
    p.add(top(0), bot(0))
    # 1 both hands on her knees, opening the guard
    p.add(top(1, 0, 1), bot(1, expr='squint'))
    p.hand('a', 'an', 'b', TH['knee'], label='knee'); p.hand('a', 'af', 'b', TH['knee'], label='knee 2')
    # 2 guard open: her near foot drops by the user's hip; the far hand reaches for the toes
    p.add(top(2, 0, 2, root=(TH['back'], 0)), bot(0, expr='squint', ln='scb-near', lf='scb-far'))
    p.hand('a', 'af', 'b', legpt(None, 'scb-near'), label='toes')
    # 3 the knee folds up, the foot lifted; 4 near arm under the ankle onto the own wrist; 5 anticipation
    for k, (ank, dl, ex) in enumerate([(TH['lift'], 2, 'squint'), (TH['lock'], 1, 'squint'), (TH['lock'], 2, 'squint')]):
        lg = fold('th-leg', ank)
        p.add(top((k + 3) % 4, 0, dl), bot(k % 2, expr=ex, ln=lg, lf='scb-far'))
        p.hand('a', 'af', 'b', (ank[0] + 1, ank[1] + 2), label='toes')
        if k: grip(p, 'a', 'an', 'a', 'af', off=(-1, 1), bend=-1, label='figure-four')
    # 6 IMPACT: shoulders turned away, the toes driven down toward her seat (the foot twists); 7-9 hold
    for k, (ank, dl, bdy) in enumerate([(TH['crank'], TH['twist'], -1), (TH['lock'], TH['twist'] - 1, 0), (TH['crank'], TH['twist'], -1), (TH['lock'], TH['twist'] - 1, 0)]):
        lg = fold('th-leg', ank)
        p.add(top(k % 4, 0, dl), bot(k % 2, bdy, expr='pain', ln=lg, lf='scb-far', af=band(-60, -40)))
        p.hand('a', 'af', 'b', (ank[0] + 1, ank[1] + 2), label='toes'); grip(p, 'a', 'an', 'a', 'af', off=(-1, 1), bend=-1, label='figure-four')
    for k in (6, 8):
        strain(p, 'ToeHold', (TH['crank'][0] + TH['strain'][0], TH['crank'][1] + TH['strain'][1]), [k])
    HOLD['ToeHold'] = [7, 8, 9]
    SPOT['ToeHold'] = ('Guard', 'top', GLAY, True)
    return p.a, p.b, 6, 'Toe Hold', {}


TH = dict(back=-12, knee=(44, 48), kneeup=(45, 43), lift=(43, 49), lock=(44, 50), crank=(42, 51), twist=4, bend=1, strain=(8, -14))

SUBS['ToeHold'] = toehold; INTENT['ToeHold'] = toehold.__doc__



# ------------------------------------------------ triangles -----------------------------------------------------------
from guardmoves import fr
from gen import load
FT0, FTH0 = load(D + 'clinchFlyingTriangle.json'), load(D + 'clinchFlyingTriangleHit.json')   # approved triangle lock
NEW_A += TS._borrow({'legs': {'poses': list(NEW_A)}}, [FTH0]); NEW_B += TS._borrow({'legs': {'poses': list(NEW_B)}}, [FT0])
PDX['TriangleChoke'] = 12   # guardTop / guardBottom partnerDx


def xleg(p, who, tag, hip, knee, ankle, foot='pointDL'):
    """an explicit leg pose (hip, knee, ankle in the fighter's own upright frame): lying legs folded past 90 at the hip,
    where leg_to's two-link solve picks the wrong knee side"""
    q = {'name': p.pose_name(who, tag), 'construction': 'band', 'hipX': round(hip[0]), 'hipRow': round(hip[1]), 'kneeX': round(knee[0]),
         'kneeRow': round(knee[1]), 'ankle': [round(ankle[0]), round(ankle[1])], 'foot': foot}
    (NEW_A if who == 'a' else NEW_B).append(q); return q['name']


def tri_entry(p, top, bot, opn):
    """Guard idle to the hips-up moment (frames 0-3), shared by the triangles"""
    p.add(top(0), bot(0))
    # 1 she takes his posted wrist
    p.add(top(1), bot(1, expr='squint'))
    p.hand('a', 'an', 'b', KIM['post'], label='post'); grip(p, 'b', 'an', 'a', 'an')
    # 2 pulls it in across her chest, guard open, near foot on his hip; his posture breaks forward
    p.add(top(2, *KIM['brk']), bot(0, expr='squint', **opn))
    p.hand('a', 'an', 'b', TR['chest_in'], bend=-1, label='arm in'); grip(p, 'b', 'an', 'a', 'an')
    # 3 head pulled down, hips back and up, the near leg swings up past his head
    p.add(top(3, *TR['bow']), bot(1, TR['lift'] // 2, root=(TR['slide'], 0), expr='squint', lf='scb-far',
                                  ln=p.leg('b', 'tr-up', (32, 42), TR['up'], 'pointUL', 1)))
    p.hand('a', 'an', 'b', TR['chest_in'], bend=-1, label='arm in')
    for arm in ('an', 'af'): p.hand('b', arm, 'a', lp(p.a[-1], TR['head']), label='back of the head')


def trianglechoke():
    """Triangle Choke (Guard bottom, user = guardBottom, drawn W; he is guardTop, drawn E), v1: his near hand is posted on
    the user's belly (idle). She takes that wrist and pulls it in across her chest (one arm in, the far arm out), opens
    the guard with a foot on his hip, pulls his head down and swings her hips back and up (shoulders stay on the mat):
    he is bowed forward over her raised hips, chest over her pelvis. Her far leg goes over his far shoulder and its shin
    across the back of his neck; her near leg comes up beside his trapped arm and its knee pit closes over that ankle
    (the figure-four): the knot sits on top of his neck, against open space, his face down between her thighs. IMPACT:
    she pulls his head down and her knees toward her chest, hips up (the loop shrinks, the choke bites); strain beside
    his head on the open side, his free hand posts on the mat. Hold loop: squeeze pulses."""
    p = Pair('TriangleChoke')
    top = lambda k, db=0, dl=0, **o: F(GTOP(k), bob=tuple(v + db for v in GTOP(k)['bob']), lean=(0, GTOP(k)['lean'][1] + dl), **o)
    bot = lambda k, lift=0, **o: F(GBOT(k), rot=(270, 10, BOT_DY - 1 - lift, False), lean=(0, -lift), **o)
    opn = dict(ln='scb-near', lf='scb-far')
    def her(pt):   # a pair-space point in her own (lying) frame
        return CT.to_local(p.b[-1], pt, 'B', p.ob)
    def his(pt):   # one of his body points in pair space (upright frames: lean applied)
        return p.pt_a(pt if p.a[-1].get('rot') else lp(p.a[-1], pt))
    def wrap(tag, sq=0):
        nb = his(TR['neck']); hp = p.pt_b(lp(p.b[-1], (32, 42)))
        kn = her((nb[0] + TR['nk'][0], nb[1] + TR['nk'][1] + sq)); an = her((nb[0] + TR['na'][0], nb[1] + TR['na'][1] + sq))
        fk = her((nb[0] + TR['fk'][0], nb[1] + TR['fk'][1] + sq)); fa = her((nb[0] + TR['fa'][0], nb[1] + TR['fa'][1] + sq))
        return xleg(p, 'b', tag + 'n', (32, 42), kn, an, TR['nfoot']), xleg(p, 'b', tag + 'f', (31, 42), fk, fa, TR['ffoot'])
    def seat():   # the back of his neck just above / behind her raised hip
        h = p.pt_b(lp(p.b[-1], (32, 42))); p.place_a(TR['neck'], (h[0] + TR['cx'], 0))
    down = lambda k, **o: F(GTOP(k), **{**dict(bob=(0, 0, 0), lean=(0, 0), ln='fhb-near', lf='fhb-far',
                                               rot=(90, TR['dx'], TR['dy'], False)), **o})
    tri_entry(p, top, bot, opn)
    # 4 on: the approved Flying Triangle lock (clinchFlyingTriangle frames 9-13, mirrored roles): her legs locked up round
    # his head and near arm, he is on his knees with the head pulled down below his shoulders; spacing as there (21 px
    # between the pair origins). 4 = pulled down (in-between), 5 = the legs closed, 6-8 = the squeeze builds,
    # 9 IMPACT = the squeeze peak (head pulled deeper), 10-12 hold (rest, squeeze, peak)
    for j, k in enumerate(TR['ft']):
        fa = F(fr(FTH0, k), root=(0, 0), flip=False); fb = F(fr(FT0, k), root=(0, 0), flip=False, expr='squint')
        if j == 0:   # in-between: being pulled down, the head not yet under his shoulders
            b0 = fa['bob']; fa['bob'] = (b0[0] - 3, b0[1] - 8, b0[2] - 3); fa['lean'] = (fa['lean'][0], fa['lean'][1] - 4)
        if j in TR['peak']:   # the squeeze: head pulled a little deeper
            b0 = fa['bob']; fa['bob'] = (b0[0], b0[1] + 1, b0[2] + 1)
        if j >= 4 and fa.get('expr') is None: fa['expr'] = 'pain'
        p.add(fa, fb)
        if j == 0:
            d = TR['gap'] - (p.ob[0] - p.oa[0]); r = p.b[-1]['root']; p.b[-1]['root'] = (r[0] - d, r[1]); p.ob = (p.ob[0] + d, p.ob[1])
    for k in (9, 12):
        strain(p, 'TriangleChoke', TR['strain'], [k], who='a')
    HOLD['TriangleChoke'] = [10, 11, 12]
    SPOT['TriangleChoke'] = ('Guard', 'bottom', GLAY, {'bottomOver': True, 'bottomUpperOverFrom': 4, 'bottomUpperOverRow': T3['urow'], 'bottomUpperOverCol': T3['ucol']})
    return p.a, p.b, 9, 'Triangle Choke', {}


# his frame (upright kneeling, bowed: the Kimura bow); targets for her legs relative to the back of his neck (pair space)
TR = dict(bow=(6, 9), lift=6, slide=-6, cx=-3, dx=-4, dy=6, gap=21, ft=[9, 9, 10, 11, 10, 12, 13, 11, 12], peak=(5, 8), chest=(34, 30), chest_in=(36, 32), up=(46, 44), neck=(29, 20), head=(31, 12),
          nk=(-2, 6), na=(3, -3), fk=(5, 3), fa=(-1, -4), nfoot='pointUL', ffoot='pointUL', sq=1,
          arm=band(170, 150), post=band(-40, -20), strain=(39, 5))



def trianglechoke2():
    """Triangle Choke (Guard bottom, user = guardBottom, drawn W; he is guardTop, drawn E), v2 (Christopher 2026-12-18:
    "needs much more development"): staged on the anatomy instead of reusing the Flying Triangle hold. His near hand
    is posted on her belly (idle). 1 two-on-one on that wrist. 2 she strips it and pins it to the mat by her hip (the
    near arm OUT of the loop; the far arm stays IN), the guard opens. 3 her far hand takes a collar tie behind his head
    and her near leg shoots straight up past his near shoulder, high in the air. 4 the leg chops down over the back of
    his neck and the collar tie drags him forward: his posture breaks, hips up on his knees, chest sloping down. 5-6 she
    shrimps her hips back out from under him so his head comes down between her thighs at her crotch (the angle); the
    far hand pulls her own near ankle down. 7 her far knee comes up and its knee pit closes over that ankle on top of his
    neck: the figure-four sits above his back against open space. 8 hips up, both hands on his head. 9 the squeeze
    winds up (knees open). 10 IMPACT: knees clamp down and the head is pulled into the loop; strain above the knot,
    his face in pain. 11-13 hold: squeeze pulses."""
    p = Pair('TriangleChoke')
    top = lambda k, db=0, dl=0, **o: F(GTOP(k), bob=tuple(v + db for v in GTOP(k)['bob']), lean=(0, GTOP(k)['lean'][1] + dl), **o)
    bot = lambda k, lift=0, **o: F(GBOT(k), rot=(270, 10, BOT_DY - 1 - lift, False), lean=(0, -lift), **o)
    down = lambda k, sl, **o: F(GTOP(k), **{**dict(bob=(0, 0, 0), lean=(0, sl), ln='fhb-near', lf='fhb-far', af=T2['in'],
                                                   rot=(90, 0, T2['dy'], False)), **o})
    opn = dict(ln='scb-near', lf='scb-far')
    his = lambda q: p.pt_a(lp(p.a[-1], q))
    her = lambda P: CT.to_local(p.b[-1], P, 'B', p.ob)
    def lock(near, far, sq=0):
        """legs from pair-space targets around the back of his neck: near (knee, ankle), far (knee, ankle) offsets"""
        n = his(T2['neck'])
        pt = lambda d: her((n[0] + d[0], n[1] + d[1] + sq))
        out = {}
        if near: out['ln'] = xleg(p, 'b', 'tc2n', (32, 42), pt(near[0]), pt(near[1]), near[2])
        if far: out['lf'] = xleg(p, 'b', 'tc2f', (31, 42), pt(far[0]), pt(far[1]), far[2])
        p.b[-1].update(out)
    def crotch():   # slide her so her crotch sits just under his crown
        c = his(T2['crown']); q = p.pt_b(lp(p.b[-1], T2['crotch'])); d = round(c[0] + T2['cx'] - q[0])
        r = p.b[-1].get('root', (0, 0)); p.b[-1]['root'] = (r[0] - d, r[1]); p.ob = (p.ob[0] + d, p.ob[1])
    p.add(top(0), bot(0))
    # 1 two-on-one on his posted wrist
    p.add(top(1), bot(1, expr='squint'))
    p.hand('a', 'an', 'b', KIM['post'], label='post'); grip(p, 'b', 'an', 'a', 'an'); grip(p, 'b', 'af', 'a', 'an', off=(1, 2))
    # 2 stripped and pinned to the mat by her hip (arm out); guard open
    p.add(top(2, *KIM['brk']), bot(0, expr='squint', **opn))
    p.hand('a', 'an', 'b', lp(p.b[-1], KIM['mat']), label='pinned'); grip(p, 'b', 'an', 'a', 'an')
    # 3 collar tie, the near leg shoots straight up past his near shoulder
    p.add(top(3, *T2['bow']), bot(1, 2, expr='squint', lf='scb-far', ln=p.leg('b', 'tc2-up', (32, 42), T2['up'], 'pointUL', 1)))
    p.hand('a', 'an', 'b', lp(p.b[-1], KIM['mat']), label='pinned'); grip(p, 'b', 'an', 'a', 'an')
    p.hand('b', 'af', 'a', lp(p.a[-1], T2['tie']), label='collar tie')
    # 4 the leg chops down over the back of his neck, posture broken: hips up, chest sloping down
    p.add(down(0, T2['slope'] - 3, an=T2['out'], expr='pain'), bot(0, 2, expr='squint', lf='scb-far'))
    crotch(); r = p.b[-1]['root']; p.b[-1]['root'] = (r[0] + T2['lag'], r[1]); p.ob = (p.ob[0] - T2['lag'], p.ob[1])
    lock((T2['chop'][0], T2['chop'][1], 'pointUL'), None)
    p.hand('b', 'af', 'a', T2['tie'], label='collar tie'); p.hand('b', 'an', 'a', T2['tie'], label='collar tie 2')
    # 5 hips back out from under him: his head comes down between her thighs; 6 the far hand pulls her near ankle down
    for j in range(2):
        p.add(down(1 + j, T2['slope'] - 1 + j, an=T2['out'], expr='pain'), bot(j, 3, expr='squint', lf='scb-far')); crotch()
        lock((T2['nk'], T2['na'], 'pointUL'), None)
        p.hand('b', 'an', 'a', T2['tie'], label='head')
        if j: own_arm(p, 'b', 'af', p.b[-1]['ln'] and tuple(next(q for q in NEW_B if q['name'] == p.b[-1]['ln'])['ankle']), bend=1)
        else: p.hand('b', 'af', 'a', T2['tie'], label='head 2')
    # 7 the far knee closes over the ankle (figure-four); 8 hips up, both hands on the head; 9 wind-up;
    # 10 IMPACT clamp; 11-13 hold
    for j, (sq, lift, sl, ex) in enumerate([(0, 3, 0, 'pain'), (0, 4, 0, 'pain'), (-1, 4, 0, 'pain'), (T2['sq'], 5, 1, 'pain'),
                                            (0, 4, 0, 'pain'), (T2['sq'], 5, 1, 'pain'), (0, 4, 0, 'pain')]):
        p.add(down((3 + j) % 4, T2['slope'] + sl, an=T2['out'], expr=ex), bot(j % 2, lift, expr='squint')); crotch()
        lock((T2['nk'], T2['na'], 'pointUL'), (T2['fk'], T2['fa'], 'pointDL'), sq)
        for arm in ('an', 'af'): p.hand('b', arm, 'a', T2['tie'], label='head')
    for k in (10, 12):
        n = his(T2['neck']); x, y = CT.to_local(p.a[k], (n[0] + T2['strain'][0], n[1] + T2['strain'][1]), 'A', (0, 0))
        BFX.setdefault('TriangleChoke', {}).setdefault(k, [])
    HOLD['TriangleChoke'] = [11, 12, 13]
    SPOT['TriangleChoke'] = ('Guard', 'bottom', GLAY, {'bottomOver': True, 'bottomUpperOverFrom': 4, 'bottomUpperOverRow': T3['urow'], 'bottomUpperOverCol': T3['ucol']})
    return p.a, p.b, 10, 'Triangle Choke', {}


# his local (upright) points: crown, back of the neck, collar-tie point; offsets (pair space) of her leg joints from the
# back of his neck: near knee / ankle (the choking leg over his near shoulder), far knee / ankle (its knee pit over the ankle)
T2 = dict(bow=(4, 6), up=(46, 43), tie=(28, 12), crown=(33, 12), crotch=(36, 42), cx=0, lag=4, dy=4, slope=8,
          neck=(28, 19), chop=((0, -9), (-5, -5)), nk=(0, -7), na=(-6, -3), fk=(-4, -8), fa=(-9, -2), sq=1,
          out=band(-20, -10), **{'in': band(-150, -170)}, strain=(-6, -12))



def trianglechoke3():
    """Triangle Choke (Guard bottom, user = guardBottom, drawn W; he is guardTop, drawn E), v2 (Christopher 2026-12-18:
    "needs much more development"): every stage of the entry gets its own key, and the lock is built from the anatomy
    of the triangle (neck and one arm inside the loop, the head pulled down, her hips up). 0 Guard idle (his near hand
    posted on her belly). 1 two-on-one: both her hands on that wrist. 2 she strips it and pins it to the mat by her hip:
    the near arm is OUT of the loop, the far arm stays IN; the guard opens, his posture starts to break. 3 her far hand
    takes a collar tie and her near leg shoots straight up past his near shoulder. 4 the leg chops down over the back of
    his neck; the collar tie drags his head down. 5 the angle: her hips slide out and up so his head comes down to her
    crotch; her far hand pulls her own near shin down. 6 her far knee comes up and its knee pit closes over the near
    ankle on top of his neck: the figure-four sits on top of his shoulders, his face (in pain) just out of the loop.
    7 both hands pull his head down, hips up. 8 wind-up: the knees open a touch, his free hand pushes her knee.
    9 IMPACT: knees clamp down, hips up, his head pulled into the loop; strain above the knot in open space.
    10-12 hold: rest (pushing her knee), squeeze (strain), rest (tapping her leg)."""
    p = Pair('TriangleChoke')
    top = lambda k, db=0, bh=0, ba=0, dl=0, **o: F(GTOP(k), bob=(GTOP(k)['bob'][0] + db, GTOP(k)['bob'][1] + bh, GTOP(k)['bob'][2] + ba),
                                                  lean=(0, GTOP(k)['lean'][1] + dl), **o)
    bot = lambda k, lift=0, ry=0, **o: F(GBOT(k), rot=(270, 10, BOT_DY - 1 - lift - ry, False), lean=(0, -lift), **o)
    opn = dict(ln='scb-near', lf='scb-far')
    his = lambda q: p.pt_a(lp(p.a[-1], q))
    her = lambda P: CT.to_local(p.b[-1], P, 'B', p.ob)
    def legs(near, far=None, sq=0):
        """her legs from pair-space offsets around the nape of his neck: (knee, ankle, foot)"""
        n = his(T3['base']); pt = lambda d, s=0: her((n[0] + d[0], n[1] + d[1] + s))
        out = {'ln': xleg(p, 'b', 'tc3n', (32, 42), pt(near[0], sq), pt(near[1]), near[2])}
        if far: out['lf'] = xleg(p, 'b', 'tc3f', (31, 42), pt(far[0], sq), pt(far[1]), far[2])
        p.b[-1].update(out)
    def under():   # her hip under his face (her root along x only)
        c = his(T3['base']); q = p.pt_b(lp(p.b[-1], (32, 42))); d = round(c[0] + T3['hx'] - q[0])
        r = p.b[-1].get('root', (0, 0)); p.b[-1]['root'] = (r[0] - d, r[1]); p.ob = (p.ob[0] + d, p.ob[1])
    mat = lambda: p.hand('a', 'an', 'b', lp(p.b[-1], KIM['mat']), label='pinned')
    p.add(top(0), bot(0))
    # 1 two-on-one on the posted wrist
    p.add(top(1), bot(1, expr='squint'))
    p.hand('a', 'an', 'b', KIM['post'], label='post'); grip(p, 'b', 'an', 'a', 'an'); grip(p, 'b', 'af', 'a', 'an', off=(1, 2))
    # 2 stripped and pinned to the mat by her hip (arm out); guard open
    p.add(top(2, *T3['k2']), bot(0, expr='squint', **opn)); mat(); grip(p, 'b', 'an', 'a', 'an')
    # 3 collar tie: his head is pulled down, her hips start out from under him
    p.add(top(3, *T3['k3']), bot(1, 2, root=(T3['slide'], 0), expr='squint', **opn))
    mat(); grip(p, 'b', 'an', 'a', 'an'); p.hand('b', 'af', 'a', lp(p.a[-1], T3['tie']), label='collar tie')
    # 4 the near leg shoots up over his near shoulder, high above his back
    p.add(top(0, *T3['k4']), bot(0, 3, expr='squint', lf='scb-far')); under(); mat()
    legs(T3['kick']); p.hand('b', 'af', 'a', lp(p.a[-1], T3['tie']), label='collar tie'); grip(p, 'b', 'an', 'a', 'an')
    # 5 chop: the leg comes down over the back of his neck, the head dragged lower
    p.add(top(1, *T3['k45'], expr='pain'), bot(1, 4, expr='squint', lf='scb-far')); under(); mat()
    legs(T3['chop']); p.hand('b', 'af', 'a', lp(p.a[-1], T3['tie']), label='collar tie'); p.hand('b', 'an', 'a', lp(p.a[-1], T3['tie']), label='tie 2')
    # 5 the angle: hips out and up, head down to her crotch; far hand pulls her own near shin
    p.add(top(2, *T3['k5'], expr='pain'), bot(0, 5, expr='squint', lf='scb-far')); under(); mat()
    legs(T3['near']); p.hand('b', 'an', 'a', lp(p.a[-1], T3['tie']), label='head')
    q = next(x for x in NEW_B if x['name'] == p.b[-1]['ln']); own_arm(p, 'b', 'af', tuple(q['ankle']))
    # 6 lock; 7 both hands; 8 wind-up; 9 IMPACT; 10-12 hold
    seq = [('k6', 6, 0, 'grip'), ('k7', 7, 0, 'mat'), ('k8', 7, -1, 'push'), ('k9', 8, T3['sq'], 'mat'),
           ('k8', 7, 0, 'push'), ('k9', 8, T3['sq'], 'mat'), ('k8', 7, 0, 'mat')]
    for j, (key, lift, sq, hand) in enumerate(seq):
        p.add(top((3 + j) % 4 if j < 6 else 3, *T3[key], expr='pain'), bot((j + 1) % 2, lift, ry=T3['ry'], expr='squint')); under()
        legs(T3['near'], T3['far'], sq)
        # v2.2 (Christopher 2026-12-18): she pulls his trapped arm straight across her body to her hip to close the
        # triangle (her near hand on his wrist, harder on the squeeze frames); her far hand pulls his head down
        p.hand('a', 'an', 'b', T3['pull'] if sq > 0 else T3['hold'], bend=T3['abend'], label='arm pulled across')
        grip(p, 'b', 'an', 'a', 'an')
        if j == 0:
            q = next(x for x in NEW_B if x['name'] == p.b[-1]['ln']); own_arm(p, 'b', 'af', tuple(q['ankle']))
        else:
            p.hand('b', 'af', 'a', lp(p.a[-1], T3['tie']), label='head')
    for k in (10, 12):
        strain(p, 'TriangleChoke', (T3['nape'][0] + T3['strain'][0], T3['nape'][1] + T3['strain'][1]), [k], who='a')
    HOLD['TriangleChoke'] = [11, 12, 13]
    SPOT['TriangleChoke'] = ('Guard', 'bottom', GLAY, {'bottomOver': True, 'bottomUpperOverFrom': 4, 'bottomUpperOverRow': T3['urow'], 'bottomUpperOverCol': T3['ucol']})
    return p.a, p.b, 10, 'Triangle Choke', {}


# his bow per key (body bob, head bob, arms bob, head lean); her legs as pair offsets from the nape of his neck
T3 = dict(k2=(1, 2, 1, 3), k3=(2, 6, 3, 7), k4=(2, 9, 4, 9), k45=(2, 12, 5, 10), k5=(2, 14, 5, 11),
          k6=(2, 16, 5, 12), k7=(2, 17, 5, 12),
          k8=(2, 16, 4, 12), k9=(2, 18, 6, 12), slide=-8, upk=(39, 41), up=(46, 39), tie=(30, 10), face=(37, 14), nape=(28, 20), hx=3, ry=0, sq=1, hold=(38, 28), pull=(38, 32), abend=0, urow=50, ucol=13,
          base=(27, 24), kick=((4, -7), (5, -15), 'pointUL'),
          chop=((2, -4), (-5, -2), 'pointUL'), near=((1, -3), (-6, 0), 'pointUL'), far=((-4, -5), (-11, 2), 'pointDL'),
          knee_b=(42, 50), tap_b=(40, 53), strain=(-2, -16))

SUBS['TriangleChoke'] = trianglechoke3; INTENT['TriangleChoke'] = trianglechoke3.__doc__


PDX['SankakuJime'] = 12


def sankaku_turnover():
    """Sankaku Jime DRAFT (Judo triangle with the turnover; not a candidate, kept for the card), Guard bottom, user = guardBottom, drawn W; he is guardTop, drawn E),
    v1: the same entry as the Triangle Choke (wrist taken and pulled in, guard open, hips up, his head pulled down, legs
    locked round his head and near arm). Then the Judo turnover (sankaku gatame): she rolls toward the trapped arm and
    he is tipped over that shoulder onto his back, his head still locked between her thighs (head E, feet W, face up).
    She comes up with him and sits at his head facing his feet, her legs over his chest with the knees up (the
    triangle), and takes his trapped arm straight up in both hands. IMPACT: she sits back and squeezes the knees down,
    pulling the arm (the choke bites); strain above his head in open space. Hold loop: squeeze pulses."""
    p = Pair('SankakuJime')
    top = lambda k, db=0, dl=0, **o: F(GTOP(k), bob=tuple(v + db for v in GTOP(k)['bob']), lean=(0, GTOP(k)['lean'][1] + dl), **o)
    bot = lambda k, lift=0, **o: F(GBOT(k), rot=(270, 10, BOT_DY - 1 - lift, False), lean=(0, -lift), **o)
    tri_entry(p, top, bot, dict(ln='scb-near', lf='scb-far'))
    # 4-5 the lock (approved Flying Triangle frames, as the Triangle Choke)
    for j, k in enumerate([9, 9]):
        fa = F(fr(FTH0, k), root=(0, 0), flip=False); fb = F(fr(FT0, k), root=(0, 0), flip=False, expr='squint')
        if j == 0: b0 = fa['bob']; fa['bob'] = (b0[0] - 3, b0[1] - 8, b0[2] - 3); fa['lean'] = (fa['lean'][0], fa['lean'][1] - 4)
        p.add(fa, fb)
        if j == 0:
            d = TR['gap'] - (p.ob[0] - p.oa[0]); r = p.b[-1]['root']; p.b[-1]['root'] = (r[0] - d, r[1]); p.ob = (p.ob[0] + d, p.ob[1])
    head = p.pt_a(lp(p.a[-1], (32, 14)))   # where his locked head is
    lie = lambda k, **o: F(MBOT(k), **{**dict(flip=True, rot=(90, 0, SJ['dy'], False)), **o})
    sit = lambda k, lean=0, **o: F(BCT(k), **{**dict(lean=(0, SJ['lean'] + lean), flip=True), **o})
    def legs(sq=0):   # mounted triangle: knees up beside his head, shins down past it to the mat (targets from his head)
        hd = p.pt_a(SJ['head']); bob = p.b[-1]['bob'][0]
        her = lambda d: (lambda q: (q[0], q[1] - bob))(CT.to_local(p.b[-1], (hd[0] + d[0], hd[1] + d[1]), 'B', p.ob))   # to_local keeps the bob
        return dict(ln=p.leg('b', 'sj-n', SJ['hipn'], her((SJ['an'][0], SJ['an'][1] + sq)), 'levelR', SJ['bend']),
                    lf=p.leg('b', 'sj-f', SJ['hipf'], her((SJ['af'][0], SJ['af'][1] + sq)), 'levelR', SJ['bend']))
    def place():   # his head stays where it was locked; she sits on his chest facing his head
        p.place_a(SJ['head'], (head[0] + SJ['hx'], 0)); h = p.pt_a(SJ['head'])
        place_bx(p, SJ['seat'], h[0] - SJ['gap'])
    # 6 she rolls toward the trapped arm: he tips over the trapped shoulder (head down, hips rising), her hips turning
    fa = F(fr(FTH0, 10), root=(0, 0), flip=False, expr='pain'); b0 = fa['bob']; fa['bob'] = (b0[0] - 2, b0[1] + 2, b0[2]); fa['lean'] = (fa['lean'][0], fa['lean'][1] + 3)
    p.add(fa, F(fr(FT0, 10), root=(0, 0), flip=False, expr='squint', rot=(270, 10, -2, True)))
    # 7 over onto his back, head still locked; she is coming up with him (seated, leaning forward)
    p.add(lie(0, expr='pain', an=SJ['arm'][0]), sit(0, SJ['up'], expr='squint')); place(); p.b[-1].update(legs(1))
    # 8 sitting at his head, both hands on the trapped arm, arm straight up
    p.add(lie(1, expr='pain', an=SJ['arm'][1]), sit(1, 0, expr='squint')); place(); p.b[-1].update(legs())
    for arm in ('an', 'af'): p.hand('b', arm, 'a', SJ['cup'], label='back of the head')
    # 9 IMPACT: sits back, knees squeezed down, the arm pulled; 10-12 hold
    for j in range(4):
        pk = j % 2 == 0
        p.add(lie(j % 2, expr='pain', an=SJ['arm'][2 if pk else 1]), sit(j % 4, SJ['back'] if pk else SJ['back'] + 1, expr='squint')); place()
        p.b[-1].update(legs(SJ['sq'] if pk else 0))
        for arm in ('an', 'af'): p.hand('b', arm, 'a', SJ['cup'], label='back of the head')
    for k in (9, 11):
        strain(p, 'SankakuJime', SJ['strain'], [k], who='a')
    HOLD['SankakuJime'] = [10, 11, 12]
    SPOT['SankakuJime'] = ('Guard', 'bottom', GLAY, True)
    return p.a, p.b, 9, 'Sankaku Jime', {}


# him lying on his back head E (A frames: MBOT flipped, quarter turn 90); her seated (BCT, facing W) at his head,
# her legs over his chest with the knees up (her frame: +x forward = toward his feet)
SJ = dict(dy=15, head=(32, 14), hx=0, seat=(31, 50), gap=9, lean=4, up=2, back=2, sq=1, cup=(28, 12),
          hipn=(33, 52), hipf=(31, 52), bend=-1, an=(2, 4), af=(3, 5),
          arm=[band(-20, -10), band(-10, 0), band(-10, 0)], strain=(40, 4))



def sankakujime():
    """Sankaku Jime (Judo triangle, Guard bottom, user = guardBottom, drawn W; he is guardTop, drawn E), v1: the
    Triangle Choke entry and lock (wrist pulled in, guard open, hips up, head pulled down, legs locked round his head and
    near arm), then the Judo finish: her near hand takes his trapped wrist and pulls the arm straight across past his
    neck to her hip, so his own shoulder closes the other side of the loop. IMPACT: she pulls the arm and squeezes the
    knees; his arm is held straight in the open in front of his face, strain beside his head. Hold loop: squeeze and
    pull pulses."""
    p = Pair('SankakuJime')
    top = lambda k, db=0, dl=0, **o: F(GTOP(k), bob=tuple(v + db for v in GTOP(k)['bob']), lean=(0, GTOP(k)['lean'][1] + dl), **o)
    bot = lambda k, lift=0, **o: F(GBOT(k), rot=(270, 10, BOT_DY - 1 - lift, False), lean=(0, -lift), **o)
    tri_entry(p, top, bot, dict(ln='scb-near', lf='scb-far'))
    for j, k in enumerate(TR['ft']):
        fa = F(fr(FTH0, k), root=(0, 0), flip=False); fb = F(fr(FT0, k), root=(0, 0), flip=False, expr='squint')
        if j == 0:
            b0 = fa['bob']; fa['bob'] = (b0[0] - 3, b0[1] - 8, b0[2] - 3); fa['lean'] = (fa['lean'][0], fa['lean'][1] - 4)
        if j in TR['peak']:
            b0 = fa['bob']; fa['bob'] = (b0[0], b0[1] + 1, b0[2] + 1)
        if j >= 4 and fa.get('expr') is None: fa['expr'] = 'pain'
        p.add(fa, fb)
        if j == 0:
            d = TR['gap'] - (p.ob[0] - p.oa[0]); r = p.b[-1]['root']; p.b[-1]['root'] = (r[0] - d, r[1]); p.ob = (p.ob[0] + d, p.ob[1])
        if j >= 2:   # the arm drag: his trapped wrist pulled across to her hip (her near hand on it)
            pull = SK['pull'] if j in TR['peak'] else SK['hold']
            p.hand('a', 'an', 'b', pull, bend=SK['bend'], label='arm pulled across')
            grip(p, 'b', 'an', 'a', 'an')
    for k in (9, 12):
        strain(p, 'SankakuJime', TR['strain'], [k], who='a')
    HOLD['SankakuJime'] = [10, 11, 12]
    SPOT['SankakuJime'] = ('Guard', 'bottom', GLAY, True)
    return p.a, p.b, 9, 'Sankaku Jime', {}


# her frame (lying): the trapped wrist pulled to her near hip, a little further on the squeeze
SK = dict(hold=(37, 40), pull=(36, 37), bend=1)

SUBS['SankakuJime'] = sankakujime; INTENT['SankakuJime'] = sankakujime.__doc__

# ------------------------------------------------ front chokes (2026-12-21) ----------------------------------------
# Study: /mnt/project-files/balance-sheet/front-chokes-study-v1.md. All three start on the approved Front Headlock idle
# (frontHeadlockTop E = the user, sprawled over him; frontHeadlockBottom W = the receiver on his knees, head trapped under
# the user's chest). The user is Pair A (top), the receiver Pair B.
from throws_sheet import FHTOP3, FHBOT, FHTOP, FH3, fh_grips, THROAT_FH, FARTRI_FH, SEATED, LIE, DIVE, U
NEXT['FrontHeadlock'] = ('frontHeadlockTop', 'frontHeadlockBottom')
FHLAY = ['frontHeadlock top far-arm, receiver far-arm', 'top body (sprawled frames: over the receiver)', 'receiver body (kneeling frames: his head in front of the top chest)',
         'receiver arms (on the wrist)', 'top arms (the wrap round the neck)']


def fhl_start(p):
    """frame 0: the Front Headlock idle frame 0 (sprawled, near arm under his neck, far hand on his far triceps)"""
    p.add(FHTOP3(), FHBOT()); fh_grips(p, 0)


def wrap(p, throat, clasp=(0, 0), bend=-1):
    """the user's near forearm under his throat, the far hand clasping the near hand (gable grip)"""
    fb = p.b[-1]; bob = fb.get('bob') or (0, 0, 0)
    if not (fb.get('rot') and fb['rot'][0]): throat = lp(fb, (throat[0], throat[1] + bob[1] - bob[0]))   # head bob: the head drops past the body
    p.hand('a', 'an', 'b', throat, bend=bend, label='forearm under the throat')
    clasp_far(p)


def clasp_far(p, da=6):
    """the far hand clasped on the near hand (gable grip): the far arm copies the near arm, a few degrees behind it (an
    own-wrist solve through hand_pt sent the far arm up across the face on turned / flipped frames)"""
    fa = p.a[-1]; an = copy.deepcopy(fa['an'])
    an['angle'] += da; an['elbow']['angle'] += da; fa['af'] = an


def his_hands(p, off=(0, 0)):
    """both his hands on the user's wrapped wrist (hand fighting)"""
    grip(p, 'b', 'an', 'a', 'an', off=off, label='pulls at the wrist'); grip(p, 'b', 'af', 'a', 'an', off=(off[0] + 1, off[1] + 1), label='pulls at the wrist 2')


def headlock(p, nk):
    """v1.1 (Christopher 2026-12-21 17:37 ET: "rework front choke so that the head is captured in the choke"): his head
    clamped under the user's near armpit, face buried in the user's chest; the near arm wraps over the top of his head
    (elbow at the back of his skull) and the forearm hooks down behind his head to the back of the neck; the far hand
    comes under his chin to clasp it (head and neck inside the arm). nk = (dx, dy) of the back of his skull from the user's
    shoulder (pair space)."""
    fa, fb = p.a[-1], p.b[-1]
    sh = lambda: CT.to_pair(dict(fa, bob=(0, 0, 0)), CT.shoulder(fa), 'A', p.oa)
    crown = lambda: p.pt_b(lp(fb, FC['crown']))
    b = list(fb['bob']); b[1] += round(sh()[1] + nk[1] - crown()[1]); fb['bob'] = tuple(b)   # his head height under the armpit
    p.place_a(CT.shoulder(fa), (crown()[0] - nk[0], 0))
    S, C = sh(), crown()
    hb = fb['bob'][1] - fb['bob'][0]
    N = p.pt_b(lp(fb, FC['nape'])); N = (N[0], N[1] + (hb if FC['nape'][1] >= 21 else 0))
    E = (C[0] + FC['elb'][0], C[1] + FC['elb'][1])
    fa['an'] = {'construction': 'band', 'angle': CT._ang(E[0] - S[0], E[1] - S[1]), 'elbow': {'at': 8, 'angle': CT._ang(N[0] - E[0], N[1] - E[1])}}
    T = p.pt_b(lp(fb, FC['throat'])); T = (T[0], T[1] + hb)
    p.hand('a', 'af', 'b', CT.to_local(fb, (T[0], T[1]), 'B', p.ob), bend=1, label='far hand under the chin')


PDX['FrontChoke'] = FH3['pdx']


def frontchoke():
    """Front Choke (Universal, the base arm-around-the-neck; user = frontHeadlockTop E, receiver W), v1: from the
    sprawl the user walks his hips in and comes up onto his knees, his near forearm sliding under the throat; the far
    hand clasps it (gable grip under the chin). He sits up tall and pulls: the man's head and chest are dragged up off
    the mat into the user's chest, his hands clawing at the wrist. IMPACT: the user sits back on his heels and cranks
    the forearm up into the throat (shoulders back, elbows in); strain in open space above the man's neck. Hold: squeeze
    pulses, the man pulling at the wrist.
    v1.1 (Christopher 2026-12-21 17:37 ET "rework front choke so that the head is captured in the choke"): from frame 2
    headlock(): his head clamped under the near armpit, face into the user's chest, the near arm over the top of his
    head and the forearm down behind it to the back of his neck, the far hand under his chin; his hands off the wrist."""
    p = Pair('FrontChoke')
    up = lambda k, dl=0, db=0, **o: F(GTOP(k), lean=(0, FC['lean'] + dl), bob=tuple(v + db for v in GTOP(k)['bob']), **o)
    bow = lambda k, key, **o: F(GTOP(k), bob=tuple(a + b for a, b in zip(GTOP(k)['bob'], FC[key][:3])), lean=(0, FC[key][3]), expr='pain', **o)
    fhl_start(p)
    # 1 walks the hips in off the sprawl: kneeling over him (the Snap Down kneel), wrap sliding under the throat
    p.add(FHTOP(root=(FC['in'], 0)), FHBOT()); wrap(p, THROAT_FH)
    # 2 up on his knees, pulls the head up: he is bent over on his knees, head at the user's chest
    for j, (key, dl, db, hands) in enumerate(FC['seq']):
        p.add(up(j % 4, dl, db), bow(j % 4, key)); headlock(p, FC['nk'][key])
    for k in FC['strain_k']:
        strain(p, 'FrontChoke', FC['strain'], [k])
    HOLD['FrontChoke'] = FC['hold']
    SPOT['FrontChoke'] = ('FrontHeadlock', 'top', FHLAY, 'plain')
    XPAIR['FrontChoke'] = {'throwerOverFrames': [0, 1]}
    return p.a, p.b, FC['act'], 'Front Choke', {}


# his bow per frame (body bob, head bob, arms bob, lean); user: kneeling lean; his face placed at the user's chest
FC = dict(lean=1, **{'in': 8}, chest=(36, 31), face=(38, 16), fx=-4, fy=0, throat=(37, 21),
          seq=[('b1', 10, 4, False), ('b2', 0, 0, False), ('b3', -1, 0, True), ('b4', -2, -3, True), ('b3', -1, -1, True), ('b4', -2, -3, True), ('b3', -1, -1, True)],
          b1=(2, 22, 8, 14), b2=(2, 18, 6, 13), b3=(2, 11, 4, 9), b4=(2, 7, 3, 7), act=5, crown=(30, 9), nape=(30, 19), elb=(0, -1),
          nk=dict(b1=(9, 4), b2=(9, 4), b3=(8, 4), b4=(8, 3)), hold=[6, 7, 8], strain_k=[5, 7], strain=(30, 10))
SUBS['FrontChoke'] = frontchoke; INTENT['FrontChoke'] = frontchoke.__doc__


PDX['Guillotine'] = FH3['pdx']


def guillotine():
    """Guillotine (Jiu-Jitsu, Finalizador; the Front Choke's finished child; user = frontHeadlockTop E, receiver W), v1:
    the same entry as the Front Choke (walks in off the sprawl, kneels up, the near forearm under his throat, far hand
    clasping) but the user then sits down to his seat with the head clamped in his armpit and falls back, pulling guard:
    the man is dragged forward onto his knees, bowed over the user, his head trapped at the user's chest. The user's legs
    close round his waist (closed guard). IMPACT: the user arches, hips up into his belly, and pulls the forearm up into
    the throat (elbows to the ribs): the man's spine is stretched long and his head pinned; strain in open space above
    the back of his neck. Hold: arch pulses, he pushes on the user's hips."""
    p = Pair('Guillotine')
    up = lambda k, dl=0, db=0, **o: F(GTOP(k), lean=(0, FC['lean'] + dl), bob=tuple(v + db for v in GTOP(k)['bob']), **o)
    bow = lambda k, key, src=FC, **o: F(GTOP(k), bob=tuple(a + b for a, b in zip(GTOP(k)['bob'], src[key][:3])), lean=(0, src[key][3]), expr='pain', **o)
    lie = lambda k, lift=0, **o: F(GBOT(k), rot=(270, 10, BOT_DY - 1 - lift, False), lean=(0, -lift), **o)
    fhl_start(p)
    p.add(FHTOP(root=(FC['in'], 0)), FHBOT()); wrap(p, THROAT_FH)
    # 2-3 the Front Choke's kneel-up and wrap
    for j, (key, dl, db) in enumerate([('b1', 10, 4), ('b2', 0, 0)]):
        p.add(up(j % 4, dl, db), bow(j % 4, key))
        f = p.pt_b(lp(p.b[-1], FC['face'])); p.place_a(lp(p.a[-1], FC['chest']), (f[0] - FC['fx'], 0)); wrap(p, FC['throat'])
    # 4 sits down to his seat, head clamped: he is dragged forward and down, bowed deep
    p.add(SEATED(expr='squint'), bow(0, 'b1'))
    f = p.pt_b(lp(p.b[-1], FC['face'])); p.place_a(GU['seatchest'], (f[0] - GU['sx'], 0)); wrap(p, FC['throat'])
    # 5 falls back (pulls guard), legs open round his hips; 6 closes the guard; 7 IMPACT arch; 8-10 hold
    for j, (key, lift, sq) in enumerate(GU['seq']):
        # he is dragged down onto his hands and knees over the user (the headlock bottom pose, torso level), the
        # throat at the user's chest
        p.add(lie(j % 2, lift, expr='squint'), FHBOT(rot=(90, 0, GU['dy'] - GU[key], False), lean=(0, GU['lean']), ln=GU['ln'], lf=GU['lf']))
        c = p.pt_a(GU['chest']); place_bx(p, THROAT_FH, c[0] + GU['cx'])
        wrap(p, (THROAT_FH[0], THROAT_FH[1] + sq))
        # closed guard: his legs wrap his waist, the near knee at the man's ribs, the ankles crossed over the small of his back
        hb = p.pt_b((32, 42)); me = lambda d: CT.to_local(p.a[-1], (hb[0] + d[0], hb[1] + d[1]), 'A', p.oa)
        op = j == 0
        p.a[-1]['ln'] = xleg(p, 'a', 'gun', (32, 42), me(GU['nk']), me(GU['na_open'] if op else GU['na']), 'pointUL')
        p.a[-1]['lf'] = xleg(p, 'a', 'guf', (31, 42), me(GU['fk']), me(GU['fa_open'] if op else GU['fa']), 'pointUL')
    for k in GU['strain_k']:   # above the back of his neck, in open space
        x, y = CT.to_pair(p.b[k], GU['nape'], 'A', (0, 0))
        BFX.setdefault('Guillotine', {}).setdefault(k, []).append(('strain', (round(x) + GU['strain'][0] - 1, round(y) + GU['strain'][1] - 1)))
    HOLD['Guillotine'] = GU['hold']
    SPOT['Guillotine'] = ('FrontHeadlock', 'top', FHLAY, {'fromFrame': 4, 'bottomOver': True, 'topLegsOverFrom': 5, 'topLegsOverCol': GU['legcol']})
    XPAIR['Guillotine'] = {'throwerOverFrames': [0, 1]}
    return p.a, p.b, GU['act'], 'Guillotine', {}


GU = dict(seatchest=(36, 30), sx=4, chest=(36, 30), cx=2, seq=[('g1', 2, 0), ('g2', 3, 0), ('g3', 6, -1), ('g2', 4, 0), ('g3', 6, -1), ('g2', 4, 0)],
          g1=0, g2=0, g3=1, legcol=36, dy=3, nk=(-5, -6), na=(6, -5), na_open=(-1, -14), fk=(-3, -8), fa=(7, -7), fa_open=(1, -16), lean=0, ln='gu-knee-n', lf='gu-knee-f', act=7, hold=[8, 9, 10], strain_k=[7, 9], nape=(29, 20), strain=(0, -7))
NEW_B += [TS.P('gu-knee-n', 33, 42, 46, 43, 47, 54, 'levelR'), TS.P('gu-knee-f', 31, 42, 44, 44, 45, 55, 'levelR')]   # hips raised on his knees (long thigh to the mat)
SUBS['Guillotine'] = guillotine; INTENT['Guillotine'] = guillotine.__doc__


PDX['Anaconda'] = FH3['pdx']


def anaconda():
    """Anaconda (Jiu-Jitsu, Finalizador; the Gator Roll's finish; user = frontHeadlockTop E, receiver W), v1: from the
    headlock the user shoots his near arm deep under the neck and out through the far armpit, so the man's near arm is
    caught up beside his own head inside the loop (arm-in); the far hand comes under and the hands lock. The user sits
    through onto his hip and rolls (the gator roll): the man is dragged flat, his legs whip up and over in a low arc and
    he lands on his back on the far side, head and arm still clamped at the user's chest. The user comes up onto his
    knees at the man's head, facing him, and sinks his chest down onto the trapped arm. IMPACT: the user drops his hips
    and squeezes, the trapped arm crushed up across the man's neck against open space; strain above the arm. Hold:
    squeeze pulses, the man's free hand pushing at the user's hip, legs kicking."""
    p = Pair('Anaconda')
    armin = dict(an=band(-175, -175))   # his near arm caught up beside his head (upright: straight up; turned: along the head)
    fhl_start(p)
    # 1 arm-in: the near arm deeper, out through the far armpit; his near arm forced up by his head
    p.add(FHTOP3(bob=(0, 0, 1)), FHBOT(**armin)); p.hand('a', 'an', 'b', AN['deep'], bend=-1, label='through the far armpit')
    p.hand('a', 'af', 'b', AN['under'], bend=1, label='far hand under')
    # 2 the lock: hands clasped under him, the user's hips swing round toward the roll
    p.add(FHTOP3(bob=(1, 1, 2), lean=(0, -12)), FHBOT(**armin)); p.hand('a', 'an', 'b', AN['deep'], bend=-1); clasp_far(p)
    # 3 sits through onto the hip: he is dragged flat, belly down, head at the user's chest
    p.add(SEATED(root=(AN['sit'], 0), expr='squint'), DIVE(U(0), 90, 0, root=(0, 0), expr='pain', **armin))
    p.place_b((36, 14), (lambda q: (q[0] + 4, q[1] - 2))(p.pt_a((36, 32))))
    p.hand('a', 'an', 'b', AN['neck'], bend=-1); clasp_far(p)
    p.b[-1]['ln'] = p.leg('b', 'drag-n', (32, 42), (25, 55), 'toe30k', bend=-1); p.b[-1]['lf'] = p.leg('b', 'drag-f', (31, 42), (23, 56), 'toe30k', bend=-1)
    # 4 rolls onto his back: the man's legs whip up and over, low (upside down), the head never leaves the clamp
    p.add(LIE(ln='lying-near', root=(6, 0)), DIVE(U(0), 180, -30, root=(0, 0), expr='pain', **armin))
    p.place_b((34, 9), (lambda q: (q[0] - 4, q[1] - 3))(p.pt_a((37, 30))))
    p.hand('a', 'an', 'b', AN['neck'], bend=-1); clasp_far(p)
    p.b[-1]['ln'] = p.leg('b', 'whip-n', (32, 42), (39, 50), 'toe30k', bend=-1); p.b[-1]['lf'] = p.leg('b', 'whip-f', (31, 42), (38, 51), 'toe30k', bend=-1)
    # 5 he lands flat on his back on the far side (head toward the user), arm still trapped up
    p.add(LIE(ln='lying-near'), F(MBOT(0), rot=(270, 10, AN['ldy'], False), expr='pain', an=AN['up']))
    c = p.pt_a((37, 30)); place_bx(p, (34, 12), c[0] - AN['hx'])
    p.hand('a', 'an', 'b', AN['neck'], bend=-1); clasp_far(p)
    # 6 the user rolls up onto his knees at the man's head, facing him (turned round), bowing over the trapped arm;
    # 7 sinks; 8 IMPACT squeeze; 9-11 hold
    for j, (key, ex) in enumerate(AN['seq']):
        bw = AN[key]
        p.add(F(GTOP(j % 4), flip=True, bob=tuple(a + b for a, b in zip(GTOP(j % 4)['bob'], bw[:3])), lean=(0, bw[3]), expr='squint'),
              F(MBOT(j % 2), rot=(270, 10, AN['ldy'], False), expr=ex, an=AN['up'] if bw[4] else AN['up2']))
        if j == 0:
            h = p.pt_b((34, 12)); p.place_a(lp(p.a[-1], AN['chest']), (h[0] + AN['kx'], 0))
        p.hand('a', 'an', 'b', AN['neck'], bend=-1, label='round head and arm'); clasp_far(p)
        if j >= 2: grip_pt(p, 'b', 'af', 'a', lambda fr: lp(fr, (31, 44)), label='pushes the hip')
    for k in AN['strain_k']:   # above his trapped fist, in open space (fx never on a body)
        fb = p.b[k]; h = hand_pt(fb, fb['an']); x, y = CT.to_pair(fb, h, 'A', (0, 0))
        BFX.setdefault('Anaconda', {}).setdefault(k, []).append(('strain', (round(x) + AN['strain'][0] - 1, round(y) + AN['strain'][1] - 1)))
    HOLD['Anaconda'] = AN['hold']
    SPOT['Anaconda'] = ('FrontHeadlock', 'top', FHLAY, 'plain')
    XPAIR['Anaconda'] = {'throwerOverFrames': [0, 1, 2]}
    return p.a, p.b, AN['act'], 'Anaconda', {3: [('puff', (24, 62))]}


AN = dict(deep=(32, 22), under=(36, 30), neck=(36, 20), sit=4, ldy=15, hx=8, chest=(37, 30), kx=7,
          up=band(-100, -125), up2=band(-95, -120),
          seq=[('a1', 'pain'), ('a2', 'pain'), ('a3', 'pain'), ('a2', 'pain'), ('a3', 'pain'), ('a2', 'pain')],
          a1=(4, 6, 6, 9, True), a2=(5, 8, 7, 11, True), a3=(6, 10, 8, 13, False), act=8, hold=[9, 10, 11], strain_k=[8, 10], strain=(0, -6))
SUBS['Anaconda'] = anaconda; INTENT['Anaconda'] = anaconda.__doc__



# ------------------------------------------------ rear chokes (2026-12-21) ----------------------------------------------
# Study: /mnt/project-files/balance-sheet/rear-chokes-study-v1.md. Rear Choke and Mata Leao start on the approved Back
# Control idle (backControlTop = the user, seated behind with hooks in; backControlBottom = the receiver seated in front,
# faceFlip: both look E, partnerDx 14). Standing Rear Choke starts on the approved Back Clinch idle (backClinchHold /
# backClinchHeld, partnerDx 12). The user is Pair A, the receiver Pair B; B's local +x is his facing (E).
from throws_sheet import BK, BKD, BKH0
NEXT['BackClinch'] = ('backClinchHold', 'backClinchHeld')
PDX['RearChoke'] = PDX['MataLeao'] = BCT0['pair']['partnerDx']
PDX['StandingRearChoke'] = BKH0['pair']['partnerDx']
BCLAY = ['backControlTop far-arm, body (behind)', 'receiver far-arm, body', 'top legs again rows >= 42 (hooks)', 'receiver arms (on the choking wrist)', 'top arms (the choking arm across his throat)']
BKLAY = ['backClinchHold far-arm, body (behind)', 'receiver far-arm, body', 'receiver arms (on the choking wrist)', 'holder arms (the choking arm across his throat)']


def rc_bar(p, sq=0):
    """the base choke: the near forearm a bar across his throat (hand just past the far side of his neck), the far hand
    clasped on it (palm to palm behind his neck)"""
    p.hand('a', 'an', 'b', lp(p.b[-1], (RC['throat'][0] + RC['past'], RC['throat'][1] + sq)), bend=1, label='forearm across the throat')
    clasp_far(p, RC['clasp'])


def rc_fig4(p, sq=0):
    """Mata Leao: the near arm's elbow under his chin (the V of the arm round the neck), the near hand back on the far
    biceps behind his head, the far hand on the back of his head (figure-four)"""
    fa, fb = p.a[-1], p.b[-1]
    S = CT.to_pair(dict(fa, bob=(0, 0, 0)), CT.shoulder(fa), 'A', p.oa)
    E = p.pt_b(lp(fb, (RC['chin'][0], RC['chin'][1] + sq))); H = p.pt_b(lp(fb, RC['nape']))
    fa['an'] = {'construction': 'band', 'angle': CT._ang(E[0] - S[0], E[1] - S[1]), 'elbow': {'at': 8, 'angle': CT._ang(H[0] - E[0], H[1] - E[1])}}
    # the far arm up past his head (elbow high), the hand coming down on the top-back of his skull
    T = p.pt_b(lp(fb, RC['skull'])); ua = math.radians(RC['far_up'])
    Ef = (S[0] - math.sin(ua) * 8, S[1] + math.cos(ua) * 8)
    fa['af'] = {'construction': 'band', 'angle': RC['far_up'], 'elbow': {'at': 8, 'angle': CT._ang(T[0] - Ef[0], T[1] - Ef[1])}}


def his_pull(p, fig4=False):
    """both his hands on the choking forearm, pulling down (Mata Leao: on the arm under his chin, the near hand being
    back behind his neck)"""
    o = RC['pull4'] if fig4 else RC['pull']
    grip(p, 'b', 'an', 'a', 'an', off=o[0], label='pulls the forearm'); grip(p, 'b', 'af', 'a', 'an', off=o[1], label='pulls the forearm 2')


def rearchoke_build(row, name, top, bot, fig4=False, standing=False):
    p = Pair(row)
    K = RCS[row]
    ftop = lambda k, db=0, dl=0, **o: F(top(k), bob=tuple(v + db for v in top(k)['bob']), lean=(0, top(k)['lean'][1] + dl), **o)
    fbot = lambda k, db=0, dl=0, **o: F(bot(k), bob=tuple(v + db for v in bot(k)['bob']), lean=(bot(k)['lean'][0], bot(k)['lean'][1] + dl), **o)
    p.add(ftop(0), fbot(0))                                                   # 0 the idle (seat belt / waist lock)
    # 1 the near hand climbs over his shoulder to his far collarbone
    p.add(ftop(1, 0, 1), fbot(1)); p.hand('a', 'an', 'b', RC['collar'], bend=1, label='hand to the collarbone')
    # 2 the forearm slides under his chin across the throat; he tucks the chin, his hands come up
    p.add(ftop(2, 0, 2), fbot(2, 1, 0, expr='squint')); rc_bar(p) if not fig4 else rc_fig4(p)
    if fig4: p.a[-1]['af'] = top(2)['af']
    for j, (db, dl, bdl, hold) in enumerate(K['seq']):
        k = 3 + j
        p.add(ftop(k % 4, db, dl), fbot(k % 4, 1, bdl, expr='pain' if j >= K['pain'] else 'squint'))
        if fig4: rc_fig4(p, RC['sq'] if hold else 0)
        else: rc_bar(p, RC['sq'] if hold else 0)
        if j >= K['hands']: his_pull(p, fig4)
    for k in K['strain_k']:
        strain(p, row, RC['strain'], [k])
    HOLD[row] = K['hold']
    if standing:
        SPOT[row] = ('BackClinch', 'top', BKLAY, 'plain')
    else:
        SPOT[row] = ('BackControl', 'top', BCLAY, 'plain')
        XPAIR[row] = {'legsOver': dict(BCT0['pair']['legsOver'], fromFrame=0)}
    if fig4: XPAIR[row]['topFarOverFrom'] = K['farover']
    return p.a, p.b, K['act'], name, {}


def rearchoke():
    """Rear Choke (Universal, the base forearm choke from Back Control; user = backControlTop), v1: from the seat belt the
    near hand climbs over his shoulder to the far collarbone, the forearm slides under his chin as a bar across the
    throat and the far hand clasps it behind his neck (palm to palm); the user's head tucks in beside his. His hands go
    to the forearm. IMPACT: the user leans back and pulls the bar in (shoulders back), his head pulled back into the
    user's chest; strain in open space in front of his face. Hold: squeeze pulses, his hands pulling at the forearm."""
    return rearchoke_build('RearChoke', 'Rear Choke', BCT, BCB)


def mataleao():
    """Mata Leao (Jiu-Jitsu, Finalizador L2; the finished rear naked choke from Back Control), v1: the near arm wraps
    the neck with the elbow under his chin, the near hand grabs the far biceps and the far hand goes behind his head
    (figure-four); the user's head tight beside his. His hands pull at the choking wrist. IMPACT: elbows squeeze, chest
    expands, the back hand drives his head forward into the V while the user leans back; strain in front of his face.
    Hold: squeeze pulses."""
    return rearchoke_build('MataLeao', 'Mata Leao', BCT, BCB, fig4=True)


def standingrearchoke():
    """Standing Rear Choke (Universal, the standing base choke from the Back Clinch; user = backClinchHold), v1: from
    the waist lock the near arm comes up over his shoulder and across the throat as a bar, the far hand clasps it; he
    grabs the forearm. IMPACT: the user sits the hips back and leans back, pulling him back off balance onto his heels;
    strain in front of his face. Hold: squeeze pulses, the user's weight back."""
    return rearchoke_build('StandingRearChoke', 'Standing Rear Choke', BK, BKD, standing=True)


# receiver points (his upright local frame, facing +x): throat, chin, nape, the back of the skull, the far collarbone
RC = dict(throat=(36, 21), past=0, clasp=6, chin=(38, 20), nape=(29, 19), skull=(33, 8), far_up=-160, collar=(35, 25), sq=-1,
          pull=((-6, 3), (-9, 3)), pull4=((6, 3), (3, 3)), strain=(45, 15))
# per row: seq of (user bob, user lean, his lean, squeeze) for frames 3.., his expression turns to pain from seq index,
# his hands on the forearm from seq index, impact, hold loop, strain frames
RCS = dict(
    RearChoke=dict(seq=[(0, 3, 0, 0), (-1, 3, 0, 0), (0, -3, -4, 1), (0, -2, -3, 0), (0, -3, -4, 1), (0, -2, -3, 0)], pain=2, hands=0,
                   act=5, hold=[6, 7, 8], strain_k=[5, 7]),
    MataLeao=dict(seq=[(0, 3, 0, 0), (0, 3, 0, 0), (-1, 3, 0, 0), (0, -3, -4, 1), (0, -2, -3, 0), (0, -3, -4, 1), (0, -2, -3, 0)], pain=3, hands=1,
                  act=6, hold=[7, 8, 9], strain_k=[6, 8], farover=2),
    StandingRearChoke=dict(seq=[(0, 2, 0, 0), (-1, 2, 0, 0), (2, -4, -6, 1), (2, -3, -5, 0), (2, -4, -6, 1), (2, -3, -5, 0)], pain=2, hands=0,
                           act=5, hold=[6, 7, 8], strain_k=[5, 7]))
SUBS['RearChoke'] = rearchoke; INTENT['RearChoke'] = rearchoke.__doc__
SUBS['MataLeao'] = mataleao; INTENT['MataLeao'] = mataleao.__doc__
SUBS['StandingRearChoke'] = standingrearchoke; INTENT['StandingRearChoke'] = standingrearchoke.__doc__


# ------------------------------------------------ collar chokes (2026-12-21) ------------------------------------------
# Study: /mnt/project-files/balance-sheet/collar-chokes-study-v1.md. Okuri Eri Jime, Bow and Arrow and Jigoku-Jime start on
# the approved Back Control idle (as the rear chokes); Ezequiel on the Mount idle, Sode-Guruma-Jime on the Guard idle
# (the user = guardTop, inside his guard).
PDX['OkuriEriJime'] = PDX['BowAndArrow'] = PDX['JigokuJime'] = BCT0['pair']['partnerDx']
PDX['Ezequiel'] = PDX['Americana']; PDX['SodeGurumaJime'] = PDX['Kimura']


def collar_arm(p, deep=0, sq=0):
    """the choking hand: the near arm over his near shoulder, under the chin, the fist deep in the far collar beside his
    far ear (a lapel grip, not a clasp: the hand stays a fist at the far side of his neck)"""
    p.hand('a', 'an', 'b', lp(p.b[-1], (CC['collar'][0] + deep, CC['collar'][1] + sq)), bend=1, label='fist in the far collar')


def lapel_pull(p, y):
    """the far hand under his far armpit, gripping the near lapel at his chest and pulling it down"""
    p.hand('a', 'af', 'b', lp(p.b[-1], (CC['lapel'][0], y)), bend=CC['lapbend'], label='pulls the lapel down')


def okurierijime():
    """Okuri Eri Jime (Judo, Kosen L4; sliding lapel choke from Back Control, user = backControlTop), v1: the far hand
    slides under his far armpit and opens the near lapel, pulling it down; the near hand feeds over his near shoulder,
    under the chin, and the fist goes deep into the far collar beside his far ear. His hands come up to the choking
    wrist. IMPACT: the far hand yanks the lapel down while the choking elbow draws back (the collar slides tight across
    the throat), the user leans back, his head pulled back; strain in open space in front of his face. Hold: pulses."""
    row = 'OkuriEriJime'; p = Pair(row); K = CC
    ftop = lambda k, db=0, dl=0, **o: F(BCT(k), bob=tuple(v + db for v in BCT(k)['bob']), lean=(0, BCT(k)['lean'][1] + dl), **o)
    fbot = lambda k, db=0, dl=0, **o: F(BCB(k), bob=tuple(v + db for v in BCB(k)['bob']), lean=(BCB(k)['lean'][0], BCB(k)['lean'][1] + dl), **o)
    p.add(ftop(0), fbot(0))                                                         # 0 seat belt idle
    p.add(ftop(1, 0, 1), fbot(1)); lapel_pull(p, K['lap'][0])                         # 1 far hand under the armpit, opens the lapel
    p.add(ftop(2, 0, 2), fbot(2)); lapel_pull(p, K['lap'][1]); p.hand('a', 'an', 'b', K['feed'], bend=1, label='feeds the collar')
    p.add(ftop(3, 0, 3), fbot(3, 1, 0, expr='squint')); lapel_pull(p, K['lap'][1]); collar_arm(p)   # 3 fist deep in the far collar
    for j, (db, dl, bdl, deep, lap, ex, hands) in enumerate(K['okseq']):
        k = 4 + j
        p.add(ftop(k % 4, db, dl), fbot(k % 4, 1, bdl, expr=ex)); lapel_pull(p, lap); collar_arm(p, deep, -1 if deep else 0)
        if hands: his_pull(p)
    strain(p, row, K['strain'], [6, 8])
    HOLD[row] = [7, 8, 9]
    SPOT[row] = ('BackControl', 'top', BCLAY, 'plain')
    XPAIR[row] = {'legsOver': dict(BCT0['pair']['legsOver'], fromFrame=0), 'topFarOverFrom': 1}
    return p.a, p.b, 6, 'Okuri Eri Jime', {}


# receiver points (his upright local frame, facing +x)
CC = dict(collar=(38, 15), feed=(35, 25), lapel=(38, 0), lap=(29, 31, 34), lapbend=1, strain=(45, 15),
          # okseq frames 4..9: (user bob, user lean, his lean, choking hand deeper, lapel y, his expr, his hands on the wrist)
          okseq=[(0, 3, 0, 0, 31, 'squint', 1), (-1, 4, 0, 0, 31, 'squint', 1), (0, -3, -4, 2, 35, 'pain', 1), (0, -2, -3, 1, 34, 'pain', 1),
                 (0, -3, -4, 2, 35, 'pain', 1), (0, -2, -3, 1, 34, 'pain', 1)])
SUBS['OkuriEriJime'] = okurierijime; INTENT['OkuriEriJime'] = okurierijime.__doc__



def bowandarrow():
    """Bow and Arrow (Jiu-Jitsu, Finalizador L4; "Okuri Eri with the leg hook", Back Control, user = backControlTop), v1:
    the Okuri Eri entry (far hand opens the lapel, near fist deep in the far collar). Then the far hand lets go of the
    lapel and drops to his near knee (the pants grip); the user slides the hips out to the W side, takes the near hook
    out and swings that leg over his near hip, the calf across his belt (the leg hook that stops him turning in). The
    user falls back and to the side. IMPACT: the bow: the collar hand pulls his head back and toward the user, the knee
    hand pulls his leg the other way and the leg across his hips pushes down; his back arches over the user, his head
    back. Strain in open space in front of his face. Hold: the user extends (draws the bow) in pulses."""
    row = 'BowAndArrow'; p = Pair(row); K = BA2
    ftop = lambda k, db=0, dl=0, **o: F(BCT(k), bob=tuple(v + db for v in BCT(k)['bob']), lean=(0, BCT(k)['lean'][1] + dl), **o)
    fbot = lambda k, db=0, dl=0, **o: F(BCB(k), bob=tuple(v + db for v in BCB(k)['bob']), lean=(BCB(k)['lean'][0], BCB(k)['lean'][1] + dl), **o)
    p.add(ftop(0), fbot(0))
    p.add(ftop(1, 0, 1), fbot(1)); lapel_pull(p, CC['lap'][0])
    p.add(ftop(2, 0, 2), fbot(2)); lapel_pull(p, CC['lap'][1]); p.hand('a', 'an', 'b', CC['feed'], bend=1, label='feeds the collar')
    p.add(ftop(3, 0, 3), fbot(3, 1, 0, expr='squint')); lapel_pull(p, CC['lap'][1]); collar_arm(p)
    # 4.. (user root step, user bob, user lean, his lean, his bob, leg over, his expr)
    for j, (rx, db, dl, bdl, bdb, over, ex) in enumerate(K['seq']):
        k = 4 + j
        p.add(ftop(k % 4, db, dl, root=(rx, 0)), fbot(k % 4, bdb, bdl, expr=ex, root=(K['brx'][j], 0)))
        collar_arm(p, 0, K['csq'][j])
        p.hand('a', 'af', 'b', K['knee'], bend=K['kbend'], label='pants at the knee')
        if over: p.foot('a', 'ln', 'b', K['hip'], K['uhip'], foot='levelR', bend=1, short=2, label='leg over his hip')
        if j >= 2: grip(p, 'b', 'an', 'a', 'an', off=(-4, 1), label='grabs the collar wrist')
    strain(p, row, K['strain'], [8, 10])
    HOLD[row] = [9, 10, 11]
    SPOT[row] = ('BackControl', 'top', BCLAY, 'plain')
    XPAIR[row] = {'legsOver': dict(BCT0['pair']['legsOver'], fromFrame=0), 'topFarOverFrom': 1}
    return p.a, p.b, 8, 'Bow and Arrow', {}


BA2 = dict(knee=(42, 42), kbend=1, hip=(38, 40), uhip=(33, 52), grab=(34, 22), strain=(44, 12),
           csq=[0, 0, 0, -1, -1, -2, -2, -1],
           brx=[0, 0, 0, 0, 0, 0, 0, 0],
           seq=[(0, 0, 2, 0, 1, 0, 'squint'), (-3, 0, -4, -1, 1, 1, 'squint'), (-2, 1, -8, -2, 1, 1, 'squint'), (-1, 2, -11, -3, 2, 1, 'squint'),
                (0, 3, -15, -5, 2, 1, 'pain'), (0, 3, -14, -4, 2, 1, 'pain'), (0, 3, -15, -5, 2, 1, 'pain'), (0, 3, -14, -4, 2, 1, 'pain')])
SUBS['BowAndArrow'] = bowandarrow; INTENT['BowAndArrow'] = bowandarrow.__doc__


def jigokujime():
    """Jigoku-Jime (Judo, Kosen L2; the hell choke, Back Control, user = backControlTop), v1: the user's near hand
    catches his near wrist and pushes the arm straight down beside his hip; the near hook comes off his thigh and the
    calf goes over his forearm, pinning the arm to his side (the leg trap: the arm stays visible in front of his hips).
    The near hand then feeds over his near shoulder, under the chin, the fist deep in the far collar; the far hand opens
    his near lapel under his armpit. IMPACT: the user rolls back (leans far back), the leg drives his trapped arm down
    and the collar closes; his head pulled back, his free hand at the choking wrist. Strain in open space in front of
    his face. Hold: roll-back pulses."""
    row = 'JigokuJime'; p = Pair(row); K = JG
    ftop = lambda k, db=0, dl=0, **o: F(BCT(k), bob=tuple(v + db for v in BCT(k)['bob']), lean=(0, BCT(k)['lean'][1] + dl), **o)
    fbot = lambda k, db=0, dl=0, **o: F(BCB(k), bob=tuple(v + db for v in BCB(k)['bob']), lean=(BCB(k)['lean'][0], BCB(k)['lean'][1] + dl), **o)
    trap = lambda: own_arm(p, 'b', 'an', K['wrist'], bend=K['abend'])
    p.add(ftop(0), fbot(0))
    # 1 the near hand catches his near wrist and pushes it down beside his hip
    p.add(ftop(1, 0, 1), fbot(1, expr='squint')); trap(); grip(p, 'a', 'an', 'b', 'an', label='pushes the wrist down')
    # 2 the near leg comes over his forearm (the trap)
    p.add(ftop(2, 0, 2), fbot(2, expr='squint')); trap(); grip(p, 'a', 'an', 'b', 'an', label='wrist')
    p.foot('a', 'ln', 'b', K['fore'], K['uhip'], foot='levelR', bend=1, short=2, label='calf over his forearm')
    # 3.. (user bob, user lean, his lean, collar stage: 0 feed / 1 deep / 2 deep+pull, lapel, expr)
    for j, (db, dl, bdl, st, lap, ex) in enumerate(K['seq']):
        k = 3 + j
        p.add(ftop(k % 4, db, dl), fbot(k % 4, 1, bdl, expr=ex)); trap()
        p.foot('a', 'ln', 'b', K['fore'], K['uhip'], foot='levelR', bend=1, short=2, label='calf over his forearm')
        if st == 0: p.hand('a', 'an', 'b', CC['feed'], bend=1, label='feeds the collar')
        else: collar_arm(p, 2 if st == 2 else 0, -1 if st == 2 else 0)
        if lap: lapel_pull(p, lap)
        if j >= 2: grip(p, 'b', 'af', 'a', 'an', off=(-4, 1), label='free hand at the choking wrist')
    strain(p, row, K['strain'], [7, 9])
    HOLD[row] = [8, 9, 10]
    SPOT[row] = ('BackControl', 'top', BCLAY, 'plain')
    XPAIR[row] = {'legsOver': dict(BCT0['pair']['legsOver'], fromFrame=0), 'topFarOverFrom': 4}
    return p.a, p.b, 7, 'Jigoku-Jime', {}


JG = dict(wrist=(36, 44), abend=1, fore=(36, 40), uhip=(33, 52), strain=(44, 13),
          seq=[(0, 2, 0, 0, 0, 'squint'), (0, 3, 0, 1, 0, 'squint'), (0, 2, 0, 1, 31, 'squint'), (-1, 3, 0, 1, 31, 'squint'),
               (1, -9, -5, 2, 35, 'pain'), (1, -8, -4, 1, 34, 'pain'), (1, -9, -5, 2, 35, 'pain'), (1, -8, -4, 1, 34, 'pain')])
SUBS['JigokuJime'] = jigokujime; INTENT['JigokuJime'] = jigokujime.__doc__


def ezequiel_build(row, name, TOP, BOT, bdy0, spot, K):
    """the sleeve choke on a lying receiver (Ezequiel from Mount, Sode-Guruma-Jime from Guard top)"""
    p = Pair(row)
    up = lambda k, db=0, dl=0, **o: F(TOP(k), bob=tuple(v + db for v in TOP(k)['bob']), lean=(0, TOP(k)['lean'][1] + dl), **o)
    bot = lambda k, dy=0, cu=0, **o: F(BOT(k), rot=(270, 10, BOT_DY + bdy0 + dy, False), lean=(BOT(k)['lean'][0], BOT(k)['lean'][1] + cu), **o)
    p.add(up(0), bot(0))
    # (user bob, user lean, near-hand stage: 0 idle / 1 sleeve / 2 blade, his dy, expr, his hands)
    for j, (db, dl, st, bdy, ex, hands) in enumerate(K['seq']):
        k = 1 + j
        p.add(up(k % 4, db, dl, root=(K['slide'][j], 0)), bot(k % 2, bdy, K['curl'][j], expr=ex))
        p.hand('a', 'af', 'b', K['nape'], bend=1, label='behind his head')
        if st == 1: p.hand('a', 'an', 'b', K['sleeve'], bend=1, label='inside the far sleeve')
        elif st == 2: p.hand('a', 'an', 'b', (K['throat'][0], K['throat'][1] + (1 if ex == 'pain' and j % 2 == 0 else 0)), bend=K['bbend'], label='blade across the throat')
        if hands:
            grip_elbow(p, 'b', 'an', 'a', 'an', label='pushes the elbow'); grip_elbow(p, 'b', 'af', 'a', 'an', label='pushes the elbow 2')
    strain(p, row, K['strain'], [7, 9])
    HOLD[row] = [8, 9, 10]
    SPOT[row] = spot
    return p.a, p.b, 7, name, {}




def ezequiel():
    """Ezequiel (Jiu-Jitsu L2; the fist / sleeve choke, "mount and guard", here from Mount top, user = mountTop), v1:
    the user leans in; the far arm slides behind his head (the hand cupping the back of his skull, the near hand gripping
    inside the far sleeve); the near hand comes out of the sleeve and the knife edge of the forearm drops across the
    front of his throat, elbow up, in the open space above his chest. His hands push at the user's elbow. IMPACT: the
    user drops the weight forward through the blade while the far arm lifts his head into it; strain in open space
    above his face. Hold: the blade pulses, his hips bridge 1 px."""
    return ezequiel_build('Ezequiel', 'Ezequiel', MTOP, MBOT, 0, ('Mount', 'top', MLAY, None), EZ)


def sodegurumajime():
    """Sode-Guruma-Jime (Judo, Kosen L2; the sleeve wheel choke, the Judo name of the same grip as Ezequiel; here from
    inside his guard, user = guardTop), v1: the user postures in, the far arm behind his head, the near hand in the far
    sleeve, then the knife edge of the near forearm across his throat, his head lifted into it; his closed guard stays
    locked round the user's waist, his hands push the user's elbow. IMPACT: the weight drops through the blade; strain in
    open space above his face. Hold: pulses."""
    return ezequiel_build('SodeGurumaJime', 'Sode-Guruma-Jime', GTOP, GBOT, -1, ('Guard', 'top', GLAY, True), SG)


# his upright local frame (lying rot 270): the nape (behind the neck), the throat, the far sleeve at his far shoulder
EZ = dict(curl=[0, 3, 6, 9, 11, 11, 14, 13, 14, 13], nape=(29, 17), sleeve=(33, 22), throat=(37, 21), bbend=-1, strain=(46, 13),
          slide=[2, 2, 0, 0, 0, 0, 0, 0, 0, 0],
          seq=[(0, 3, 0, 0, 'squint', 0), (0, 5, 1, 0, 'squint', 0), (0, 7, 1, 0, 'squint', 1), (0, 8, 2, 0, 'squint', 1),
               (-1, 7, 2, 0, 'squint', 1), (-1, 8, 2, 0, 'squint', 1), (0, 11, 2, 0, 'pain', 1), (0, 10, 2, -1, 'pain', 1),
               (0, 11, 2, 0, 'pain', 1), (0, 10, 2, 0, 'pain', 1)])
SG = dict(EZ, slide=[2, 2, 2, 0, 0, 0, 0, 0, 0, 0])
SUBS['Ezequiel'] = ezequiel; INTENT['Ezequiel'] = ezequiel.__doc__
SUBS['SodeGurumaJime'] = sodegurumajime; INTENT['SodeGurumaJime'] = sodegurumajime.__doc__


# ------------------------------------------------ catch (2026-12-22) ---------------------------------------------------
# Study: /mnt/project-files/balance-sheet/catch-study-v1.md. Neck Crank from the Front Headlock (user = frontHeadlockTop),
# Double Wristlock from North-South top. Sheet damage is flat (12, not /rnd): both are built as a crank that lands once
# (impact held, a 2-frame crank pulse the testbed can loop if they are ruled maintained) and lets go.
PDX['NeckCrank'] = FH3['pdx']


def neckcrank():
    """Neck Crank (Wrestling, Catch L4, "grows from the Leg Ride"; Cripple (neck); user = frontHeadlockTop E), v1: the
    Front Choke entry (the user walks in off the sprawl, comes up on his knees, his head clamped under the near armpit,
    the near arm over the back of his head). The far hand cups his chin. IMPACT: the crank: the far hand drives his
    chin up and round toward the user's far shoulder while the near arm pins the back of his head and the user leans
    back: his face is wrenched up out of the armpit into open space, neck bent back and twisted; strain beside his neck.
    Crank pulse, then the user lets go and he drops back down."""
    row = 'NeckCrank'; p = Pair(row); K = NC
    up = lambda k, dl=0, db=0, **o: F(GTOP(k), lean=(0, FC['lean'] + dl), bob=tuple(v + db for v in GTOP(k)['bob']), **o)
    bow = lambda k, key, ex='pain', **o: F(GTOP(k), bob=tuple(a + b for a, b in zip(GTOP(k)['bob'], K[key][:3])), lean=(0, K[key][3]), expr=ex,
                                           **({'neck': K['neck'][key]} if key in K['neck'] else {}), **o)
    fhl_start(p)
    p.add(FHTOP(root=(FC['in'], 0)), FHBOT()); wrap(p, THROAT_FH)
    for j, (key, dl, db, ex) in enumerate(K['seq']):
        p.add(up(j % 4, dl, db), bow(j % 4, key, ex)); headlock(p, K['nk'][key])
        if key.startswith('c'):
            p.hand('a', 'af', 'b', K['chin'], bend=1, label='drives the chin round')
            # v1.2: his hands on the cranking hand at his chin (not reaching past the user)
            grip(p, 'b', 'an', 'a', 'af', off=K['hands'][0], label='grabs the cranking wrist')
            grip(p, 'b', 'af', 'a', 'af', off=K['hands'][1], label='grabs the cranking wrist 2')
    for k in K['strain_k']: strain(p, row, K['strain'], [k])
    HOLD[row] = K['hold']
    SPOT[row] = ('FrontHeadlock', 'top', FHLAY, 'plain')
    XPAIR[row] = {'throwerOverFrames': [0, 1], 'partnerOverFrames': [2 + j for j, q in enumerate(K['seq']) if q[0].startswith('c')]}
    return p.a, p.b, K['act'], 'Neck Crank', {}


# v1.2 (Christopher 2026-12-22 13:26 ET "review anatomical composition"): the crank keys keep his torso bowed as b3
# (v1.1 stood him upright, so his knees ran into the user's and his arms reached through the user's chest); only the
# head rises out of the armpit and kinks back at the neck; his hands grab the cranking wrist at his chin
NC = dict(b1=FC['b1'], b2=FC['b2'], b3=FC['b3'], c1=(2, 8, 4, 9), c2=(2, 7, 4, 9), hands=((-2, 1), (-1, 2)),
          nk=dict(b1=(9, 4), b2=(9, 4), b3=(8, 4), c1=(15, 1), c2=(15, 2)), chin=(39, 22),
          # frames 2..: (his key, user lean, user bob, his expr)
          seq=[('b1', 10, 4, 'squint'), ('b2', 0, 0, 'squint'), ('b3', 1, 0, 'squint'), ('c1', -4, 0, 'pain'), ('c2', -5, 0, 'pain'),
               ('b3', 0, 0, 'pain'), ('b2', 0, 0, 'pain')],
          # v1.3 (Christopher 2026-12-22 13:31 ET: head read as tilted up): the crank bends the neck FORWARD (chin to chest, lean.neck +), on the crank frames the
          # head kinks back at the neck (lean.neck, his local -x = toward his back) instead of riding the torso
          neck=dict(c1=3, c2=4),
          act=5, hold=[5, 6], strain_k=[5, 6], strain=(46, 18))
SUBS['NeckCrank'] = neckcrank; INTENT['NeckCrank'] = neckcrank.__doc__


from throws_sheet import NST, NSB, NST0, NS_DX
NEXT['NorthSouth'] = ('northSouthTop', 'northSouthBottom')
PDX['DoubleWristlock'] = NS_DX
NSLAY = NST0['pair']['layering']


def doublewristlock():
    """Double Wristlock (Wrestling, Catch L2, "Catch's signature hold, the original kimura"; Cripple (arm); from
    North-South top, user = northSouthTop), v1: from the chest-down North-South ride the user's far hand catches his near
    wrist as he frames and lifts it off the mat; his upper arm comes straight up from the shoulder, elbow bent 90, the
    forearm pointing toward his feet (in the open space above both bodies, the house rule for locks). The user's near arm
    threads behind his upper arm and grips the user's own wrist (figure-four). IMPACT: the crank: the user lifts the
    chest and drives the wrist down toward his hip while the figure-four holds the elbow up: the shoulder turned in
    (internal rotation); strain beside his shoulder in open space. Crank pulse, then the user lets go."""
    row = 'DoubleWristlock'; p = Pair(row); K = DW
    top = lambda k, dl=0, **o: F(NST(k), lean=(0, NST(k)['lean'][1] + dl), **o)
    bot = lambda k, dy=0, **o: F(NSB(k), rot=(270, 10, K['bdy'] + dy, True), **o)
    p.add(top(0), bot(0))
    # (user lean, his arm stage, his dy, his expr, figure-four)
    for j, (dl, arm, bdy, ex, f4) in enumerate(K['seq']):
        k = 1 + j
        p.add(top(k % 4, dl), bot(k % 2, bdy, expr=ex, an=K['arm'][arm]))
        grip(p, 'a', 'af', 'b', 'an', label='wrist')
        if f4 == 1: grip_elbow(p, 'a', 'an', 'b', 'an', label='behind the elbow')
        elif f4 == 2: grip(p, 'a', 'an', 'a', 'af', off=(1, 2), bend=-1, label='figure-four')
    for k in K['strain_k']: strain(p, row, K['strain'], [k])
    HOLD[row] = K['hold']
    SPOT[row] = ('NorthSouth', 'top', NSLAY, NST0['pair']['mountLayering'] and {k: v for k, v in NST0['pair']['mountLayering'].items() if k not in ('fromFrame', 'order')})
    return p.a, p.b, K['act'], 'Double Wristlock', {}


# his near arm (lying, his local: -90 = the sky, 180 = toward his head, 0 = toward his feet)
DW = dict(bdy=0, arm=[band(-60, -100), band(-80, -40), band(-90, 0), band(-85, 30), band(-80, 45), band(-60, -60)],
          seq=[(0, 0, 0, 'squint', 0), (0, 1, 0, 'squint', 0), (0, 2, 0, 'squint', 1), (0, 2, 0, 'squint', 2), (1, 2, 0, 'squint', 2),
               (-3, 3, 0, 'pain', 2), (-3, 4, -1, 'pain', 2), (-2, 3, 0, 'pain', 2), (0, 5, 0, 'pain', 0)],
          act=6, hold=[6, 7], strain_k=[6, 7], strain=(44, 30))
SUBS['DoubleWristlock'] = doublewristlock; INTENT['DoubleWristlock'] = doublewristlock.__doc__

if __name__ == '__main__':
    for r in sys.argv[1:] or list(SUBS): print(*emit(r))
