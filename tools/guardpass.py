"""Guard Pass: Guard top -> Side Control top (move list 2026-11-26; thread "Animate new grappling escapes and transitions (part 2)").
CANDIDATE v2, E/W (Christopher 2026-11-29: v1 needed more animation; Side Control read as a closed guard). The fighter in the
guard (E, guardTop) postures up to burst the ankle lock open (impact), stands, throws the legs aside flat, steps around to the
far side, drops the knees beside the ribs and settles chest-down across the chest (sideControlTop); the guard player (W,
guardBottom) ends with its legs flat and clear (Side Control v5 option, pending Christopher's choice).
Rules: the guard player holds the plain guardBottom idle until the impact frame; impact frame held (impactHold 2), no smear, impact fx.
usage: python3 -I guardpass.py ['{json overrides}']   (writes specs into the playtest repo; render with tools/character-posed.mjs)"""
import copy, sys, json
sys.path.insert(0, '/mnt/project-files/hex-sprites/tools')
sys.path.insert(0, '/home/claude/astro-fighters-playtest/tools')
from gen import build, save, load
from guardmoves import fr, F, band, P, poses, withx, fxrec, D, GT, GB, MT, MB
CAND = 'E/W candidate v2 2026-11-29 ({}), awaiting user approval; S/N to author'
SCT, SCB = load(D + 'sideControlTop.json'), load(D + 'sideControlBottom.json')
G = load(D + 'guard.json')
IMPACT = 2


def frames(V):
    g = lambda k, d: tuple(V.get(k, d))
    t, b = [fr(GT, k) for k in range(4)], [fr(GB, k) for k in range(4)]
    st, sb = [fr(SCT, k) for k in range(4)], [fr(SCB, k) for k in range(4)]
    s0 = fr(G)
    for x in sb: x['ln'], x['lf'] = 'lying-near', 'lying-far'      # Side Control v5 option: the bottom's legs lie flat, clear of the top
    t0, b0 = t[0], b[0]
    stand = lambda **k: F(s0, ln='guard-low-rear', lf='guard-low-lead', **k)
    T = [t0,
         F(t0, bob=g('b1', (10, 10, 11)), lean=g('l1', (0, 2)), an=band(*g('a1', (-14, -10))), af=band(*g('f1', (-18, -14)))),                  # 1 hands post on the hips
         F(t0, bob=g('b2', (9, 9, 10)), lean=g('l2', (-2, -4)), an=band(*g('a2', (-25, -20))), af=band(*g('f2', (-28, -24))), root=(g('r2', (-2, 0))), expr='squint'),  # 2 IMPACT: postures up, hips back, the guard bursts open
         F(t0, bob=g('b2', (9, 9, 10)), lean=g('l2', (-2, -4)), an=band(*g('a2', (-25, -20))), af=band(*g('f2', (-28, -24))), expr='squint'),   # 3 held
         stand(bob=g('b4', (5, 5, 6)), lean=g('l4', (2, 6)), an=band(*g('a4', (-20, -10))), af=band(*g('f4', (-24, -14))), root=g('r4', (-2, 0)), expr='squint'),   # 4 stands up in the open guard, grips both knees
         stand(bob=g('b5', (6, 6, 7)), lean=g('l5', (-1, -2)), an=band(*g('a5', (35, 25))), af=band(*g('f5', (30, 20))), expr='squint'),            # 5 throws the legs aside and down
         stand(bob=g('b6', (7, 7, 8)), lean=g('l6', (2, 6)), an=band(*g('a6', (-40, -50))), af=band(*g('f6', (-36, -46))), root=g('r6', (8, 0)), expr='squint'),     # 6 steps around past the legs (now on the far side)
         F(t0, bob=g('b7', (11, 11, 12)), lean=g('l7', (3, 9)), an=band(*g('a7', (-70, -90))), af=band(*g('f7', (-62, -84))), root=g('r7', (6, 0)), expr='squint'),  # 7 drops the knees beside the ribs
         F(st[0], root=g('r8', (4, 0))),                                                                         # 8 chest-down across the chest (a quarter turn)
         st[1], st[2], st[3], st[0], st[1], st[2], st[3]]
    B = [b0, b[1],
         F(b0, ln='scb-near', lf='scb-far', an=band(*g('ba', (-60, -100))), af=band(*g('bf', (-50, -90))), expr='pain'),   # 2 IMPACT: ankles ripped apart, the legs fall open to bent knees
         F(b0, ln='scb-near', lf='scb-far', an=band(*g('ba', (-60, -100))), af=band(*g('bf', (-50, -90))), expr='pain'),   # 3 held
         F(b0, ln='scb-near', lf='scb-far', an=band(-60, -110), af=band(-50, -96), expr='squint'),                          # 4 knees up, hands reach for the passer
         F(b0, ln='lying-near', lf='lying-far', an=band(-90, -140), af=band(-80, -130), expr='pain'),                      # 5 legs thrown aside, flat
         F(b0, ln='lying-near', lf='lying-far', an=band(-72, -150), af=band(-48, -100), expr='squint'),                    # 6 frames against the passer
         F(b0, ln='lying-near', lf='lying-far', an=band(-72, -155), af=band(-46, -100), expr='squint'),
         sb[0], sb[1], sb[2], sb[3], sb[0], sb[1], sb[2], sb[3]]
    return T, B

def run(V=None):
    V = V or {}
    T, B = frames(V)
    n = len(T); assert n == len(B)
    e = [{'frame': i, 'type': 'startup' if i < IMPACT else 'active' if i == IMPACT else 'recovery'} for i in range(n)]
    e[IMPACT].update({'move': 'Guard Pass', 'damage': 'none', 'effect': 'pass: Guard -> Side Control (the passer ends Side Control top, the guard player Side Control bottom)', 'impactHold': 2})
    ev = {'rule': 'per-frame gameplay data per facing; frame 2 is the impact (the ankle lock bursts open), held on frame 3', 'E': e, 'W': copy.deepcopy(e)}
    lay = ['guardBottom far-arm', 'guardTop far-arm, body, clothing, hair, eyes', 'guardBottom body, clothing, hair, eyes', 'guardTop arms', 'guardBottom arms']
    side = SCT['pair']['layering']
    pair = {'rule': 'paired Guard pass: the fighter in the guard (E) passes the guard player\'s legs (W); the passer stands, throws the legs aside and steps around to the far side (drawn behind from frame 6); its root motion carries it 14 px forward, so the pivots end 2 px past each other (Side Control v5 option: top across the chest)',
            'partnerDx': 12, 'layering': lay,
            'mountLayering': {'fromFrame': 0, 'order': lay, 'bottomOver': True, 'untilFrame': 5, 'orderAfter': side, 'topBehindFrom': 6}}
    BT = withx(GT); BT['legs']['poses'] += poses(SCT, 'sc-near', 'sc-far') + poses(G, 'guard-low-lead', 'guard-low-rear')
    BB = withx(GB); BB['legs']['poses'] += poses(SCB, 'scb-near', 'scb-far') + poses(MB, 'lying-near', 'lying-far')
    for s in (BT, BB):
        seen = set(); s['legs']['poses'] = [p for p in s['legs']['poses'] if not (p['name'] in seen or seen.add(p['name']))]
    fxB = {IMPACT: [('hitStar', V.get('fxB', [30, 49]))], IMPACT + 1: [('hitStar', V.get('fxB', [30, 49]))], 5: [('puff', V.get('fxP', [50, 60]))]}
    rot = 'quarter turns only: kneeling to frame 3, standing 4-6, kneeling 7, a quarter turn chest-down (90, as sideControlTop) from frame 8'
    t = build(BT, 'guardPass', T, status=CAND.format('Guard Pass: Guard top -> Side Control top'),
              intent='Guard Pass from the top of the Guard: posts both hands on the guard player\'s hips, postures up and drives the hips back so the ankle lock bursts open on the impact frame 2 (held on 3), then drives forward over the opened legs and drops chest-down across the guard player into the sideControlTop idle.',
              pair=dict(pair, partner='guardPassHit', top='self'),
              clips={'rule': 'plays from guardTop; the guard player plays guardPassHit on the same frames; ends in Side Control (next: sideControlTop)', 'guardPass': {'frames': list(range(n)), 'fps': 10, 'next': 'sideControlTop'}},
              events=ev, rmRule='per-frame step (screen px): hips back on the burst, then forward over the legs: net +8, so the pivots end 4 px apart as in Side Control', rotRule=rot, fx=None,
              extra={'bodyRotationNote': 'frame 8 onward copies sideControlTop exactly'})
    b = build(BB, 'guardPassHit', B, status=CAND.format('guard passed: Guard bottom -> Side Control bottom'),
              intent='The guard player, passed: holds the approved guardBottom idle until the impact frame 2, when the ankle lock is torn open and both legs fall open to bent knees (held on 3); the knees come back up and the arms frame as the passer drops across, settling into the sideControlBottom idle.',
              pair=dict(pair, partner='guardPass', top='partner'),
              clips={'rule': 'plays on the guard player when the top fighter plays guardPass; ends in Side Control (next: sideControlBottom)', 'guardPassHit': {'frames': list(range(n)), 'fps': 10, 'next': 'sideControlBottom'}},
              events=None, rmRule='in place', rotRule='quarter turns only: flat on the back (270) throughout',
              fx=fxrec(fxB, 'impact star where the ankle lock bursts open on the impact frame and the held frame; dust as the passer lands across'))
    save(t, D + 'guardPass.json'); save(b, D + 'guardPassHit.json')
    return ['guardPass', 'guardPassHit']

if __name__ == '__main__':
    print(' '.join(run(json.loads(sys.argv[1]) if len(sys.argv) > 1 else None)))
