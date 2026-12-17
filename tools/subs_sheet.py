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
    a = math.radians(arm['angle']); e = math.radians(arm['elbow']['angle'])
    ex, ey = sx - math.sin(a) * 8, sy + math.cos(a) * 8
    return ex - math.sin(e) * 6, ey + math.cos(e) * 6


def elbow_pt(fr, arm):
    sx, sy = CT.shoulder(fr)
    a = math.radians(arm['angle'])
    return sx - math.sin(a) * 8, sy + math.cos(a) * 8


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


def americana():
    """Americana (keylock, Mount top): he pushes on the user's chest; the user pins that wrist to the mat beside his head,
    elbow bent 90, palm up, then threads the far arm under his upper arm to grip the user's own wrist (figure-four) and
    drops the chest over the arm; the lock: the wrist slides down the mat toward his hip while the elbow lifts, his
    shoulder turning out (held). Hold loop: the paint-brush slide pulses, his free hand pushes at the user's hip."""
    p = Pair('Americana')
    top = lambda k, db=0, dl=0, **o: F(MTOP(k), bob=tuple(v + db for v in MTOP(k)['bob']), lean=(0, MTOP(k)['lean'][1] + dl), **o)
    bot = lambda k, **o: F(MBOT(k), rot=(270, 10, BOT_DY, False), **o)
    p.add(top(0), bot(0))
    # 1 he pushes up on the chest; the user's near hand catches the wrist
    p.add(top(1), bot(1, an=band(-95, -100), expr='squint'))
    grip(p, 'a', 'an', 'b', 'an')
    # 2 the wrist driven to the mat beside his head, elbow bent 90; the user leans over it
    pin = band(-165, -200)
    p.add(top(2, 1, 1), bot(0, an=pin, expr='squint'))
    grip(p, 'a', 'an', 'b', 'an')
    # 3 figure-four: the far arm under his upper arm onto the user's own wrist, chest down over the arm
    p.add(top(3, 2, 2), bot(1, an=pin, expr='squint'))
    grip(p, 'a', 'an', 'b', 'an'); grip(p, 'a', 'af', 'b', 'an', off=(1, 2), bend=-1, label='figure-four')
    # 4 IMPACT: the wrist slides toward his hip, the elbow lifts, the shoulder turns out; 5 held; 6-8 hold loop
    lock = [band(-120, 150), band(-115, 145), band(-125, 155)]   # elbow up, back of the hand on the mat beside his head
    for k, (lk, db, ex) in enumerate([(lock[0], 2, 'pain'), (lock[0], 2, 'pain'), (lock[1], 1, 'pain'), (lock[2], 2, 'pain'), (lock[1], 1, 'pain')]):
        p.add(top(k % 4, db, 2), bot(k % 2, an=lk, af=band(-60, -40) if k % 2 else band(-50, -30), expr=ex))
        grip(p, 'a', 'an', 'b', 'an'); grip(p, 'a', 'af', 'b', 'an', off=(1, 2), bend=-1, label='figure-four')
    strain(p, 'Americana', (32, 23), [4, 5, 7])   # his shoulder turning out
    HOLD['Americana'] = [6, 7, 8]
    SPOT['Americana'] = ('Mount', 'top', MLAY, False)
    return p.a, p.b, 4, 'Americana', {}


SUBS['Americana'] = americana; INTENT['Americana'] = americana.__doc__

PDX['Kimura'] = 12   # guardTop / guardBottom partnerDx
KIM = dict(dx=-12, dy=4, lean=0)   # the collapsed top: turned placement, torso slope (shear) up onto the user's chest
NEW_A += [q for q in TS.NEW_B if q['name'] in ('fhb-near', 'fhb-far')]


def kimura():
    """Kimura (Guard bottom, user = guardBottom, drawn W; he is guardTop, drawn E): he posts a hand on the user's hip;
    the user's near hand takes the wrist and pulls, breaking his posture; the user shrimps the hips out toward him and
    the far arm goes over his upper arm to grip the user's own wrist (figure-four); the lock (chicken wing): his elbow is
    forced up past his ear and the hand cranked down behind his shoulder toward his back, head driven down onto the user.
    Hold loop: crank pulses 1 px, he strains with the free hand posted. (Quarter turns only: the user's sit-up is drawn
    as the hip-out shift, the body stays on the mat.)"""
    p = Pair('Kimura')
    top = lambda k, db=0, dl=0, **o: F(GTOP(k), bob=tuple(v + db for v in GTOP(k)['bob']), lean=(0, GTOP(k)['lean'][1] + dl), **o)
    bot = lambda k, **o: F(GBOT(k), rot=(270, 10, BOT_DY - 1, False), **o)
    post = (37, 40)    # the user's hip / lower belly (his upright local frame, front surface)
    p.add(top(0), bot(0))
    # 1 he posts his near hand on the user's hip
    p.add(top(1, 1, 1), bot(1))
    p.hand('a', 'an', 'b', post, label='post')
    # 2 the user's near hand takes the wrist and pulls: his posture breaks forward, the far arm reaches up for his shoulder
    p.add(top(2, 3, 2), bot(0, expr='squint'))
    p.hand('a', 'an', 'b', post, label='post'); grip(p, 'b', 'an', 'a', 'an'); p.hand('b', 'af', 'a', (31, 25), label='over the shoulder')
    # 3 hips out toward him (root 4); the far arm over his upper arm onto the user's own wrist: figure-four
    p.add(top(3, 5, 3), bot(1, root=(6, 0), expr='squint'))
    p.hand('a', 'an', 'b', (post[0], post[1] - 3), label='post'); grip(p, 'b', 'an', 'a', 'an'); grip(p, 'b', 'af', 'b', 'an', off=(1, 2), bend=-1, label='figure-four')
    # 4 IMPACT: the user falls back and cranks: he is pulled down chest-first onto the user (a quarter turn forward, on
    # his knees, torso sloping up onto the user's chest), the arm bent behind his back (hammerlock: upper arm back along
    # the spine side, forearm up toward the shoulder blade); free hand posted on the mat; 5 held; 6-8 hold (crank pulses)
    crank = [band(20, 175), band(24, 178), band(16, 172)]
    for k, (ck, ex) in enumerate([(crank[0], 'pain'), (crank[0], 'pain'), (crank[1], 'pain'), (crank[2], 'pain'), (crank[1], 'pain')]):
        p.add(F(GTOP(0), bob=(0, 0, 0), lean=(0, KIM['lean']), ln='fhb-near', lf='fhb-far', an=ck, af=band(-80, -60), expr=ex,
                rot=(90, KIM['dx'], KIM['dy'], False)), bot(k % 2, expr='squint', **({'root': (2, 0)} if k == 0 else {})))
        grip(p, 'b', 'an', 'a', 'an'); grip(p, 'b', 'af', 'b', 'an', off=(1, 2), bend=-1, label='figure-four')
    strain(p, 'Kimura', (32, 23), [4, 5, 7], who='a')   # his shoulder rolled forward
    HOLD['Kimura'] = [6, 7, 8]
    SPOT['Kimura'] = ('Guard', 'bottom', GLAY, {'bottomOver': True, 'bottomArmsOverFrom': 4})
    return p.a, p.b, 4, 'Kimura', {}


SUBS['Kimura'] = kimura; INTENT['Kimura'] = kimura.__doc__

PDX['UdeGarami'] = 4   # sideControlTop / sideControlBottom partnerDx
SC_DY = 15             # the bottom unsnapped (same rows as the snapped idle)


def udegarami():
    """Ude Garami (reverse keylock, Side Control top, user = sideControlTop): his near arm frames on the user's neck;
    the user's near hand catches the wrist and drives it down past his hip to the mat; the user's far arm threads under
    his upper arm and grips the user's own wrist (reverse figure-four), chest staying heavy across him; the lock: the
    user lifts his elbow off the mat and keeps the hand down by his hip, turning it behind his back, his shoulder
    rolling. Hold loop: crank pulses, his hips bridge 1 px. (Americana = hand up by his head; this one = hand down by
    his hip, elbow up.)"""
    p = Pair('UdeGarami')
    top = lambda k, **o: F(SCTOP(k), **o)
    bot = lambda k, dy=0, **o: F(SCBOT(k), rot=(270, 10, SC_DY + dy, False), **o)
    neck = (33, 19)
    p.add(top(0), bot(0))
    # 1 his near arm frames on the user's neck
    p.add(top(1), bot(1, expr='squint'))
    p.hand('b', 'an', 'a', neck, label='frame')
    # 2 the user's near hand catches the wrist, starts driving it down toward his hip
    p.add(top(2), bot(0, an=band(-60, -30), expr='squint'))
    grip(p, 'a', 'an', 'b', 'an')
    # 3 the wrist on the mat beside his hip; the far arm under his upper arm onto the user's own wrist (reverse figure-four)
    p.add(top(3), bot(1, an=band(-25, 20), expr='squint'))
    grip(p, 'a', 'an', 'b', 'an'); grip(p, 'a', 'af', 'a', 'an', off=(1, 2), bend=-1, label='figure-four')
    # 4 IMPACT: elbow lifted off the mat, hand kept down by his hip (turned behind his back); 5 held; 6-8 hold
    lock = [band(-100, 40), band(-95, 35), band(-106, 46)]
    for k, (lk, dy) in enumerate([(lock[0], 0), (lock[0], 0), (lock[1], 0), (lock[2], -1), (lock[1], 0)]):
        p.add(top(k % 4), bot(k % 2, dy, an=lk, expr='pain'))
        grip(p, 'a', 'an', 'b', 'an'); grip(p, 'a', 'af', 'a', 'an', off=(1, 2), bend=-1, label='figure-four')
    strain(p, 'UdeGarami', (32, 23), [4, 5, 7])
    HOLD['UdeGarami'] = [6, 7, 8]
    SPOT['UdeGarami'] = ('SideControl', 'top', SCLAY, 'plain')   # as the Side Control idle pair (pp: top body, bottom body, bottom arms, top arms)
    return p.a, p.b, 4, 'Ude Garami', {}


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
