"""Balance-sheet group 7 guard sweeps (study /mnt/project-files/balance-sheet/guard-sweeps-passes-study-v1.md).
CANDIDATES only, E/W. Built on the approved Scissor Sweep machinery (tools/guardmoves.py): the guard player (W, lying)
sweeps the fighter in the guard (E, kneeling); the swept fighter tips back onto his back and the sweeper ends astride
in Mount. Each row replaces the scissor's setup and impact frames and keeps its approved fall + Mount tail.
usage: python3 -I tools/guard_sweeps.py <Row>   (prints: hit-state sweeper-state frames)"""
import sys, copy
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
from guardmoves import *
from guardmoves import scissor
from throws_sheet import flips

ROWS = {}
def row(f): ROWS[f.__name__] = f; return f

def tail():
    """the scissor's fall (T4..) and rise (B5..) frames + its sweep leg poses"""
    T, B, _, sw = scissor()
    return T, B, sw

@row
def HipBump():
    """Hip Bump Sweep: opens the guard and comes up on the far elbow and posted hand (reclined), sits up and wraps the
    near arm over the top's near arm (trapping it), then drives the hips up and forward off the mat into his chest
    (impact 4): the top is knocked back over his heels, tips onto his back and the sweeper follows him over into Mount."""
    T, B, sw = tail(); t0, b0 = T[0], B[0]; mt = fr(MT)
    post = band(40, 20)            # far hand posted behind him on the mat (straight arm)
    over = band(-60, -110)        # near arm reaching over the top's near shoulder
    sit = lambda **k: seat(**k)
    knee = lambda **k: F(mt, **{**dict(rot=(0, 0, 0, True), ln='kneel-near', lf='kneel-far'), **k})
    hit = F(t0, lean=(-5, -6), an=band(-40, -70), af=band(60, 30), expr='pain')   # whole body tipped back from the knees   # knocked back, arms flung
    TT = [t0] * 4 + [hit, hit] + T[4:]
    BB = [b0,
          F(b0, ln='shield-near', lf='lying-far', af=band(30, 10), an=band(-60, -90), root=(-1, 0), expr='squint'),  # 1 opens, elbow down
          sit(lean=(-6, -10), an=band(-70, -100), af=post, root=(-8, 0), expr='squint'),                            # 2 up on the posted hand
          sit(lean=(0, 1), an=over, af=post, root=(1, 0), expr='squint'),                                           # 3 sits up, arm over the shoulder
          sit(bob=(8, 8, 8), lean=(8, 2), an=over, af=post, root=(3, 0), expr='squint'),     # 4 IMPACT: hips up, chest bump
          sit(bob=(8, 8, 8), lean=(8, 2), an=over, af=post, expr='squint'),                  # 5 held
          sit(lean=(3, 5), an=band(-120, -150), af=band(-40, -60), root=(3, 0)),                                     # 6 drives over after him
          sit(lean=(4, 6), an=band(-100, -140), af=band(-60, -90), root=(3, 0)),                                     # 7 follows the fall
          ] + B[6:]
    return TT, BB, 4, sw, 'Hip Bump Sweep'
HipBump.star = (8, 32)

SW = [P('swing-far', 30, 40, 40, 40, 50, 37, 'pointDR'),          # flower: far leg swung high (lying frame: +x = sky)
      P('bhook-near', 31, 40, 44, 46, 46, 52, 'pointDR'),          # butterfly: near hook up under his thigh
      P('flat-near', 31, 40, 36, 47, 37, 56, 'pointDL')]

def seat(**k):
    mt = fr(MT); k = dict(dict(ln='sit-near', lf='sit-far', rot=(0, 0, 0, True), bob=(12, 12, 12)), **k); return F(mt, **k)

@row
def Butterfly():
    """Butterfly Sweep: sits up with both feet hooked inside the top's thighs (1), underhooks the near arm with the head
    on his chest (2), falls back to his side pulling him forward (3), lifts the near hook (impact 4): the top's knee and
    hips come off the mat, he dives over the sweeper's head (quarter turns: pitched forward, inverted) and lands on his
    back beyond it; the sweeper sits up facing him and comes up astride, so the pair ends in Mount facing the other way
    (mirrored: the testbed re-faces the pair after the clip)."""
    T, B, sw = tail(); t0, b0 = T[0], B[0]
    dive = F(t0, rot=(90, 2, 2, False), an=band(-30, -60), af=band(-20, -50), expr='pain')   # hips hooked up: pitched over, hands reaching to post
    land = lambda k, **o: F(fr(MB, k), **{**dict(rot=(90, 0, 15, False), flip=True), **o})
    TT = [t0] * 4 + [F(dive, root=(4, 0)), dive,
          F(t0, rot=(180, 0, 2, False), an=band(-170, -175), af=band(-160, -170), root=(10, 0), expr='pain'),  # 6 inverted over his head
          land(0, an=band(-120, -150), af=band(-110, -140), root=(10, 0), expr='pain'),                        # 7 lands on his back, head E
          land(0, an=band(-90, -150), af=band(-80, -140), expr='pain'), land(0), land(0), land(0), land(0), land(1), land(2)]
    up = lambda k, **o: F(fr(MT, k), **{**dict(flip=True), **o})
    BB = [b0,
          seat(lean=(1, 2), an=band(-80, -110), af=band(-70, -100), root=(-6, 0), expr='squint'),              # 1 sits up, hooks in
          seat(lean=(3, 5), an=band(-60, -110), af=band(-80, -110), expr='squint'),                            # 2 underhook, head on his chest
          F(b0, ln='bhook-near', lf='lying-far', an=band(-50, -80), af=band(-40, -70), root=(6, 0), expr='squint'),   # 3 falls back, pulls him in
          F(b0, ln='kick-near', lf='flat-near', an=band(-20, -40), af=band(-14, -30), expr='squint'),            # 4 IMPACT: hook lifts his hips
          F(b0, ln='kick-near', lf='flat-near', an=band(-20, -40), af=band(-14, -30), expr='squint'),            # 5 held
          F(b0, ln='kick-near', lf='swing-far', an=band(-60, -100), af=band(-50, -90), expr='squint'),           # 6 hook throws him over
          F(b0, ln='lying-near', lf='lying-far', an=band(-90, -140), af=band(-80, -130)),                        # 7 he lands beyond the head
          seat(flip=True, lean=(2, 3), an=band(-80, -110), af=band(-70, -100), root=(-12, 0), expr='squint'),  # 8 sits up facing him
          up(0, bob=(8, 8, 8), lean=(2, 4), root=(-8, 0), expr='squint'),                                       # 9 comes up onto the knees
          up(0), up(0), up(0), up(1), up(2)]
    return TT, BB, 4, sw, 'Butterfly Sweep'
Butterfly.mirrored = True; Butterfly.swap = 7; Butterfly.star = (44, 58)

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

G = load(D + 'guard.json')

@row
def Tripod():
    """Tripod Sweep: open guard; the top stands up in the guard to pass (1); the guard player grabs both heels (2), plants
    the near foot on his near hip (3) and hooks the far foot behind his near ankle (4), then pushes the hip foot out while
    the hook holds the ankle (impact 5): the top falls straight back onto his seat and his back; the sweeper sits up
    after him into Mount."""
    T, B, sw = tail(); t0, b0 = T[0], B[0]
    stand = lambda **k: F(fr(G), **{**dict(ln='guard-low-rear', lf='guard-low-lead', an=band(-30, -40), af=band(-34, -44)), **k})
    hit = stand(lean=(-6, -10), an=band(70, 40), af=band(60, 30), expr='pain')      # pushed back at the hip, arms flung behind
    fall = [F(T[4], root=(3, 0)), F(T[5], root=(3, 0))] + T[6:]                         # falls back; slides home onto the Mount spot
    TT = [t0, stand(bob=(5, 5, 6), root=(-6, 0)), stand(), stand(), stand(), hit, hit] + fall   # 1 stands, a step back
    heel = dict(an=band(-10, -20), af=band(-6, -16))                                 # both hands down at his heels
    BB = [b0,
          F(b0, ln='shield-near', lf='cg-far', an=band(-40, -80), af=band(-36, -76), expr='squint'),          # 1 opens the guard as he stands
          F(b0, ln='shield-near', lf='chop-far', root=(-2, 0), expr='squint', **heel),                         # 2 grabs both heels
          F(b0, ln='foot-near', lf='chop-far', expr='squint', **heel),                                         # 3 near foot on his hip
          F(b0, ln='foot-near', lf='chop-far', expr='squint', **heel),                                         # 4 far foot hooks behind his ankle
          F(b0, ln='push-near', lf='chop-far', expr='squint', **heel),                                         # 5 IMPACT: hip foot pushes, the hook holds
          F(b0, ln='push-near', lf='chop-far', expr='squint', **heel)] + B[5:]
    return TT, BB, 5, sw + [P('foot-near', 31, 40, 42, 47, 49, 53, 'pointDR'), P('push-near', 31, 40, 45, 46, 51, 55, 'pointDR')], 'Tripod Sweep'
Tripod.star = (6, 40)

OMS, OMH = load(D + 'subOmoplata.json'), load(D + 'subOmoplataHit.json')

@row
def OmoplataSweep():
    """Omoplata Sweep: the approved Omoplata entry (frames 0-6: wrist pinned, hip escape, the leg over his shoulder drives
    him chest-down, she sits up beside his hips facing his head); IMPACT 7: she leans toward his head and drives the
    trapped shoulder, he cannot post and rolls forward over it (inverted, legs over), a quarter turn onto his back with
    his head the other way; she turns and slides over onto his hips into Mount."""
    T, B, sw = tail()
    om = lambda k, **o: F(fr(OMS, k), **{**dict(flip=k >= 5), **o})
    oh = lambda k, **o: F(fr(OMH, k), **o)
    TT = [oh(k, root=tuple(OMH['rootMotion']['E'][k])) for k in range(7)] + [
          oh(7, root=tuple(OMH['rootMotion']['E'][7])), oh(7),                                                        # 7 IMPACT + held
          F(T[0], rot=(180, 0, 2, False), an=band(-170, -175), af=band(-160, -170), root=(20, 0), expr='pain'),        # 9 rolls over the shoulder, inverted (net root 0: lands on the Mount spot)
          F(T[5], root=(-18, 0)), F(T[6])] + T[8:]                                                          # 10 quarter turn onto his back, 11 lands
    BB = [om(k, root=tuple(OMS['rootMotion']['W'][k])) for k in range(7)] + [
          om(7, root=tuple(OMS['rootMotion']['W'][7])), om(7), om(8),                                                 # 7 IMPACT drive + held, 9 follows the roll
          seat(lean=(-1, 2), an=band(-60, -90), af=band(-54, -84), root=(4, 0), expr='squint')] + B[7:]                # 10 turns and sits up onto his hips
    return TT, BB, 7, sw, 'Omoplata Sweep'
OmoplataSweep.swap = 10; OmoplataSweep.star = (40, 36)
OmoplataSweep.pairx = {'bottomOverUntil': 5, 'bottomLegsOverFrom': 5, 'bottomLegsOverRow': 47, 'bottomLegsOverUntil': 10, 'bottomOverAgainFrom': 10}
OmoplataSweep.poses = (OMH, OMS)

BCT, BCB = load(D + 'backControlTop.json'), load(D + 'backControlBottom.json')

@row
def Berimbolo():
    """Berimbolo: open guard, De la Riva hook on his near leg (1), grips his belt (2), inverts onto the shoulders under
    him (3); the hook kicks his knee out and the belt pulls him over (impact 4): he falls onto his seat facing the same
    way; she rolls under him (6) and comes out behind him (7) with the hooks in: Back Control (the sheet's Guard Sweep
    lands Mount; Back Control is the coordinator's v1 call). The pair ends with the taker behind him on his other side,
    so the testbed swaps their cells."""
    T, B, sw = tail(); t0, b0 = T[0], B[0]
    seat_ = lambda k, **o: F(fr(BCB, k), **o)                       # the receiver seated, facing E (unflipped in his E row)
    back = lambda k, **o: F(fr(BCT, k), **{**dict(flip=True), **o})  # the taker behind him, facing E (flipped in her W row)
    TT = [t0] * 4 + [F(t0, lean=(-3, -6), an=band(-40, -70), af=band(30, 10), expr='pain'),           # 4 IMPACT: knee kicked out, pulled over
                     F(t0, lean=(-3, -6), an=band(-40, -70), af=band(30, 10), expr='pain'),           # 5 held
                     seat_(0, bob=(4, 4, 4), root=(8, 0), expr='pain'), seat_(0, root=(5, 0), expr='pain'),   # 6 pulled forward onto his seat, 7 sits (net +13: the pair keeps its midpoint)
                     seat_(1), seat_(2), seat_(3), seat_(0), seat_(1), seat_(2), seat_(3)]
    inv = lambda **o: F(b0, **{**dict(rot=(180, 0, 6, False), ln='bhook-near', lf='lying-far'), **o})
    BB = [b0,
          F(b0, ln='bhook-near', lf='cg-far', an=band(-40, -80), af=band(-36, -76), expr='squint'),     # 1 De la Riva hook on his near leg
          F(b0, ln='bhook-near', lf='cg-far', an=band(-100, -130), af=band(-90, -120), expr='squint'),  # 2 grips his belt
          inv(an=band(-120, -150), af=band(-110, -140), root=(2, 0), expr='squint'),                    # 3 inverts onto the shoulders
          inv(ln='kick-near', an=band(-120, -150), af=band(-110, -140), expr='squint'),                 # 4 IMPACT: hook kicks the knee out
          inv(ln='kick-near', an=band(-120, -150), af=band(-110, -140), expr='squint'),                 # 5 held
          F(b0, rot=(90, 0, 10, False), ln='lying-near', lf='lying-far', an=band(-60, -90), af=band(-50, -80), root=(6, 0)),   # 6 rolls under him
          back(0, root=(5, 0), expr='squint'), back(1), back(2), back(3), back(0), back(1), back(2), back(3)]   # 7 behind him, hooks in
    return TT, BB, 4, sw, 'Berimbolo'
Berimbolo.mirrored = True; Berimbolo.swap = 6; Berimbolo.star = (8, 30); Berimbolo.poses = (BCB, BCT)

def run(name):
    T, B, IMPACT, sw, label = ROWS[name]()
    sw = sw + SW
    while len(B) < len(T): B.insert(IMPACT + 2, copy.deepcopy(B[IMPACT + 2]))
    if not getattr(ROWS[name], 'mirrored', False):
        tot = sum(b['root'][0] for b in B); B[-4] = F(B[-4], root=(B[-4]['root'][0] + 9 - tot, 0))   # end on the Mount spot (scissor net 9 px)
    n = len(T); assert n == len(B), (n, len(B))
    # elbow check: a band's forearm may only fold toward the front of the arm (elbow angle <= shoulder angle in band
    # degrees); a larger elbow angle bends the elbow backwards
    for who, L in (('top', T), ('sweeper', B)):
        for k, f in enumerate(L):
            for side in ('an', 'af'):
                a = f[side]
                if isinstance(a, dict) and a.get('construction') == 'band' and a['elbow']['angle'] > a['angle']:
                    print(f'ELBOW {name} {who} frame {k} {side}: band({a["angle"]}, {a["elbow"]["angle"]}) bends backwards', file=sys.stderr)
    e = [{'frame': i, 'type': 'startup' if i < IMPACT else 'active' if i == IMPACT else 'recovery'} for i in range(n)]
    e[IMPACT].update({'move': label, 'damage': 'none', 'effect': 'sweep: the guard player ends Mounting (top), the swept fighter Mounted (bottom)', 'impactHold': 2})
    ev = {'rule': f'per-frame gameplay data per facing; frame {IMPACT} is the impact, held on frame {IMPACT + 1}', 'E': e, 'W': copy.deepcopy(e)}
    swap = getattr(ROWS[name], 'swap', IMPACT + 3)
    lay = ['guardBottom far-arm', 'guardTop far-arm, body, clothing, hair, eyes', 'guardBottom body, clothing, hair, eyes', 'guardTop arms', 'guardBottom arms']
    lay2 = ['swept (now bottom) far-arm, body, clothing, hair, eyes', 'sweeper (now top) far-arm, body, clothing, hair, eyes', 'swept arms', 'sweeper arms']
    pair = {'rule': f'paired Guard sweep ({label}): the guard player (W) sweeps the fighter in the guard (E); from frame {swap} the roles swap and the pair ends in Mount with the sweeper on top',
            'partnerDx': 12, 'layering': lay, 'mountLayering': {'fromFrame': 0, 'order': lay, 'bottomOver': True, 'topSwapFrom': swap, 'orderFromSwap': lay2}}
    pair['mountLayering'].update(getattr(ROWS[name], 'pairx', {}))
    BT = withx(GT); BT['legs']['poses'] += poses(MB, 'lying-near', 'lying-far') + poses(G, 'guard-low-lead', 'guard-low-rear') + [P('lifted-near', 33, 50, 42, 47, 36, 55, 'levelL')]
    BB = withx(GB); BB['legs']['poses'] += poses(MT, 'kneel-near', 'kneel-far') + sw
    for base, src in zip((BT, BB), getattr(ROWS[name], 'poses', ())):
        have = {q['name'] for q in base['legs']['poses']}; base['legs']['poses'] += [copy.deepcopy(q) for q in src['legs']['poses'] if q['name'] not in have]
    st, hit = 'guard' + name, 'guard' + name + 'Hit'
    # fx follow the top's own frames: star on the impact + hold, speed lines while he turns, dust on the frame he lands
    fall = next((k for k in range(IMPACT + 1, n) if T[k]['rot'][0] != T[IMPACT]['rot'][0]), getattr(ROWS[name], 'fall', IMPACT + 2))
    land = next((k for k in range(fall, n - 1) if T[k]['rot'] == T[k + 1]['rot']), fall)
    star = list(getattr(ROWS[name], 'star', (46, 16)))
    fxB = {IMPACT: [('strain', [6, 40])], IMPACT + 1: [('strain', [6, 40])]}
    fxT = {IMPACT: [('hitStar', star)], IMPACT + 1: [('hitStar', star)], fall - 1: [('lines', [16, 34])], land: [('dustBig', [28, 62]), ('puff', [50, 62])]}
    if land - fall > 1: fxT[fall] = [('lines', [16, 34])]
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
    # hair falls follow with no lag on frames after a body turn (a lying frame's bob would leave them detached)
    for sp, L in ((t, T), (b, B)):
        nl = [k for k in range(1, n) if any(L[k]['rot'][0] != L[j]['rot'][0] for j in (k - 1, max(0, k - 2)))]
        sp.setdefault('overlays', {})['noLagFrames'] = nl
        flips(sp, L)
    save(t, D + hit + '.json'); save(b, D + st + '.json')
    print(hit, st, n)

if __name__ == '__main__':
    run(sys.argv[1])
