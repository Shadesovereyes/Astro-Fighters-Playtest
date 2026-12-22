"""Balance-sheet group 7 guard sweeps (study /mnt/project-files/balance-sheet/guard-sweeps-passes-study-v1.md).
CANDIDATES only, E/W. Built on the approved Scissor Sweep machinery (tools/guardmoves.py): the guard player (W, lying)
sweeps the fighter in the guard (E, kneeling); the swept fighter tips back onto his back and the sweeper ends astride
in Mount. Each row replaces the scissor's setup and impact frames and keeps its approved fall + Mount tail.
usage: python3 -I tools/guard_sweeps.py <Row>   (prints: hit-state sweeper-state frames)"""
import sys, copy
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
from guardmoves import *
from guardmoves import scissor

ROWS = {}
def row(f): ROWS[f.__name__] = f; return f

def tail():
    """the scissor's fall (T4..) and rise (B5..) frames + its sweep leg poses"""
    T, B, _, sw = scissor()
    return T, B, sw

@row
def HipBump():
    """Hip Bump Sweep: opens the guard, posts the far hand and sits up, reaches the near arm over the top's shoulder and
    bumps the hips into his chest (impact 3); he tips back over his heels, the sweeper follows him over into Mount."""
    T, B, sw = tail(); t0, b0 = T[0], B[0]; mt = fr(MT)
    post = band(40, 20)            # far hand posted behind him on the mat (straight arm)
    over = band(-125, -160)        # near arm reaching over the top's near shoulder
    sit = lambda **k: F(mt, rot=(0, 0, 0, True), bob=(12, 12, 12), ln='sit-near', lf='sit-far', **k)
    TT = [t0, t0, t0,
          F(t0, lean=(-2, -6), an=band(-100, -130), af=band(-96, -126), expr='pain'),   # 3 IMPACT: hips bumped into his chest
          F(t0, lean=(-2, -6), an=band(-100, -130), af=band(-96, -126), expr='pain')] + T[4:]
    BB = [b0,
          F(b0, ln='shield-near', lf='lying-far', af=band(30, 10), an=band(-60, -90), root=(-1, 0), expr='squint'),  # 1 opens, posts
          sit(lean=(-3, -3), an=over, af=post, root=(-6, 0), expr='squint'),                                         # 2 sits up on the post
          sit(lean=(2, 3), an=band(-135, -175), af=post, root=(0, 0), expr='squint'),                                # 3 IMPACT: hips up into him
          sit(lean=(2, 3), an=band(-135, -175), af=post, expr='squint'),                                             # 4 held
          sit(lean=(3, 5), an=band(-120, -150), af=band(-40, -60), root=(3, 0)),                                     # 5 drives over after him
          sit(lean=(4, 6), an=band(-100, -140), af=band(-60, -90), root=(3, 0)),                                     # 6 follows the fall
          ] + B[6:]
    return TT, BB, 3, sw, 'Hip Bump Sweep'

SW = [P('swing-far', 30, 40, 40, 42, 51, 45, 'pointDR'),          # flower: far leg swung high (lying frame: +x = sky)
      P('hook-near', 31, 40, 44, 46, 46, 52, 'pointDR'),          # butterfly: near hook up under his thigh
      P('flat-near', 31, 40, 36, 47, 37, 56, 'pointDL')]

def seat(**k):
    mt = fr(MT); k = dict(dict(ln='sit-near', lf='sit-far'), **k); return F(mt, rot=(0, 0, 0, True), bob=(12, 12, 12), **k)

@row
def Butterfly():
    """Butterfly Sweep: opens the guard and sits up with both feet hooked inside the top's thighs, underhooks the near
    arm and grips the far sleeve, falls to his side and lifts the hook (impact 5): the top's hips go up and he is thrown
    over, a quarter turn onto his back; the sweeper follows him over into Mount."""
    T, B, sw = tail(); t0, b0 = T[0], B[0]
    lift = F(t0, lean=(4, 8), an=band(-20, -40), af=band(-16, -36), expr='pain')
    TT = [t0] * 5 + [lift, lift, F(lift, lean=(5, 10))] + T[5:]
    hook = lambda **k: seat(ln='sit-near', lf='sit-far', **k)
    BB = [b0,
          F(b0, ln='shield-near', lf='lying-far', root=(-1, 0), expr='squint'),                                 # 1 opens the guard
          hook(lean=(1, 2), an=band(-95, -120), af=band(-80, -100), root=(-6, 0), expr='squint'),             # 2 sits up: hooks in, underhook
          hook(lean=(2, 4), an=band(-100, -130), af=band(-85, -110), expr='squint'),                          # 3 chest to chest
          F(b0, ln='hook-near', lf='lying-far', an=band(-50, -80), af=band(-40, -70), root=(6, 0), expr='squint'),  # 4 falls to his side
          F(b0, ln='kick-near', lf='flat-near', an=band(-20, -40), af=band(-14, -30), expr='squint'),           # 5 IMPACT: hook lifts
          F(b0, ln='kick-near', lf='flat-near', an=band(-20, -40), af=band(-14, -30), expr='squint')] + B[5:]
    return TT, BB, 5, sw, 'Butterfly Sweep'

@row
def Flower():
    """Flower Sweep (pendulum): closed guard, grips the near sleeve and hooks the far leg, angles out, swings the far leg
    high like a pendulum and chops with the near leg (impact 5): the top topples over the trapped arm, a quarter turn
    onto his back; the sweeper rolls up after him into Mount."""
    T, B, sw = tail(); t0, b0 = T[0], B[0]
    top = F(t0, lean=(1, 3), an=band(-55, -85), af=band(-60, -90), expr='pain')
    TT = [t0] * 5 + [top, top] + T[4:]
    BB = [b0,
          F(b0, an=band(-30, -50), af=band(-60, -100), expr='squint'),                                          # 1 sleeve + leg grips
          F(b0, an=band(-30, -50), af=band(-60, -100), root=(-2, 0), expr='squint'),                            # 2 angles out
          F(b0, ln='cg-near', lf='swing-far', an=band(-25, -45), af=band(-70, -110), expr='squint'),            # 3 far leg swings up
          F(b0, ln='chop-far', lf='swing-far', an=band(-20, -40), af=band(-70, -110), expr='squint'),           # 4 chop
          F(b0, ln='chop-far', lf='kick-near', an=band(-10, -30), af=band(-40, -70), expr='squint'),            # 5 IMPACT: pendulum down, topples him
          F(b0, ln='chop-far', lf='kick-near', an=band(-10, -30), af=band(-40, -70), expr='squint')] + B[5:]
    return TT, BB, 5, sw, 'Flower Sweep'

def run(name):
    T, B, IMPACT, sw, label = ROWS[name]()
    sw = sw + SW
    while len(B) < len(T): B.insert(IMPACT + 2, copy.deepcopy(B[IMPACT + 2]))
    tot = sum(b['root'][0] for b in B); B[-4] = F(B[-4], root=(B[-4]['root'][0] + 9 - tot, 0))   # end on the Mount spot (scissor net 9 px)
    n = len(T); assert n == len(B), (n, len(B))
    e = [{'frame': i, 'type': 'startup' if i < IMPACT else 'active' if i == IMPACT else 'recovery'} for i in range(n)]
    e[IMPACT].update({'move': label, 'damage': 'none', 'effect': 'sweep: the guard player ends Mounting (top), the swept fighter Mounted (bottom)', 'impactHold': 2})
    ev = {'rule': f'per-frame gameplay data per facing; frame {IMPACT} is the impact, held on frame {IMPACT + 1}', 'E': e, 'W': copy.deepcopy(e)}
    swap = IMPACT + 3
    lay = ['guardBottom far-arm', 'guardTop far-arm, body, clothing, hair, eyes', 'guardBottom body, clothing, hair, eyes', 'guardTop arms', 'guardBottom arms']
    lay2 = ['swept (now bottom) far-arm, body, clothing, hair, eyes', 'sweeper (now top) far-arm, body, clothing, hair, eyes', 'swept arms', 'sweeper arms']
    pair = {'rule': f'paired Guard sweep ({label}): the guard player (W) sweeps the fighter in the guard (E); from frame {swap} the roles swap and the pair ends in Mount with the sweeper on top',
            'partnerDx': 12, 'layering': lay, 'mountLayering': {'fromFrame': 0, 'order': lay, 'bottomOver': True, 'topSwapFrom': swap, 'orderFromSwap': lay2}}
    BT = withx(GT); BT['legs']['poses'] += poses(MB, 'lying-near', 'lying-far')
    BB = withx(GB); BB['legs']['poses'] += poses(MT, 'kneel-near', 'kneel-far') + sw
    st, hit = 'guard' + name, 'guard' + name + 'Hit'
    fxB = {IMPACT: [('strain', [6, 40])], IMPACT + 1: [('strain', [6, 40])]}
    fxT = {IMPACT: [('hitStar', [48, 30])], IMPACT + 1: [('hitStar', [48, 30])], IMPACT + 2: [('lines', [16, 34])], IMPACT + 4: [('dustBig', [28, 62]), ('puff', [50, 62])]}
    CA = 'candidate (not yet approved): E/W candidate v1 2026-12-22 ({}), awaiting user approval; S/N to author'
    t = build(BT, hit, T, status=CA.format('swept: Guard top -> Mount bottom'), intent=f'The fighter in the guard, swept by the {label}: holds the guardTop idle until the impact frame {IMPACT}, tips backward, a quarter turn onto the back and settles into the mountBottom idle.',
              pair=dict(pair, partner=st, top='self'), clips={'rule': 'plays from guardTop; ends Mounted (next: mountBottom)', hit: {'frames': list(range(n)), 'fps': 10, 'next': 'mountBottom'}},
              events=None, rmRule='in place', rotRule=f'quarter turns only: kneeling (0) to frame {IMPACT + 2}, a quarter turn backward (270) after',
              fx=fxrec(fxT, 'impact star in open space beside the struck point on the impact frame; speed lines on the fall; dust where the back lands', top=True))
    b = build(BB, st, B, status=CA.format(f'Jiu-Jitsu {label}: Guard bottom -> Mount top'), intent=ROWS[name].__doc__.replace('\n', ' '),
              newPoses=(), pair=dict(pair, partner=hit, top='partner'), clips={'rule': 'plays from guardBottom; ends Mounting (next: mountTop, same facing)', st: {'frames': list(range(n)), 'fps': 10, 'next': 'mountTop'}},
              events=ev, rmRule='per-frame step (screen px): slides toward the swept fighter as it sits up', rotRule='quarter turns only',
              fx=fxrec(fxB, 'effort strain in open space behind the sweeper on the impact'))
    for s in (t, b): s.pop('approved', None)
    save(t, D + hit + '.json'); save(b, D + st + '.json')
    print(hit, st, n)

if __name__ == '__main__':
    run(sys.argv[1])
