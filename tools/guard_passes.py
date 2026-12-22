"""Balance-sheet group 7 guard passes (study /mnt/project-files/balance-sheet/guard-sweeps-passes-study-v1.md).
CANDIDATES only, E/W. Built on the approved Guard Pass (tools/guardpass.py, v2.1 2026-11-29): the fighter in the guard
(E, guardTop) passes the guard player (W, guardBottom) and ends chest-down across him in Side Control. Every row keeps
the approved opening (hands post on the hips, posture up, the ankle lock bursts open on the impact frame 2, held on 3)
and the approved ending (drop the knees beside the ribs, chest-down into the sideControlTop idle), and replaces the
middle with its own pass. No fx (Christopher 2026-11-29 17:13 ET: none on this transition).
usage: python3 -I tools/guard_passes.py <Row>   (prints: top-state bottom-state frames)"""
import sys, copy
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
sys.path.insert(0, '/mnt/project-files/hex-sprites/tools')
from gen import build, save, load
from guardmoves import fr, F, band, P, poses, withx, D, GT, GB, MT, MB
import guardpass as GP
SCT, SCB, G = GP.SCT, GP.SCB, GP.G
IMPACT = 2
NET = 14            # the approved pass's net root: the pivots end as in Side Control

ROWS = {}
def row(f): ROWS[f.__name__] = f; return f

def base():
    T, B = GP.frames({})
    t0, b0 = T[0], B[0]
    stand = lambda **k: F(fr(G), **{**dict(ln='guard-low-rear', lf='guard-low-lead', an=band(-30, -40), af=band(-34, -44)), **k})
    kneel = lambda **k: F(t0, **k)
    return T, B, t0, b0, stand, kneel

# extra leg poses: top (upright frame) and bottom (lying frame: +x = sky, rows toward the feet)
XT = [P('slice-near', 33, 52, 45, 58, 33, 58, 'levelL')]
XB = [P('ou-up', 31, 40, 45, 38, 52, 31, 'pointDR'), P('fold-near', 32, 42, 40, 50, 34, 58, 'levelL'), P('fold-far', 31, 42, 39, 51, 33, 58, 'levelL')]

def tail(T, B, mid_t, mid_b):
    """opening (0-3) + the row's middle + the approved ending (drop the knees: T[7], chest-down: T[8:]); 16 frames max"""
    T = [copy.deepcopy(t) for t in T]
    for k in (1, 2, 3):          # the approved opening's posting arms bend a few degrees backwards: bend them forward instead
        for side in ('an', 'af'):
            a = T[k][side]
            if a['elbow']['angle'] > a['angle']: T[k][side] = band(a['angle'], a['angle'] - (a['elbow']['angle'] - a['angle']))
    TT = T[:4] + mid_t + T[7:]; BB = B[:4] + mid_b + B[7:]
    TT, BB = TT[:16], BB[:16]
    return TT, BB

@row
def Toreando():
    """Toreando: stands in the opened guard, grips both knees (4), throws the legs aside like a cape (5), runs round the
    other way (6), drops chest-down into Side Control."""
    T, B, t0, b0, stand, kneel = base()
    mt = [stand(bob=(5, 5, 6), lean=(2, 6), an=band(-10, -20), af=band(-14, -24), root=(-2, 0), expr='squint'),   # 4 grips the knees
          stand(bob=(6, 6, 7), lean=(-1, -2), an=band(35, 25), af=band(30, 20), expr='squint'),                     # 5 throws them aside
          stand(bob=(7, 7, 8), lean=(3, 8), an=band(-40, -50), af=band(-36, -46), root=(8, 0), expr='squint')]       # 6 runs round
    mb = [F(b0, ln='scb-near', lf='scb-far', an=band(-60, -110), af=band(-50, -96), expr='squint'),
          F(b0, ln='lying-near', lf='lying-far', an=band(-90, -140), af=band(-80, -130), expr='pain'),
          F(b0, ln='lying-near', lf='lying-far', an=band(-72, -150), af=band(-48, -100), expr='squint')]
    return tail(T, B, mt, mb) + ('Toreando Pass',)

@row
def KneeSlice():
    """Knee Slice: stays low, underhooks the far arm (4), drives the near knee across the guard player's thigh to the
    mat (5), slides the knee through with a crossface (6), hips down into Side Control."""
    T, B, t0, b0, stand, kneel = base()
    mt = [kneel(bob=(11, 11, 12), lean=(4, 12), an=band(-35, -55), af=band(-30, -50), expr='squint'),             # 4 underhook
          kneel(bob=(12, 12, 13), lean=(5, 14), ln='slice-near', an=band(-40, -60), af=band(-30, -50), root=(4, 0), expr='squint'),   # 5 knee across the thigh
          kneel(bob=(12, 12, 13), lean=(5, 14), ln='slice-near', an=band(-45, -65), af=band(-35, -55), root=(6, 0), expr='squint')]  # 6 slides through, crossface
    mb = [F(b0, ln='scb-near', lf='scb-far', an=band(-60, -110), af=band(-50, -96), expr='squint'),
          F(b0, ln='lying-near', lf='scb-far', an=band(-60, -110), af=band(-50, -96), expr='pain'),               # near thigh pinned flat
          F(b0, ln='lying-near', lf='lying-far', an=band(-72, -150), af=band(-48, -100), expr='squint')]
    return tail(T, B, mt, mb) + ('Knee Slice',)

@row
def Smash():
    """Smash Pass: half stands, folds both knees to one side (4), drops his hips on the stacked knees (5), walks round
    them (6) and drops chest-down into Side Control."""
    T, B, t0, b0, stand, kneel = base()
    mt = [stand(bob=(8, 8, 9), lean=(2, 6), an=band(-30, -50), af=band(-34, -54), expr='squint'),                  # 4 folds the knees
          kneel(bob=(10, 10, 11), lean=(5, 14), an=band(-30, -50), af=band(-26, -46), root=(4, 0), expr='squint'),     # 5 hips on the stacked knees
          kneel(bob=(11, 11, 12), lean=(5, 14), an=band(-35, -55), af=band(-30, -50), root=(6, 0), expr='squint')]   # 6 walks round
    mb = [F(b0, ln='fold-near', lf='fold-far', an=band(-60, -110), af=band(-50, -96), expr='squint'),
          F(b0, ln='fold-near', lf='fold-far', an=band(-60, -110), af=band(-50, -96), expr='pain'),
          F(b0, ln='lying-near', lf='lying-far', an=band(-72, -150), af=band(-48, -100), expr='squint')]
    return tail(T, B, mt, mb) + ('Smash Pass',)

@row
def LegDrag():
    """Leg Drag: stands, grips the near ankle and knee (4), drags the leg across the guard player's hips (5), pins it with
    his hip as he drops (6), chest to chest into Side Control."""
    T, B, t0, b0, stand, kneel = base()
    mt = [stand(bob=(5, 5, 6), lean=(1, 4), an=band(-20, -30), af=band(-10, -20), root=(-2, 0), expr='squint'),    # 4 grips ankle + knee
          stand(bob=(6, 6, 7), lean=(-1, 2), an=band(30, 10), af=band(20, 0), root=(4, 0), expr='squint'),         # 5 drags it across
          kneel(bob=(11, 11, 12), lean=(5, 14), an=band(-35, -55), af=band(-30, -50), root=(6, 0), expr='squint')]   # 6 hip pin
    mb = [F(b0, ln='scb-near', lf='scb-far', an=band(-60, -110), af=band(-50, -96), expr='squint'),
          F(b0, ln='fold-near', lf='lying-far', an=band(-80, -120), af=band(-70, -110), expr='pain'),            # dragged leg across
          F(b0, ln='fold-near', lf='lying-far', an=band(-72, -150), af=band(-48, -100), expr='squint')]
    return tail(T, B, mt, mb) + ('Leg Drag',)

@row
def OverUnder():
    """Over-Under: one arm under the near leg, one over the far thigh (4), lifts the near leg onto his shoulder and puts
    his head on the hip (5), stacks and walks round (6) into Side Control."""
    T, B, t0, b0, stand, kneel = base()
    mt = [kneel(bob=(11, 11, 12), lean=(4, 12), an=band(-20, -35), af=band(-35, -55), expr='squint'),                # 4 arms in
          kneel(bob=(10, 10, 11), lean=(6, 16), an=band(-15, -30), af=band(-40, -60), root=(4, 0), expr='squint'),   # 5 leg on the shoulder, head on the hip
          kneel(bob=(11, 11, 12), lean=(6, 16), an=band(-20, -35), af=band(-40, -60), root=(6, 0), expr='squint')]  # 6 stacks, walks round
    mb = [F(b0, ln='scb-near', lf='scb-far', an=band(-60, -110), af=band(-50, -96), expr='squint'),
          F(b0, ln='ou-up', lf='scb-far', an=band(-60, -110), af=band(-50, -96), expr='pain'),                    # near leg lifted high
          F(b0, ln='ou-up', lf='lying-far', an=band(-72, -150), af=band(-48, -100), expr='squint')]
    return tail(T, B, mt, mb) + ('Over-Under Pass',)

@row
def BodyLock():
    """Body Lock: locks both hands round the guard player's waist, chest on his hips (4), walks the near knee out (5),
    frees the leg and slides out (6) into Side Control."""
    T, B, t0, b0, stand, kneel = base()
    lock = dict(an=band(-30, -60), af=band(-26, -56))
    mt = [kneel(bob=(11, 11, 12), lean=(6, 16), expr='squint', **lock),                                            # 4 hands locked, chest down
          kneel(bob=(11, 11, 12), lean=(6, 16), ln='slice-near', root=(4, 0), expr='squint', **lock),              # 5 knee walks out
          kneel(bob=(12, 12, 13), lean=(6, 16), root=(6, 0), expr='squint', **lock)]                               # 6 frees the leg, slides
    mb = [F(b0, ln='scb-near', lf='scb-far', an=band(-60, -110), af=band(-50, -96), expr='pain'),
          F(b0, ln='lying-near', lf='scb-far', an=band(-60, -110), af=band(-50, -96), expr='pain'),
          F(b0, ln='lying-near', lf='lying-far', an=band(-72, -150), af=band(-48, -100), expr='squint')]
    return tail(T, B, mt, mb) + ('Body Lock Pass',)

@row
def XPass():
    """X Pass: stands out of reach, pushes both knees down to one side (4), steps across in an X, his near leg over the
    leg line (5), steps round (6) and drops into Side Control."""
    T, B, t0, b0, stand, kneel = base()
    mt = [stand(bob=(5, 5, 6), lean=(2, 6), an=band(-10, -20), af=band(-14, -24), root=(-4, 0), expr='squint'),    # 4 pushes the knees down
          stand(bob=(5, 5, 6), lean=(2, 4), ln='guard-low-lead', lf='guard-low-rear', an=band(-30, -40), af=band(-34, -44), root=(8, 0), expr='squint'),   # 5 X step
          stand(bob=(7, 7, 8), lean=(3, 8), an=band(-40, -50), af=band(-36, -46), root=(6, 0), expr='squint')]     # 6 steps round
    mb = [F(b0, ln='fold-near', lf='fold-far', an=band(-60, -110), af=band(-50, -96), expr='squint'),
          F(b0, ln='fold-near', lf='fold-far', an=band(-80, -130), af=band(-70, -120), expr='pain'),
          F(b0, ln='lying-near', lf='lying-far', an=band(-72, -150), af=band(-48, -100), expr='squint')]
    return tail(T, B, mt, mb) + ('X Pass',)

def run(name):
    T, B, label = ROWS[name]()
    n = len(T); assert n == len(B), (n, len(B))
    tot = sum(t['root'][0] for t in T); T[6] = F(T[6], root=(T[6]['root'][0] + NET - tot, 0))
    for who, L in (('top', T), ('bottom', B)):
        for k, f in enumerate(L):
            for side in ('an', 'af'):
                a = f[side]
                if isinstance(a, dict) and a.get('construction') == 'band' and a['elbow']['angle'] > a['angle']:
                    print(f'ELBOW {name} {who} frame {k} {side}: band({a["angle"]}, {a["elbow"]["angle"]}) bends backwards', file=sys.stderr)
    e = [{'frame': i, 'type': 'startup' if i < IMPACT else 'active' if i == IMPACT else 'recovery'} for i in range(n)]
    e[IMPACT].update({'move': label, 'damage': 'none', 'effect': 'pass: Guard -> Side Control (the passer ends Side Control top, the guard player Side Control bottom)', 'impactHold': 2})
    ev = {'rule': f'per-frame gameplay data per facing; frame {IMPACT} is the impact (the guard bursts open), held on frame {IMPACT + 1}', 'E': e, 'W': copy.deepcopy(e)}
    lay = ['guardBottom far-arm', 'guardTop far-arm, body, clothing, hair, eyes', 'guardBottom body, clothing, hair, eyes', 'guardTop arms', 'guardBottom arms']
    side = SCT['pair']['layering']
    pair = {'rule': f'paired Guard pass ({label}): the fighter in the guard (E) passes the guard player (W) and drops chest-down across him on the far side (drawn behind from frame 6); net root {NET} px as the approved Guard Pass',
            'partnerDx': 12, 'layering': lay, 'mountLayering': {'fromFrame': 0, 'order': lay, 'bottomOver': True, 'untilFrame': 5, 'orderAfter': side, 'topBehindFrom': 6}}
    BT = withx(GT); BT['legs']['poses'] += poses(SCT, 'sc-near', 'sc-far') + poses(G, 'guard-low-lead', 'guard-low-rear') + XT
    BB = withx(GB); BB['legs']['poses'] += poses(SCB, 'scb-near', 'scb-far') + poses(MB, 'lying-near', 'lying-far') + XB
    for s in (BT, BB):
        seen = set(); s['legs']['poses'] = [p for p in s['legs']['poses'] if not (p['name'] in seen or seen.add(p['name']))]
    st, hit = 'guard' + name, 'guard' + name + 'Hit'
    CA = 'candidate (not yet approved): E/W candidate v1 2026-12-22 ({}), awaiting user approval; S/N to author'
    t = build(BT, st, T, status=CA.format(f'Jiu-Jitsu {label}: Guard top -> Side Control top'), intent=ROWS[name].__doc__.replace('\n', ' '),
              pair=dict(pair, partner=hit, top='self'),
              clips={'rule': 'plays from guardTop; ends in Side Control (next: sideControlTop)', st: {'frames': list(range(n)), 'fps': 10, 'next': 'sideControlTop'}},
              events=ev, rmRule=f'per-frame step (screen px): net +{NET}, the pivots end as in Side Control', rotRule='quarter turns only: kneeling or standing, chest-down (90) from the drop', fx=None)
    b = build(BB, hit, B, status=CA.format('guard passed: Guard bottom -> Side Control bottom'),
              intent=f'The guard player, passed by the {label}: holds the guardBottom idle until the impact frame {IMPACT} (the ankle lock torn open), then his legs are handled by the pass and he settles into the sideControlBottom idle.',
              pair=dict(pair, partner=st, top='partner'),
              clips={'rule': f'plays on the guard player when the top fighter plays {st}; ends in Side Control (next: sideControlBottom)', hit: {'frames': list(range(n)), 'fps': 10, 'next': 'sideControlBottom'}},
              events=None, rmRule='in place', rotRule='quarter turns only: flat on the back (270) throughout', fx=None)
    for s in (t, b): s.pop('approved', None); s['cell'] = {'size': 96}   # as the approved guardPass: the chest-down top needs the wide cell
    save(t, D + st + '.json'); save(b, D + hit + '.json')
    print(st, hit, n)

if __name__ == '__main__':
    run(sys.argv[1])
