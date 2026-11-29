"""Grappling batch 3 (Christopher 2026-11-29 "lets build all E/W for now"; readings posted in thread "Animate new grappling
escapes and transitions (part 2)"). CANDIDATES v1, E/W, no fx on transitions (ruling 2026-11-29).
  sideControlScrambleOut  Wrestler, Side Control bottom -> Free (two steps): turns to the knees under the top fighter, sprawls
                        the hips back on the impact, stands; the top fighter is thrown off and gets up.
  sideControlReversal   Wrestler, Side Control bottom -> Side Control top: underhook, bridge and roll; the pair ends in Side
                        Control with the roles swapped (no root motion: the pivots already sit 4 px apart).
  clinchDisengage       everyone, Clinch held -> Free: both hands frame on the chest and shove off; both settle in the guard.
  clinchDuckUnder       Clinch held -> Back Clinch hold: drops the level, ducks under the collar-tie arm, comes up behind
                        with a body lock; the holder is turned away (faceFlip) into backClinchHeld.
  feintJab              standing, solo: the lead shoulder dips and the jab half-extends, then snaps back to the guard.
Rules: the target holds its plain idle until the impact frame; impact frame held (impactHold 2), no smear.
usage: python3 -I moves3.py"""
import copy, sys
sys.path.insert(0, '/mnt/project-files/hex-sprites/tools')
sys.path.insert(0, '/home/claude/astro-fighters-playtest/tools')
from gen import build, save, load
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
from approvals import stamp
from guardmoves import fr, F, band, poses, withx, D, GT, GB, MT, MB
CAND = 'E/W candidate v1 2026-11-29 ({}), awaiting user approval; S/N to author'
L = lambda n: load(D + n + '.json')
SCT, SCB, G, CH, CD, BH, BD = L('sideControlTop'), L('sideControlBottom'), L('guard'), L('clinchHold'), L('clinchHeld'), L('backClinchHold'), L('backClinchHeld')
GSS, GMO, MHE = L('guardScissorSweep'), L('guardMuscleOut'), L('mountHipEscape')
IMPACT = 3
ALLP = (poses(SCT, 'sc-near', 'sc-far') + poses(SCB, 'scb-near', 'scb-far') + poses(MT, 'kneel-near', 'kneel-far') + poses(MB, 'lying-near', 'lying-far')
        + poses(G, 'guard-low-lead', 'guard-low-rear', 'stance-lead', 'stance-rear') + poses(GSS, 'sit-near', 'sit-far') + poses(GMO, 'hip-near', 'hip-far')
        + poses(MHE, 'bridge-near', 'bridge-far'))
def rng(spec, n=4): return [fr(spec, k % 4) for k in range(n)]
def base(spec):
    s = withx(spec); s['legs']['poses'] += copy.deepcopy(ALLP)
    seen = set(); s['legs']['poses'] = [p for p in s['legs']['poses'] if not (p['name'] in seen or seen.add(p['name']))]
    return s
stand = lambda s, **k: F(s, ln='guard-low-rear', lf='guard-low-lead', **k)
UP = (0, 0, 0, True)

def sprawl():
    st, sb, g = rng(SCT), rng(SCB), rng(G)
    B = [sb[0],
         F(sb[0], ln='bridge-near', lf='bridge-far', an=band(-60, -100), af=band(-50, -80), expr='squint'),           # 1 frames on the hip, bridges
         F(sb[0], ln='hip-near', lf='hip-far', an=band(-70, -90), af=band(-60, -80), expr='squint'),                  # 2 shrimps the hips out
         F(fr(MT), rot=UP, bob=(16, 16, 17), lean=(5, 12), an=band(-10, -20), af=band(-14, -24), root=(-2, 0), expr='squint'),  # 3 turns to the knees under him (quarter turn)
         stand(g[0], bob=(10, 10, 11), lean=(5, 12), an=band(-50, -60), af=band(-46, -56), root=(-6, 0), expr='squint'),  # 4 IMPACT: drives up, sprawls the hips back, shoves him off
         stand(g[0], bob=(10, 10, 11), lean=(5, 12), an=band(-50, -60), af=band(-46, -56), expr='squint'),
         stand(g[0], bob=(6, 6, 7), lean=(3, 8), an=band(-60, -80), af=band(-56, -76), root=(-6, 0), expr='squint'),     # 6 backs off, still low
         stand(g[0], bob=(4, 4, 5), lean=(1, 3), root=(-5, 0)),                                                          # 7 rises into the guard
         g[0], g[1], g[2], g[0], g[1], g[2], g[0], g[1]]
    T = [st[0], st[1], st[2], st[3],
         F(fr(MT), rot=UP, ln='sit-near', lf='sit-far', bob=(14, 14, 15), lean=(-3, -7), an=band(30, 20), af=band(25, 15), root=(-6, 0), expr='pain'),  # 4 IMPACT: shoved off onto the seat
         F(fr(MT), rot=UP, ln='sit-near', lf='sit-far', bob=(14, 14, 15), lean=(-3, -7), an=band(30, 20), af=band(25, 15), expr='pain'),
         F(fr(MT), rot=UP, ln='kneel-near', lf='sit-far', bob=(12, 12, 12), lean=(0, -3), an=band(25, 15), af=band(-50, -90), root=(-4, 0), expr='squint'),  # 6 posts, technical stand-up
         stand(g[0], bob=(7, 7, 7), lean=(2, 5), an=band(-60, -100), af=band(-70, -110), root=(-3, 0)),                # 7 half up
         stand(g[0], bob=(4, 4, 4), root=(-1, 0)),
         g[0], g[1], g[2], g[0], g[1], g[2], g[0]]
    return T, B, 'side:0-3,sep:4-'

def reversal():
    """v4: two chained clips (16-frame cap): sideControlReversal (bridge, roll, rise, pin) -> sideControlReversalSettle (lower, chest-down)."""
    st, sb = rng(SCT), rng(SCB)
    br = dict(ln='bridge-near', lf='bridge-far', expr='squint')
    hp = dict(ln='hip-near', lf='hip-far', expr='squint')
    kt = lambda b_, l_, a_, f_, spec=MT: F(fr(spec), rot=UP, bob=b_, lean=l_, an=band(*a_), af=band(*f_), expr='squint')
    B = [sb[0],
         F(sb[0], an=band(-90, -150), af=band(-60, -90), expr='squint'),                 # 1 underhook slides in
         F(sb[0], an=band(-100, -160), af=band(-50, -80), **br),                          # 2 feet planted
         F(sb[0], an=band(-130, -175), af=band(-30, -50), **br),                          # 3 IMPACT: bridge peak, the underhook heaves him over
         F(sb[0], an=band(-130, -175), af=band(-30, -50), **br),
         F(sb[0], an=band(-150, -175), af=band(-20, -40), **br),                          # 5 drives him over
         F(sb[0], an=band(-150, -175), af=band(-20, -40), **hp),                          # 6 hips swing under
         F(sb[0], an=band(-160, -178), af=band(-10, -30), **hp),                          # 7 turning onto the side
         kt((18, 18, 19), (5, 12), (-10, -20), (-14, -24)),                               # 8 knees under, low (quarter turn)
         kt((17, 17, 18), (5, 12), (-14, -24), (-18, -28)),
         kt((16, 16, 17), (5, 11), (-18, -30), (-22, -34)),                               # 10 rising
         kt((15, 15, 16), (4, 10), (-24, -40), (-24, -40)),
         kt((14, 14, 15), (4, 10), (-30, -50), (-26, -46), GT),                           # 12 over him, hands on the chest
         kt((14, 14, 15), (4, 10), (-40, -60), (-34, -54), GT),
         kt((13, 13, 14), (3, 8), (-50, -70), (-40, -60), GT),                            # 14 pins
         kt((13, 13, 14), (3, 8), (-55, -75), (-45, -65), GT)]
    T = [st[0], st[1], st[2],
         F(st[0], an=band(-60, -120), expr='pain'),                                       # 3 IMPACT: heaved up off the chest
         F(st[0], an=band(-60, -120), expr='pain'),
         F(st[0], an=band(-120, -160), af=band(-110, -150), expr='pain'),                 # 5 arms fly out, losing the base
         F(st[0], an=band(-140, -170), af=band(-130, -165), expr='pain'),
         F(fr(GT), rot=UP, ln='sit-near', lf='sit-far', bob=(13, 13, 13), lean=(-3, -8), an=band(-130, -160), af=band(-120, -150), expr='pain'),  # 7 tipped onto the seat
         F(fr(GT), rot=UP, ln='sit-near', lf='sit-far', bob=(14, 14, 14), lean=(-4, -10), an=band(-135, -162), af=band(-125, -155), expr='pain'),
         F(fr(GT), rot=UP, ln='sit-near', lf='sit-far', bob=(15, 15, 15), lean=(-5, -12), an=band(-140, -165), af=band(-130, -160), expr='pain'),  # 9 falling back
         F(sb[0], an=band(-160, -175), af=band(-150, -172), expr='pain'),                 # 10 lands flat (quarter turn)
         F(sb[0], an=band(-150, -170), af=band(-140, -165), expr='pain'),
         F(sb[0], an=band(-130, -162), af=band(-120, -158), expr='pain'),                 # 12 arms come down
         F(sb[0], an=band(-115, -155), af=band(-105, -150), expr='pain'),
         F(sb[0], an=band(-100, -148), af=band(-90, -142), expr='pain'),
         F(sb[0], an=band(-95, -145), af=band(-85, -138), expr='squint')]
    return T, B, 'side:0-9,sideswap:10-'

def reversal_settle():
    st, sb = rng(SCT), rng(SCB)
    kt = lambda b_, l_, a_, f_: F(fr(GT), rot=UP, bob=b_, lean=l_, an=band(*a_), af=band(*f_), expr='squint')
    B = [kt((14, 14, 15), (4, 10), (-58, -78), (-48, -68)),                               # 0 lowers the chest
         kt((15, 15, 16), (5, 12), (-60, -80), (-50, -70)),
         kt((16, 16, 17), (5, 12), (-64, -84), (-54, -74)),
         F(st[0], expr='squint'),                                                         # 3 chest-down across (quarter turn)
         st[1], st[2], st[3], st[0], st[1], st[2], st[3]]
    T = [F(sb[0], an=band(-90, -143), af=band(-80, -136), expr='squint'),
         F(sb[0], an=band(-85, -141), af=band(-75, -134), expr='squint'),
         F(sb[0], an=band(-80, -140), af=band(-70, -130), expr='squint'),
         sb[0], sb[1], sb[2], sb[3], sb[0], sb[1], sb[2], sb[3]]
    return T, B, 'sideswap:0-'

def disengage():
    ch, cd, g = rng(CH), rng(CD), rng(G)
    B = [cd[0],
         F(cd[0], an=band(-70, -90), af=band(-66, -86), expr='squint'),                                              # 1 both hands frame on the chest
         F(cd[0], bob=(4, 4, 5), lean=(1, 3), an=band(-76, -110), af=band(-72, -104), expr='squint'),                 # 2 elbows load
         F(cd[0], bob=(2, 2, 2), lean=(-1, -1), an=band(-88, -90), af=band(-86, -88), root=(-3, 0), expr='squint'),  # 3 IMPACT: shoves off
         F(cd[0], bob=(2, 2, 2), lean=(-1, -1), an=band(-88, -90), af=band(-86, -88), expr='squint'),
         stand(g[0], bob=(3, 3, 3), root=(-3, 0)), g[1], g[2], g[0], g[1], g[2], g[0], g[1], g[2]]
    T = [ch[0], ch[1], ch[2],
         F(ch[0], lean=(-2, -4), an=band(-60, -150), af=band(-70, -150), root=(-3, 0), expr='pain'),                # 3 IMPACT: the tie is broken, knocked back
         F(ch[0], lean=(-2, -4), an=band(-60, -150), af=band(-70, -150), expr='pain'),
         stand(g[0], bob=(3, 3, 3), root=(-1, 0)), g[1], g[2], g[0], g[1], g[2], g[0], g[1], g[2]]
    return T, B, 'clinch:0-4,sep:5-'

def duck_under():
    ch, cd, bh, bd = rng(CH), rng(CD), rng(BH), rng(BD)
    B = [cd[0],
         F(cd[0], bob=(8, 8, 9), lean=(3, 7), an=band(-120, -160), af=band(-60, -90), expr='squint'),                # 1 drops the level, near arm lifts the elbow
         F(cd[0], bob=(12, 12, 13), lean=(4, 10), an=band(-130, -170), af=band(-40, -70), root=(6, 0), expr='squint'),  # 2 ducks under the arm
         F(bh[0], root=(9, 0), expr='squint'),                                                                        # 3 IMPACT: comes up behind, body lock
         F(bh[0], expr='squint'),
         bh[1], bh[2], bh[3], bh[0], bh[1], bh[2], bh[3], bh[0], bh[1]]
    T = [ch[0], ch[1], ch[2],
         F(bd[0], an=band(-60, -120), af=band(-70, -130), expr='pain'),                                              # 3 IMPACT: arm swept, turned away
         F(bd[0], an=band(-60, -120), af=band(-70, -130), expr='pain'),
         F(bd[0], an=band(-30, -80), af=band(-36, -86)),
         bd[1], bd[2], bd[3], bd[0], bd[1], bd[2], bd[3], bd[0]]
    flipT = [False] * 3 + [True] * 11
    return T, B, 'clinch:0-2,bcswap:3-', flipT

def feint():
    g = rng(G)
    return [g[0],
            F(g[0], bob=(2, 2, 2), lean=(1, 3), af=band(-70, 230), expr='squint'),                     # 1 lead shoulder dips
            F(g[0], bob=(2, 2, 2), lean=(2, 4), af=band(-85, -60), root=(1, 0), expr='squint'),        # 2 the jab half-extends (the feint)
            F(g[0], bob=(2, 2, 2), lean=(2, 4), af=band(-85, -60), expr='squint'),                     # 3 held
            F(g[0], bob=(1, 1, 1), lean=(0, 2), af=band(-60, 228), root=(-1, 0)),                      # 4 snaps back
            g[1], g[2], g[3]]

MOVES = [
    ('sideControlScrambleOut', sprawl, 'Scramble Out', 'Wrestler', ('sideControlBottom', 'guard'), ('sideControlTop', 'guard'), 4,
     'Scramble Out from the bottom of Side Control (Wrestler, two steps back = Free; renamed from Sprawl Out 2026-11-29, the name Sprawl is kept for a true takedown-defence sprawl) v2: frames and bridges, shrimps the hips out, turns to the knees under the top fighter, then on the impact frame 4 drives up, sprawls the hips back and shoves him off (held on 5), backs off and rises into the guard.',
     'The top fighter, scrambled out from under: holds the sideControlTop idle until the impact frame 4, is shoved off onto the seat (held), posts a hand, does a technical stand-up and settles in the guard.'),
    ('sideControlReversal', reversal, 'Reversal', 'Wrestler', ('sideControlBottom', 'sideControlReversalSettle'), ('sideControlTop', 'sideControlReversalSettleHit'), 4,
     'Wrestler Reversal from the bottom of Side Control v4 (clip 1 of 2, chains into sideControlReversalSettle): underhooks and bridges into the top fighter, heaves him over at the bridge peak on the impact frame 3 (held on 4), swings the hips under, rolls through onto the knees low, rises, comes up over him and drops chest-down across: the roles are swapped and the pair stays in Side Control.',
     'The top fighter, reversed: holds the sideControlTop idle until the impact frame 3, is heaved up off the chest (held), tips onto the seat, lands flat on the back and settles in the sideControlBottom idle.'),
    ('clinchDisengage', disengage, 'Disengage', 'everyone', ('clinchHeld', 'guard'), ('clinchHold', 'guard'), 27,
     'Disengage from the Clinch (held side, one step back = Free): frames both hands on the holder\'s chest, loads the elbows and on the impact frame 3 shoves off (held on 4), stepping back into the guard.',
     'The holder, shoved off: holds the clinchHold idle until the impact frame 3, the collar tie is broken and he is knocked back (held), settling in the guard.'),
    ('clinchDuckUnder', duck_under, 'Duck Under', 'everyone', ('clinchHeld', 'backClinchHold'), ('clinchHold', 'backClinchHeld'), 27,
     'Duck Under from the held side of the Clinch: drops the level and lifts the collar-tie elbow, ducks under it and on the impact frame 3 comes up behind the holder with a body lock (held on 4), settling in the backClinchHold idle.',
     'The holder, ducked under: holds the clinchHold idle until the impact frame 3, the arm is swept and he is turned away (held), settling in the backClinchHeld idle.'),
]

IMP = {'sideControlScrambleOut': 4}

def run():
    out = []
    for name, fn, move, who, (a0, a1), (h0, h1), pdx, intent, hit in MOVES:
        r = fn(); T, B, lay = r[:3]; flipT = r[3] if len(r) > 3 else None
        n = len(T); assert n == len(B) <= 16 and (not flipT or len(flipT) == n), (name, len(T), len(B)); I = IMP.get(name, IMPACT)
        e = [{'frame': i, 'type': 'startup' if i < I else 'active' if i == I else 'recovery'} for i in range(n)]
        e[I].update({'move': move, 'damage': 'none', 'effect': '%s -> %s (%s)' % (a0, a1, who), 'impactHold': 2})
        ev = {'rule': 'per-frame gameplay data per facing; frame %d is the impact, held on frame %d' % (I, I + 1), 'E': e, 'W': copy.deepcopy(e)}
        pair = {'rule': 'paired transition; the actor is the W fighter; preview layering by frame: ' + lay, 'partnerDx': pdx, 'transitionLayering': lay}
        for st, frames, start, end, flip, text in ((name, B, a0, a1, None, intent), (name + 'Hit', T, h0, h1, flipT, hit)):
            extra = {'faceFlip': flip} if flip else None
            s = build(base(L(start)), st, frames, status=CAND.format('%s%s: %s -> %s' % (move, '' if st == name else ', partner side', start, end)), intent=text,
                      pair=dict(pair, partner=name + 'Hit' if st == name else name, top='partner' if st == name else 'self'),
                      clips={'rule': 'plays from %s; ends %s' % (start, end), st: {'frames': list(range(n)), 'fps': 10, 'next': end}},
                      events=ev if st == name else None, rmRule='per-frame step (screen px)', rotRule='quarter turns only', fx=None, extra=extra)
            if not flip: s.pop('faceFlip', None)
            save(stamp(s), D + st + '.json'); out.append(st)
    T, B, lay = reversal_settle(); n = len(T)
    pair = {'rule': 'paired transition, second clip of the Reversal; the actor is the W fighter; preview layering by frame: ' + lay, 'partnerDx': 4, 'transitionLayering': lay}
    for st, frames, start, end, text in (('sideControlReversalSettle', B, 'sideControlBottom', 'sideControlTop', 'Reversal clip 2 of 2: from on the knees over the reversed fighter, lowers the chest and drops chest-down across into the sideControlTop idle.'),
                                         ('sideControlReversalSettleHit', T, 'sideControlTop', 'sideControlBottom', 'Reversal clip 2 of 2, partner side: flat on the back, the arms come down to frame and settle into the sideControlBottom idle.')):
        s = build(base(L(start)), st, frames, status=CAND.format('Reversal settle%s: -> %s' % ('' if 'Hit' not in st else ', partner side', end)), intent=text,
                  pair=dict(pair, partner=st[:-3] if st.endswith('Hit') else st + 'Hit', top='self' if st.endswith('Hit') else 'partner'),
                  clips={'rule': 'plays after sideControlReversal%s; ends %s' % ('Hit' if st.endswith('Hit') else '', end), st: {'frames': list(range(n)), 'fps': 10, 'next': end}},
                  events=None, rmRule='in place', rotRule='quarter turns only', fx=None)
        s.pop('faceFlip', None); save(stamp(s), D + st + '.json'); out.append(st)
    F8 = feint()
    e = [{'frame': i, 'type': 'startup' if i < 2 else 'active' if i == 2 else 'recovery'} for i in range(len(F8))]
    e[2].update({'move': 'Feint Jab', 'damage': 'none', 'effect': 'feint: no contact', 'feint': True})
    bg = base(G); bg.pop('frontal', None); bg['directions'] = ['E', 'W']
    s = build(bg, 'feintJab', F8, status=CAND.format('Feint Jab: guard -> guard'),
              intent='Feint Jab from the guard: the lead shoulder dips and the jab half-extends on frame 2 (held on 3, no contact), then snaps back to the guard.',
              clips={'rule': 'plays from guard; returns to guard', 'feintJab': {'frames': list(range(len(F8))), 'fps': 12, 'next': 'guard'}},
              events={'rule': 'frame 2 is the feint (no hitbox)', 'E': e, 'W': copy.deepcopy(e)}, rmRule='per-frame step (screen px)', fx=None)
    s.pop('pair', None); save(stamp(s), D + 'feintJab.json'); out.append('feintJab')
    return out

if __name__ == '__main__':
    print(' '.join(run()))
