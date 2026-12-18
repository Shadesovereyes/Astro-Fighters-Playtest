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


def lp(fr, pt):
    """a body point moved by the frame's lean (shear): rows above the hip shift by lean[1] in proportion up to the shoulder"""
    l = (fr.get('lean') or (0, 0))[1]
    return (pt[0] + l * max(0.0, min(1.0, (44 - pt[1]) / 21)), pt[1])


def own_arm(p, who, arm, local, bend=1):
    """pose a fighter's own arm to a point in its own frame (render coords), e.g. his pinned hand on the mat"""
    fr = (p.a if who == 'a' else p.b)[-1]; fr[arm] = CT.arm_to(fr, local, bend)


def grip_elbow(p, who, arm, tgt_who, tgt_arm, bend=1, label='elbow'):
    to = (p.b if tgt_who == 'b' else p.a)[-1]
    e = elbow_pt(to, to[tgt_arm]); bob = to.get('bob') or (0, 0, 0)
    y = e[1] - bob[0]; y = y if y >= 21 else e[1] - bob[1]
    p.hand(who, arm, tgt_who, (e[0], y), bend=bend, label=label)


def americana():
    """Americana (keylock, Mount top, user = mountTop), study v2: his near arm is already pushing on the user's chest
    (idle). The user takes the wrist (near hand) and the elbow (far hand), straightens the arms and drives the arm back
    past his head, then drops the chest onto his chest (quarter turn forward, knees staying on the mat by his hips): the
    wrist pinned on the mat beside his head, the user's near elbow framing on the mat by his neck, head down by the
    wrist. The far arm threads under his upper arm to the user's own wrist (figure-four, drawn behind his arm). The lock
    (paintbrush): his hand slides along the mat toward his shoulder while the elbow lifts off it; his shoulder lifts,
    free hand pushing the user's hip. Hold loop: paintbrush pulses, hips bridge 1 px. (Side view: his arm out to the side
    at 90 is drawn projected, elbow beside his head and hand on the mat past it.)"""
    p = Pair('Americana')
    up = lambda k, db=0, dl=0, **o: F(MTOP(k), bob=tuple(v + db for v in MTOP(k)['bob']), lean=(0, MTOP(k)['lean'][1] + dl), **o)
    down = lambda k, dy, lean, **o: F(MTOP(k), bob=(0, 0, 0), lean=(0, lean), ln='fhb-near', lf='fhb-far', rot=(90, AM['dx'], dy, False), **o)
    bot = lambda k, dy=0, **o: F(MBOT(k), rot=(270, 10, BOT_DY + dy, False), **o)
    p.add(up(0), bot(0))
    # 1 he pushes on the user's chest (arm straight); the user sinks onto it: near hand the wrist, far hand the elbow
    p.add(up(1, 2, 2), bot(1, expr='squint'))
    p.hand('b', 'an', 'a', (37, 30), label='push'); grip(p, 'a', 'an', 'b', 'an'); grip_elbow(p, 'a', 'af', 'b', 'an')
    # 2 the user's weight comes forward over the arm (kneeling-over lean, as the approved Snap Down top), his arm bending back
    p.add(up(2, 3, 6), bot(0, expr='squint'))
    own_arm(p, 'b', 'an', (40, 21), bend=1); grip(p, 'a', 'an', 'b', 'an'); grip_elbow(p, 'a', 'af', 'b', 'an')
    # 3 the user tips forward over the arm (quarter turn, torso steep), still holding wrist and elbow
    p.add(down(2, AM['dy'] + AM['tipdy'], AM['tip']), bot(0, expr='squint'))
    own_arm(p, 'b', 'an', AM['tiparm'], bend=1); grip(p, 'a', 'an', 'b', 'an'); grip_elbow(p, 'a', 'af', 'b', 'an')
    # 4 onto straight arms: his arm driven back past his face
    p.add(down(3, AM['dy'] - 4, AM['slope'][0]), bot(1, expr='squint'))
    own_arm(p, 'b', 'an', (34, 10), bend=1); grip(p, 'a', 'an', 'b', 'an'); grip_elbow(p, 'a', 'af', 'b', 'an')
    # 5 the chest comes down; the wrist lands on the mat beside his head, elbow bent
    p.add(down(0, AM['dy'] - 1, AM['slope'][1]), bot(0, expr='squint'))
    own_arm(p, 'b', 'an', AM['pin'], bend=1); grip(p, 'a', 'an', 'b', 'an'); grip_elbow(p, 'a', 'af', 'b', 'an')
    # 6-7 chest on his chest (head kept up, so his face stays in view); near hand pins the wrist; far arm under his upper arm onto the
    # user's own wrist (figure-four); his free hand comes up to push the user's hip
    for k, dy, ex in ((6, 0, 'squint'), (7, 1, 'pain')):
        p.add(down(k % 4, AM['dy'] + dy, AM['lock']), bot(k % 2, expr=ex))
        own_arm(p, 'b', 'an', AM['pin'], bend=1); grip(p, 'a', 'an', 'b', 'an', bend=AM['frame'])
        grip(p, 'a', 'af', 'a', 'an', off=(1, 2), bend=-1, label='figure-four'); p.hand('b', 'af', 'a', (33, 42), label='push')
    # 8 IMPACT: paintbrush: the hand slides toward his shoulder on the mat, the elbow lifts; 9-11 hold (10 bridges 1 px)
    for k, (hp, bdy) in enumerate([(AM['brush'][0], 0), (AM['brush'][1], 0), (AM['brush'][2], -1), (AM['brush'][1], 0)]):
        p.add(down(k % 4, AM['dy'] + 1, AM['lock']), bot(k % 2, bdy, expr='pain'))
        p.b[-1]['an'] = hp; grip(p, 'a', 'an', 'b', 'an', bend=AM['frame'])
        grip(p, 'a', 'af', 'a', 'an', off=(1, 2), bend=-1, label='figure-four'); p.hand('b', 'af', 'a', (33, 42), label='push')
    strain(p, 'Americana', (32, 23), [8, 9, 11])
    HOLD['Americana'] = [9, 10, 11]
    SPOT['Americana'] = ('Mount', 'top', MLAY, {'bottomArmsOverFrom': 6})   # his locked arm (raised elbow) over the user's arms
    return p.a, p.b, 8, 'Americana', {}


AM = dict(dx=-3, dy=9, tip=-11, tipdy=-2, tiparm=(38, 15), lock=-6, slope=(-6, -6), pin=(30, 12), brush=[band(-150, 120), band(-145, 114), band(-156, 126)], frame=1)
NEW_A += [q for q in TS.NEW_B if q['name'] in ('fhb-near', 'fhb-far')]


SUBS['Americana'] = americana; INTENT['Americana'] = americana.__doc__

PDX['Kimura'] = 12   # guardTop / guardBottom partnerDx


def kimura():
    """Kimura (Guard bottom, user = guardBottom, drawn W; he is guardTop, drawn E), study v2: his near hand is posted on
    the user's belly (idle). The user's near hand takes that wrist and drives it to the mat beside her hip; the guard
    opens (knees up) and his posture breaks forward. Side crunch: the user's shoulders come up off the mat (lean on the
    lying body) and the hips escape out (root), the far arm reaching over his near shoulder; the far arm wraps over his
    triceps and grips the user's own wrist (figure-four), his upper arm trapped against her chest, his elbow bent 90,
    hand pointing at the mat. The legs close again (scissor over his back). The user falls back and cranks: he is
    pulled down and forward chest-first (quarter turn, on his knees), the arm turned up behind his back (upper arm along
    his back, forearm up to the shoulder blade), free hand posted on the mat. Hold loop: crank pulses 1 px."""
    p = Pair('Kimura')
    top = lambda k, db=0, dl=0, **o: F(GTOP(k), bob=tuple(v + db for v in GTOP(k)['bob']), lean=(0, GTOP(k)['lean'][1] + dl), **o)
    down = lambda k, **o: F(GTOP(k), bob=(0, 0, 0), lean=(0, KIM['lean']), ln='fhb-near', lf='fhb-far', af=band(-80, -60),
                            rot=(90, KIM['dx'], KIM['dy'], False), **o)
    bot = lambda k, crunch=0, **o: F(GBOT(k), rot=(270, 10, BOT_DY - 1, False), lean=(0, crunch), **o)
    opn = dict(ln='scb-near', lf='scb-far')      # guard opened: knees up, feet on the mat
    post, mat = KIM['post'], KIM['mat']          # his posted hand on her belly (idle) / driven down onto her hip (her local frame)
    p.add(top(0), bot(0))
    # 1 the user's near hand takes his posted wrist
    p.add(top(1), bot(1, expr='squint'))
    p.hand('a', 'an', 'b', post, label='post'); grip(p, 'b', 'an', 'a', 'an')
    # 2 she drives the wrist to the mat beside her hip and opens the guard; his posture breaks forward
    p.add(top(2, KIM['brk'][0], KIM['brk'][1]), bot(0, expr='squint', **opn))
    p.hand('a', 'an', 'b', lp(p.b[-1], mat), label='pinned'); grip(p, 'b', 'an', 'a', 'an')
    # 3 side crunch + hips out: shoulders up, far arm reaching over his near shoulder
    p.add(top(3, KIM['brk'][0] + 1, KIM['brk'][1]), bot(1, KIM['crunch'], root=(KIM['hipout'], 0), expr='squint', **opn))
    p.hand('a', 'an', 'b', lp(p.b[-1], mat), label='pinned'); grip(p, 'b', 'an', 'a', 'an'); grip_elbow(p, 'b', 'af', 'a', 'an', label='over the triceps')
    # 4 figure-four: far arm over his triceps onto her own wrist; his arm off the mat, elbow 90 at her chest, hand down
    p.add(top(0, 3, 3), bot(0, KIM['crunch'], expr='squint', **opn))
    p.hand('a', 'an', 'b', lp(p.b[-1], KIM['trap']), bend=KIM['trapbend'], label='trapped'); grip(p, 'b', 'an', 'a', 'an')
    grip(p, 'b', 'af', 'b', 'an', off=(1, 2), bend=-1, label='figure-four')
    # 5 the legs close over his back (scissor), she starts back down
    p.add(top(1, 4, 3, expr='squint'), bot(1, KIM['crunch'] - 3, expr='squint'))
    p.hand('a', 'an', 'b', lp(p.b[-1], KIM['trap']), bend=KIM['trapbend'], label='trapped'); grip(p, 'b', 'an', 'a', 'an')
    grip(p, 'b', 'af', 'b', 'an', off=(1, 2), bend=-1, label='figure-four')
    # 6 she falls back toward the mat, the crank starts: he is yanked forward over her (kneeling-over lean)
    p.add(top(2, 7, 9, expr='pain'), bot(0, 3, expr='squint'))
    p.hand('a', 'an', 'b', lp(p.b[-1], KIM['trap']), bend=KIM['trapbend'], label='trapped'); grip(p, 'b', 'an', 'a', 'an')
    grip(p, 'b', 'af', 'b', 'an', off=(1, 2), bend=-1, label='figure-four')
    # 7 her back on the mat: he is pulled down chest-first, the arm turning behind his back
    p.add(down(3, an=KIM['crank'][3], expr='pain'), bot(1, expr='squint'))
    grip(p, 'b', 'an', 'a', 'an'); grip(p, 'b', 'af', 'b', 'an', off=(1, 2), bend=-1, label='figure-four')
    # 8 IMPACT: hammerlock (upper arm along his back, forearm up to the shoulder blade), free hand posted; 9-11 hold
    for k, ck in enumerate([KIM['crank'][0], KIM['crank'][1], KIM['crank'][2], KIM['crank'][1]]):
        p.add(down(k % 4, an=ck, expr='pain'), bot(k % 2, expr='squint'))
        grip(p, 'b', 'an', 'a', 'an'); grip(p, 'b', 'af', 'b', 'an', off=(1, 2), bend=-1, label='figure-four')
    strain(p, 'Kimura', (32, 23), [8, 9, 11], who='a')   # his shoulder rolled forward
    HOLD['Kimura'] = [9, 10, 11]
    SPOT['Kimura'] = ('Guard', 'bottom', GLAY, {'bottomOver': True, 'bottomArmsOverFrom': 7})
    return p.a, p.b, 8, 'Kimura', {}


KIM = dict(dx=-12, dy=4, lean=0, crunch=9, hipout=4, trap=(39, 34), trapbend=-1, post=(46, 35), mat=(38, 44), brk=(4, 5),
           crank=[band(20, 175), band(24, 178), band(16, 172), band(40, 150)])


SUBS['Kimura'] = kimura; INTENT['Kimura'] = kimura.__doc__

PDX['UdeGarami'] = 4   # sideControlTop / sideControlBottom partnerDx
SC_DY = 15             # the bottom unsnapped (same rows as the snapped idle)


def udegarami():
    """Ude Garami (downward bent-arm lock / near-side reverse keylock, Side Control top, user = sideControlTop), study v2:
    his near arm is framing on the user's neck (idle). The user's near hand catches that wrist and drives it down along
    his body, elbow bent 90, until the hand is pinned on the mat beside his hip, far from his chest; the user's chest
    stays heavy across him. The user's far arm slides under his upper arm and grips the user's own wrist (reverse
    figure-four). The lock: the user lifts his elbow off the mat while the hand stays low by his hip (turned behind his
    back); his shoulder rolls up off the mat, pain. Hold loop: crank pulses 1 px, his hips bridge 1 px. (Americana =
    hand up by the head; this one = hand down by the hip, elbow up.)"""
    p = Pair('UdeGarami')
    top = lambda k, **o: F(SCTOP(k), **o)
    bot = lambda k, dy=0, roll=0, **o: F(SCBOT(k), rot=(270, 10, SC_DY + dy, False), lean=(0, roll), **o)
    neck = (33, 19)
    p.add(top(0), bot(0))
    # 1 he pushes on the user's neck; the user's near hand catches the wrist
    p.add(top(1), bot(1, expr='squint'))
    p.hand('b', 'an', 'a', neck, label='frame'); grip(p, 'a', 'an', 'b', 'an')
    # 2 the wrist driven down along his body, elbow bent 90
    p.add(top(2), bot(0, an=UG['sweep'], expr='squint'))
    grip(p, 'a', 'an', 'b', 'an')
    # 3 the hand pinned on the mat beside his hip, far from his chest
    p.add(top(3), bot(1, an=UG['pin'], expr='squint'))
    grip(p, 'a', 'an', 'b', 'an')
    # 4 the far arm slides under his upper arm onto the user's own wrist (reverse figure-four); 5 grip set, hips sink 1
    for k, ex in ((0, 'squint'), (1, 'pain')):
        p.add(top(k, bob=(k, k, k)), bot(k, an=UG['pin'], expr=ex))
        grip(p, 'a', 'an', 'b', 'an'); grip(p, 'a', 'af', 'a', 'an', off=(1, 2), bend=-1, label='figure-four')
    # 6 IMPACT: the elbow lifts off the mat, the hand stays low by his hip; his shoulder rolls up; 7-9 hold (8 bridges)
    for k, (lk, dy, roll) in enumerate([(UG['lock'][0], 0, 3), (UG['lock'][1], 0, 2), (UG['lock'][2], -1, 3), (UG['lock'][1], 0, 2)]):
        p.add(top(k % 4, bob=(1, 1, 1)), bot(k % 2, dy, roll, an=lk, expr='pain'))
        grip(p, 'a', 'an', 'b', 'an'); grip(p, 'a', 'af', 'a', 'an', off=(1, 2), bend=-1, label='figure-four')
    strain(p, 'UdeGarami', (32, 23), [6, 7, 9])
    HOLD['UdeGarami'] = [7, 8, 9]
    SPOT['UdeGarami'] = ('SideControl', 'top', SCLAY, 'plain')   # as the Side Control idle pair (pp: top body, bottom body, bottom arms, top arms)
    return p.a, p.b, 6, 'Ude Garami', {}


UG = dict(sweep=band(-35, 55), pin=band(-8, 72), lock=[band(-50, 60), band(-45, 55), band(-56, 66)])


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
