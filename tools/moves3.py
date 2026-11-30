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
    """v5 (Christopher 2026-11-29: "more of a roll where the bottom fighter rolls on top of the other"): both bodies turn
    the same way in quarter turns, so the pair rolls over together: the top goes 90 -> 180 (over the bridge) -> 270 (on his
    back), the bottom goes 270 -> 0 (rolls up through sitting) -> 90 (chest-down on top)."""
    st, sb, HT = rng(SCT), rng(SCB), L('clinchHoldHipTossHit')
    br = dict(ln='bridge-near', lf='bridge-far', expr='squint')
    kt = lambda b_, l_, a_, f_, spec=MT: F(fr(spec), rot=UP, bob=b_, lean=l_, an=band(*a_), af=band(*f_), expr='squint')
    B = [sb[0],
         F(sb[0], an=band(-90, -150), af=band(-60, -90), expr='squint'),                 # 1 underhook slides in
         F(sb[0], an=band(-100, -160), af=band(-50, -80), **br),                          # 2 feet planted
         F(sb[0], an=band(-130, -175), af=band(-30, -50), **br),                          # 3 IMPACT: bridge peak, the underhook lifts him
         F(sb[0], an=band(-130, -175), af=band(-30, -50), **br),
         F(sb[0], an=band(-150, -175), af=band(-20, -40), **br),                          # 5 drives him over the shoulder
         F(sb[0], ln='hip-near', lf='hip-far', an=band(-160, -178), af=band(-10, -30), expr='squint'),  # 6 rolls with him
         F(fr(GT), rot=UP, ln='sit-near', lf='sit-far', bob=(14, 14, 15), lean=(5, 12), an=band(-70, -100), af=band(-60, -90), expr='squint'),  # 7 rolls up through sitting (quarter turn)
         kt((17, 17, 18), (5, 12), (-40, -60), (-36, -56)),                               # 8 onto the knees, low
         kt((16, 16, 17), (5, 12), (-50, -70), (-44, -64)),
         kt((15, 15, 16), (5, 12), (-60, -80), (-50, -70), GT),                           # 10 chest lowering onto him
         F(st[0], expr='squint'),                                                         # 11 chest-down across (quarter turn)
         st[1], st[2], st[3], st[0]]
    T = [st[0], st[1], st[2],
         F(st[0], an=band(-60, -120), expr='pain'),                                       # 3 IMPACT: lifted off the chest
         F(st[0], an=band(-60, -120), expr='pain'),
         F(st[0], rot=(90, -10, -3, False), an=band(-120, -160), af=band(-110, -150), expr='pain'),   # 5 hips go up, losing the base
         F(st[0], rot=(90, -6, -8, False), an=band(-140, -170), af=band(-130, -165), expr='pain'),    # 6 rolled up over the shoulder
         F(fr(HT, 7), rot=(180, -2, -12, False), expr='pain'),                            # 7 upside down over him (quarter turn)
         F(fr(HT, 7), rot=(180, 2, -10, False), expr='pain'),
         F(fr(HT, 8), rot=(270, 8, -4, False), expr='pain'),                              # 9 coming down on the back (quarter turn)
         F(sb[0], an=band(-160, -175), af=band(-150, -172), expr='pain'),                 # 10 lands flat
         F(sb[0], an=band(-140, -168), af=band(-130, -165), expr='pain'),
         F(sb[0], an=band(-120, -158), af=band(-110, -154), expr='pain'),                 # 12 arms come down to frame
         F(sb[0], an=band(-105, -150), af=band(-95, -145), expr='pain'),
         F(sb[0], an=band(-95, -145), af=band(-85, -138), expr='squint'),
         F(sb[0], an=band(-90, -143), af=band(-80, -136), expr='squint')]
    return T, B, 'side:0-6,sideswap:7-'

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
    ('sideControlReversal', reversal, 'Reversal', 'Wrestler', ('sideControlBottom', 'sideControlTop'), ('sideControlTop', 'sideControlBottom'), 4,
     'Wrestler Reversal from the bottom of Side Control v5 (a roll): underhooks and bridges, lifts the top fighter at the bridge peak on the impact frame 3 (held on 4), drives him over the shoulder and rolls with him, coming up through sitting onto the knees on top, comes up over him and drops chest-down across: the roles are swapped and the pair stays in Side Control.',
     'The top fighter, reversed: holds the sideControlTop idle until the impact frame 3, is lifted off the chest (held), rolled over the bottom fighter\'s shoulder (upside down mid-roll), comes down flat on the back and settles in the sideControlBottom idle.'),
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
