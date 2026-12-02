"""Back Clinch batch (Christopher 2026-11-29 "lets build all E/W for now"; readings posted in thread "Animate new grappling
escapes and transitions (part 2)", built in part 3). CANDIDATES v1, E/W, built against the Back Clinch idle v2 (not yet
approved). No fx on transitions (ruling 2026-11-29); the Turning Elbow strike gets a hit star on the holder's face.
The E-row fighter is 'T' (the holder in Back Clinch / Clinch), the W-row fighter 'B' is the actor (the held fighter).
  backClinchTurnIn       everyone, Back Clinch held -> Clinch held (one step back): sinks the hips, pries the body lock open
                         (impact), steps the hips out and turns in to face the holder; the holder re-grips into clinchHold.
  clinchTaiSabaki        Judo, Clinch held -> Clinch holder (roles swap): grabs the elbow, steps the hips back and turns,
                         pulls the holder off balance (impact) and takes the collar tie.
  backClinchTurnInThrow  Judo, Back Clinch held throws the holder: clamps the arm, drops the hips under him, lifts (impact)
                         and throws him over the hip; reuses the approved held-side Hip Toss flight (clinchHeldHipToss /
                         clinchHoldHipTossHit frames 6-15) after an added lift frame, with the landing pulled in to about 1 tile past the thrower.
  backClinchTurningElbow everyone, Back Clinch held -> Free: turns inside the lock and throws a turning elbow to the
                         holder's face (impact, hit star), steps off into the guard; the holder stumbles back into the guard.
Rules: the target holds its plain idle until the impact frame; impact frame held (impactHold 2), no smear; max 16 frames.
usage: python3 -I bcmoves.py"""
import copy, sys
sys.path.insert(0, '/mnt/project-files/hex-sprites/tools')
sys.path.insert(0, '/home/claude/astro-fighters-playtest/tools')
from gen import build, save, load
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
from approvals import stamp
from guardmoves import fr, F, band, poses, withx, fxrec, D, MT, MB
CAND = 'E/W candidate v1 2026-11-29 ({}), awaiting user approval; S/N to author'
L = lambda n: load(D + n + '.json')
CH, CD, BH, BD, G = L('clinchHold'), L('clinchHeld'), L('backClinchHold'), L('backClinchHeld'), L('guard')
HT, HH = L('clinchHeldHipToss'), L('clinchHoldHipTossHit')
ALLP = poses(MB, 'lying-near', 'lying-far') + poses(G, 'guard-low-lead', 'guard-low-rear', 'stance-lead', 'stance-rear')
def rng(spec, n=4): return [fr(spec, k % 4) for k in range(n)]
def base(spec):
    s = withx(spec); s['legs']['poses'] += copy.deepcopy(ALLP)
    seen = set(); s['legs']['poses'] = [p for p in s['legs']['poses'] if not (p['name'] in seen or seen.add(p['name']))]
    return s
stand = lambda s, **k: F(s, ln='guard-low-rear', lf='guard-low-lead', **k)

def _mix(a, b, t):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)): return round(a + (b - a) * t)
    if isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b) and not isinstance(a[-1], bool): return tuple(_mix(x, y, t) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict) and a.get('construction') == b.get('construction') == 'band':
        return band(_mix(a['angle'], b['angle'], t), _mix(a['elbow']['angle'], b['elbow']['angle'], t))
    return a if t < 0.5 else b
def mix(a, b, t, **k):
    """in-between of two frame dicts (bob, lean, band arms interpolate; legs/rot/expr snap at the midpoint)"""
    d = {key: _mix(a[key], b[key], t) for key in a if key in b and key != 'root'}
    d['root'] = (0, 0); d.update(k); return d

def turn_in():
    bh, bd, ch, cd = rng(BH), rng(BD), rng(CH), rng(CD)
    pry = F(bd[0], bob=(4, 4, 5), an=band(5, -30), af=band(0, -35), expr='squint')   # hands stay low on the locked wrists (forward reads away from the holder while turned)
    B = [bd[0],
         F(bd[0], bob=(3, 3, 4), an=band(-15, -70), af=band(-20, -75), expr='squint'),                  # 1 sinks, both hands on the locked wrists
         F(bd[0], bob=(4, 4, 5), lean=(-1, -2), an=band(-4, -45), af=band(-8, -50), expr='squint'),     # 2 pries at the grip
         F(pry, root=(-2, 0)),                                                                            # 3 IMPACT: the lock is pried open, elbows out
         F(pry),
         F(pry, bob=(3, 3, 4), root=(-3, 0)),                                                            # 5 steps the hips out (head still away)
         mix(pry, cd[0], 0.5, root=(-3, 0), expr='squint'),                                             # 6 head follows the hips round: faces the holder
         mix(pry, cd[0], 0.85, root=(-3, 0)),                                                            # 7 hands come up to the chest
         F(cd[0], root=(-2, 0)),                                                                         # 8 settles in the clinch
         cd[1], cd[2], cd[3], cd[0], cd[1], cd[2], cd[3]]
    flipB = [True] * 6 + [False] * 10
    hit = F(bh[0], lean=(-1, -2), an=band(-60, -100), af=band(-65, -105), expr='pain')
    T = [bh[0], bh[1], bh[2],
         hit, F(hit),                                                                                    # 3 IMPACT: the lock is broken (held on 4)
         mix(hit, ch[0], 0.33), mix(hit, ch[0], 0.66, root=(-1, 0)),                                     # 5-6 arms reach for the collar tie
         F(ch[0], root=(-1, 0)),                                                                         # 7 re-grips: clinchHold
         ch[0], ch[1], ch[2], ch[3], ch[0], ch[1], ch[2], ch[3]]
    return T, B, None, flipB, 'bc:0-5,clinch:6-'

def tai_sabaki():
    ch, cd = rng(CH), rng(CD)
    pull = F(cd[0], bob=(3, 3, 4), lean=(-2, -5), an=band(-40, -60), af=band(-30, -50), expr='squint')
    B = [cd[0],
         F(cd[0], an=band(-70, -95), af=band(-62, -90), expr='squint'),                                  # 1 grabs the elbow and the sleeve
         mix(cd[0], pull, 0.5, root=(-2, 0), expr='squint'),                                            # 2 steps the hips back, turning
         F(pull, root=(-2, 0)),                                                                          # 3 IMPACT: turns and pulls him off balance
         F(pull),
         mix(pull, ch[0], 0.33, expr='squint'),                                                         # 5 near arm climbs to the neck
         mix(pull, ch[0], 0.66, root=(2, 0)),                                                           # 6 collar tie taken, steps back in
         F(ch[0], root=(2, 0)),                                                                         # 7 clinchHold
         ch[1], ch[2], ch[3], ch[0], ch[1], ch[2], ch[3], ch[0]]
    off = F(ch[0], bob=(3, 3, 4), lean=(3, 8), an=band(-50, -80), af=band(-60, -90), expr='pain')
    T = [ch[0], ch[1], ch[2],
         F(off, root=(3, 0)), F(off),                                                                   # 3 IMPACT: pulled forward off balance (held on 4)
         mix(off, cd[0], 0.33, root=(1, 0), expr='pain'),                                               # 5 stumbles, head pulled down
         mix(off, cd[0], 0.66, root=(-2, 0), expr='squint'),                                            # 6 the collar tie lands on him
         F(cd[0], root=(-2, 0)),                                                                        # 7 clinchHeld
         cd[1], cd[2], cd[3], cd[0], cd[1], cd[2], cd[3], cd[0]]
    return T, B, None, None, 'clinch:0-5,clinchswap:6-'

def turn_in_throw():
    bh, bd = rng(BH), rng(BD)
    load_ = F(fr(HT, 5), bob=(5, 5, 6), an=band(0, -45), af=band(-5, -50), expr='squint')
    B = [bd[0],
         F(bd[0], bob=(3, 3, 4), an=band(-15, -70), af=band(-20, -75), expr='squint'),                  # 1 clamps the arm round the waist
         F(bd[0], bob=(5, 5, 6), lean=(-1, -3), ln='guard-low-rear', lf='guard-low-lead', an=band(-30, -90), af=band(-35, -95), expr='squint'),  # 2 drops the hips under him
         F(load_), F(load_),                                                                             # 3 IMPACT: hips drive up into him, he is lifted (held on 4)
         F(load_, bob=(3, 3, 4), lean=(1, 3), an=band(-10, -80), af=band(-15, -85))]                       # 5 straightens the legs, pulls the arm over: he tips
    B += [fr(HT, k) for k in range(6, 16)]                                                               # 5-14 the approved held-side Hip Toss throw
    flipB = [True] * len(B)
    lift = F(fr(HH, 5), expr='pain')
    T = [bh[0], bh[1], bh[2], F(lift), F(lift),                                                          # 3 IMPACT: lifted off the feet on the hip
         F(lift, rot=(0, 0, -6, False), ln='guard-low-rear', lf='guard-low-lead', lean=(2, 6), root=(4, 0))]   # 5 higher, tipping over the hip
    roots = [7, 15, 9, 5, 10]                                                                            # flight pulled in: lands ~1 tile past the thrower
    for i, k in enumerate(range(6, 16)):
        f = fr(HH, k); f['root'] = (roots[i], 0) if i < len(roots) else (0, 0); T.append(f)
    return T, B, None, flipB, 'bc:0-5,clinch:6-'

def turning_elbow():
    bh, bd, g = rng(BH), rng(BD), rng(G)
    cock = band(-40, 205)
    B = [bd[0],
         F(bd[0], bob=(3, 3, 4), an=band(-15, -70), af=band(-20, -75), expr='squint'),                  # 1 grips the locked hands
         stand(bd[0], bob=(3, 3, 4), lean=(-1, -2), an=band(-20, 210), af=band(-30, -80), root=(-3, 0), expr='squint'),  # 2 hips turn and step out inside the lock, elbow lifts
         stand(g[0], bob=(3, 3, 4), lean=(0, -1), an=cock, af=band(-58, -96), root=(-4, 0), expr='squint'),  # 3 shoulders turn (head still away)
         stand(g[0], bob=(3, 3, 4), lean=(1, 2), an=band(-5, 195), af=band(-58, -96), root=(-3, 0), expr='squint'),  # 4 head comes round, elbow whips
         stand(g[0], bob=(2, 2, 3), lean=(2, 4), an=band(-80, 40), af=band(-58, -96), expr='squint'),   # 5 elbow swings across
         stand(g[0], bob=(2, 2, 3), lean=(2, 5), an=band(-150, 25), af=band(-58, -96), expr='squint'),  # 6 IMPACT: elbow to the face
         stand(g[0], bob=(2, 2, 3), lean=(2, 5), an=band(-150, 25), af=band(-58, -96), expr='squint'),
         stand(g[0], bob=(2, 2, 3), lean=(1, 2), an=band(-75, -120), af=band(-60, -100), root=(0, 0)),  # 8 recoils the arm, steps off
         stand(g[0], root=(-2, 0)),                                                                       # 9 guard
         g[1], g[2], g[0], g[1], g[2], g[0]]
    flipB = [True] * 4 + [False] * 12
    snap = F(bh[0], lean=(-1, -3), an=band(-80, -130), af=band(-90, -140), expr='pain')
    keep = lambda f, a: F(f, an=band(-35 - a, -70 + 2 * a), af=band(-40 - a, -75 + 2 * a))   # the lock stays on the stepping fighter (no reaction)
    T = [bh[0], bh[1], keep(bh[2], 6), keep(bh[3], 14), keep(bh[0], 20), keep(bh[1], 20),
         F(snap), F(snap),                                                                                # 6 IMPACT: head snaps back, the lock opens (held on 7)
         stand(snap, bob=(3, 3, 3), lean=(-2, -5), root=(-4, 0)),                                         # 8 stumbles back
         stand(g[0], bob=(3, 3, 3), lean=(-1, -2), an=band(-60, -100), af=band(-66, -106), root=(-3, 0), expr='squint'),  # 9 recovers
         stand(g[0], root=(-1, 0)), g[1], g[2], g[0], g[1], g[2]]
    return T, B, None, flipB, 'bc:0-7,sep:8-'

STAR_AT = [37, 18]   # bottom-left of the 5x5 star on the holder's face (E row); measured from the preview
MOVES = [
    ('backClinchTurnIn', turn_in, 'Turn In', 'everyone', ('backClinchHeld', 'clinchHeld'), ('backClinchHold', 'clinchHold'), 12, 3, 'clinch',
     'Turn In from the held side of the Back Clinch (one step back = Clinch): sinks the hips and pries at the locked hands, breaks the body lock open on the impact frame 3 (held on 4), steps the hips out, the head follows round to face the holder and the hands come up into the clinchHeld idle.',
     'The holder, turned in on: holds the backClinchHold idle until the impact frame 3, the body lock is pried open (held), the arms reach up and re-grip the collar tie into the clinchHold idle.'),
    ('clinchTaiSabaki', tai_sabaki, 'Tai Sabaki', 'Judo', ('clinchHeld', 'clinchHold'), ('clinchHold', 'clinchHeld'), 27, 3, 'clinch',
     'Judo Tai Sabaki from the held side of the Clinch (roles swap): grabs the elbow and the sleeve, steps the hips back and turns, pulls the holder off balance on the impact frame 3 (held on 4), climbs the near arm to the neck and takes the collar tie into the clinchHold idle.',
     'The holder, turned: holds the clinchHold idle until the impact frame 3, is pulled forward off balance (held), stumbles and has his head pulled down into the clinchHeld idle.'),
    ('backClinchTurnInThrow', turn_in_throw, 'Turn-In Throw', 'Judo', ('backClinchHeld', 'guard'), ('backClinchHold', 'prone'), 12, 3, 'throw',
     'Judo Turn-In Throw from the held side of the Back Clinch: clamps the arm round the waist, drops the hips under the holder and drives up on the impact frame 3 (held on 4), then throws him over the hip (the approved held-side Hip Toss flight) and ends in the guard facing the thrown fighter.',
     'The holder, thrown: holds the backClinchHold idle until the impact frame 3, is lifted on the hip (held), turned over and lands flat on the back about a tile past the thrower (prone; the kip-up getUp follows as for the Hip Toss).'),
    ('backClinchTurningElbow', turning_elbow, 'Turning Elbow', 'everyone', ('backClinchHeld', 'guard'), ('backClinchHold', 'guard'), 12, 6, 'strike',
     'Turning Elbow from the held side of the Back Clinch (straight to Free): grips the locked hands, turns the hips and shoulders inside the lock, the head comes round and the near elbow whips across into the holder\'s face on the impact frame 6 (held on 7), then recoils and steps off into the guard.',
     'The holder, elbowed: holds the backClinchHold idle until the impact frame 6, the head snaps back and the lock opens (held, hit star on the face), stumbles back and recovers into the guard.'),
]

def run():
    out = []
    for name, fn, move, who, (a0, a1), (h0, h1), pdx, I, kind, intent, hit in MOVES:
        T, B, flipT, flipB, lay = fn()
        n = len(T); assert n == len(B) <= 16 and (not flipB or len(flipB) == n), (name, len(T), len(B))
        e = [{'frame': i, 'type': 'startup' if i < I else 'active' if i == I else 'recovery'} for i in range(n)]
        e[I].update({'move': move, 'damage': 'strike' if kind == 'strike' else 'throw' if kind == 'throw' else 'none',
                     'effect': '%s -> %s (%s); partner %s -> %s' % (a0, a1, who, h0, h1), 'impactHold': 2})
        ev = {'rule': 'per-frame gameplay data per facing; frame %d is the impact, held on frame %d' % (I, I + 1), 'E': e, 'W': copy.deepcopy(e)}
        pair = {'rule': 'paired transition; the actor is the W fighter; preview layering by frame: ' + lay, 'partnerDx': pdx, 'transitionLayering': lay}
        fxT = fxrec({I: [('hitStar', STAR_AT)], I + 1: [('hitStar', STAR_AT)]}, 'hit star on the face where the elbow lands, impact and held frame (white, no element)', top=True) if kind == 'strike' else None
        for st, frames, start, end, flip, text, fx in ((name, B, a0, a1, flipB, intent, None), (name + 'Hit', T, h0, h1, flipT, hit, fxT)):
            extra = {'faceFlip': flip} if flip and any(flip) else None
            clip = {'frames': list(range(n)), 'fps': 10, 'next': end}
            if kind == 'throw' and st == name: clip['endFacing'] = 'flipped'
            s = build(base(L(start)), st, frames, status=CAND.format('%s%s: %s -> %s' % (move, '' if st == name else ', partner side', start, end)), intent=text,
                      pair=dict(pair, partner=name + 'Hit' if st == name else name, top='partner' if st == name else 'self'),
                      clips={'rule': 'plays from %s; ends %s' % (start, end), st: clip},
                      events=ev if st == name else None, rmRule='per-frame step (screen px)', rotRule='quarter turns only', fx=fx, extra=extra)
            if not extra: s.pop('faceFlip', None)
            save(stamp(s), D + st + '.json'); out.append(st)
    return out

if __name__ == '__main__':
    print(' '.join(run()))
