"""Escapes into the Guard and out of the plain Mount (Christopher 2026-11-29 "lets build all E/W for now";
start/end readings posted in thread "Animate new grappling escapes and transitions (part 2)").
CANDIDATES v1, E/W. The escaper is the bottom fighter (W); the Hit state is the top fighter (E).
  sideControlMuscleOut  everyone, Side Control bottom -> Guard bottom: frames, bridges and bench-presses the top fighter
                        off the chest, knee in, legs wrap the waist.
  sideControlHipEscape  Judo + Jiu-Jitsu, Side Control bottom -> Guard bottom: forearm frame, shrimps the hips away,
                        knee shield in, recovers the closed guard.
  sideControlShrimpGuard Jiu-Jitsu, Side Control bottom -> Guard bottom: two big shrimps away, the top fighter crawls
                        after, the guard player swings the legs over and locks a closed guard.
  mountMuscleOut        everyone, plain Mount bottom -> Side Control bottom: plants the feet, bridges hard and shoves the
                        mounter off the hips; he spills chest-down across into Side Control.
Rules: the top fighter holds his plain idle until the impact frame; impact frame held (impactHold 2), no smear.
No fx: position transitions carry none (Christopher 2026-11-29 17:13 ET on Guard Pass).
usage: python3 -I scescapes.py   (writes specs into the playtest repo; render with tools/character-posed.mjs)"""
import copy, sys, json
sys.path.insert(0, '/mnt/project-files/hex-sprites/tools')
sys.path.insert(0, '/home/claude/astro-fighters-playtest/tools')
from gen import build, save, load
from approvals import stamp
from guardmoves import fr, F, band, poses, withx, D, GT, GB, MT, MB
CAND = 'E/W candidate v1 2026-11-29 ({}), awaiting user approval; S/N to author'
SCT, SCB = load(D + 'sideControlTop.json'), load(D + 'sideControlBottom.json')
GSS, GMO, MHE = load(D + 'guardScissorSweep.json'), load(D + 'guardMuscleOut.json'), load(D + 'mountHipEscape.json')
IMPACT = 3
LAY_G = ['guardBottom far-arm', 'guardTop far-arm, body, clothing, hair, eyes', 'guardBottom body, clothing, hair, eyes', 'guardTop arms', 'guardBottom arms']
LAY_S = SCT['pair']['layering']
LAY_M = MT['pair']['layering']

def rng(spec, n): return [fr(spec, k % 4) for k in range(n)]

def side_to_guard(kind):
    """kind: 'muscle' | 'hip' | 'shrimp'. Returns T (top, E), B (bottom, W), escaper root steps (E sense), top root steps."""
    st, sb, gt, gb = rng(SCT, 4), rng(SCB, 4), rng(GT, 4), rng(GB, 4)
    lift = lambda dy, **k: F(st[0], rot=(90, -10, dy, False), expr='pain', **k)
    kneel_back = lambda **k: F(gt[0], expr='pain', **k)
    if kind == 'muscle':
        # v2.1 (Christopher 2026-11-30: push off is upper body only, legs stay down; no torso/leg shear) v2 ("more of a push off"): two heaves, the arms drive all the way to lock-out and push
        # him back up onto his knees before the knee slides in
        T = [st[0], st[1], st[2],
             lift(-6, root=(-2, 0)), lift(-6),                                                            # 3 IMPACT: pressed up off the chest, held
             lift(-8, an=band(-100, -140), af=band(-110, -150)),                                          # 5 second heave lifts him higher
             kneel_back(rot=(0, 0, -2, False), lean=(-3, -8), an=band(-100, -140), af=band(-110, -150), root=(-3, 0)),  # 6 shoved back up onto the knees
             kneel_back(lean=(-3, -7), an=band(-90, -130), af=band(-100, -140), root=(-2, 0)),
             kneel_back(lean=(-2, -5), an=band(-80, -110), af=band(-80, -110), root=(-1, 0)),   # 8 catches his balance
             kneel_back(lean=(-1, -2), an=band(-60, -100), af=band(-60, -100)),               # 9 legs wrap him
             F(gt[0], expr='squint'), gt[1], gt[2], gt[3], gt[0], gt[1]]
        B = [sb[0],
             F(sb[0], an=band(-60, -90), af=band(-50, -80), expr='squint'),        # 1 feet planted, hands to the chest
             F(sb[0], an=band(-55, -70), af=band(-45, -60), expr='squint'),        # 2 elbows load
             F(sb[0], an=band(-40, -42), af=band(-36, -38), expr='squint'),        # 3 IMPACT: bridge, the push starts
             F(sb[0], an=band(-40, -42), af=band(-36, -38), expr='squint'),
             F(sb[0], an=band(-60, -62), af=band(-56, -58), expr='squint'),        # 5 second heave, arms driving up
             F(sb[0], an=band(-78, -80), af=band(-74, -76), expr='squint'),        # 6 full lock-out, shoves him off
             F(gb[0], ln='shield-near', lf='scb-far', an=band(-76, -80), af=band(-72, -76), expr='squint'),           # 7 hips drop, knee slides in, arms still out
             F(gb[0], ln='shield-near', lf='hip-far', an=band(-60, -75), af=band(-56, -70), expr='squint'),
             F(gb[0], ln='hip-near', lf='hip-far', an=band(-40, -70), af=band(-36, -66)),                             # 9 legs come up around the waist
             gb[0], gb[1], gb[2], gb[3], gb[0], gb[1]]
        return T, B, [0] * 16, None
    if kind == 'hip':
        T = [st[0], st[1], st[2],
             lift(-4), lift(-4),                                                                           # 3 IMPACT: the frame drives his shoulder off
             F(gt[0], bob=(12, 12, 13), lean=(3, 8), an=band(-70, -90), af=band(-64, -84), expr='pain'),   # 5 falls forward onto the knees, reaching after
             F(gt[0], bob=(11, 11, 12), lean=(1, 4), an=band(-50, -80), af=band(-44, -78), expr='squint'),
             F(gt[0], expr='squint'), gt[1], gt[2], gt[3], gt[0]]
        B = [sb[0],
             F(sb[0], an=band(-80, -150), af=band(-50, -80), expr='squint'),                                         # 1 forearm frame across his neck
             F(sb[0], ln='bridge-near', lf='bridge-far', an=band(-70, -120), af=band(-45, -60), expr='squint'),     # 2 feet planted
             F(sb[0], ln='shield-near', lf='scb-far', an=band(-50, -60), af=band(-40, -44), root=(-4, 0), expr='squint'),  # 3 IMPACT: hips shoot out (shrimp)
             F(sb[0], ln='shield-near', lf='scb-far', an=band(-50, -60), af=band(-40, -44), expr='squint'),
             F(gb[0], ln='shield-near', lf='hip-far', an=band(-46, -70), af=band(-40, -60), root=(-4, 0), expr='squint'),  # 5 second hip move, knee shield
             F(gb[0], ln='hip-near', lf='hip-far', an=band(-40, -70), af=band(-36, -66)),                             # 6 legs over
             gb[0], gb[1], gb[2], gb[3], gb[0]]
        return T, B, None, None
    # shrimp: two big shrimps, the top crawls after, closed guard
    T = [st[0], st[1], st[2],
         lift(-3), lift(-3),                                                                                # 3 IMPACT: the first shrimp tears the hips out from under him
         F(st[0], rot=(90, -10, 1, False), root=(3, 0), expr='squint'),                                     # 5 slides after
         F(gt[0], bob=(13, 13, 14), lean=(3, 9), an=band(-70, -90), af=band(-64, -84), root=(1, 0), expr='squint'),  # 6 comes up, reaching
         F(gt[0], bob=(12, 12, 13), lean=(2, 6), an=band(-60, -86), af=band(-54, -80), expr='pain'),       # 7 legs swing over his head line
         F(gt[0], bob=(11, 11, 12), lean=(1, 3), an=band(-46, -76), af=band(-42, -76), expr='squint'),
         gt[0], gt[1], gt[2], gt[3], gt[0]]
    B = [sb[0],
         F(sb[0], an=band(-80, -150), af=band(-50, -80), expr='squint'),                                             # 1 frames
         F(sb[0], ln='bridge-near', lf='bridge-far', an=band(-70, -120), af=band(-45, -60), expr='squint'),
         F(sb[0], ln='shield-near', lf='scb-far', an=band(-50, -60), af=band(-40, -44), root=(-6, 0), expr='squint'),  # 3 IMPACT: big shrimp
         F(sb[0], ln='shield-near', lf='scb-far', an=band(-50, -60), af=band(-40, -44), expr='squint'),
         F(sb[0], ln='bridge-near', lf='bridge-far', an=band(-60, -100), af=band(-50, -80), expr='squint'),           # 5 re-plants
         F(sb[0], ln='shield-near', lf='scb-far', an=band(-50, -60), af=band(-40, -44), root=(-6, 0), expr='squint'),  # 6 second shrimp
         F(gb[0], ln='kick-near', lf='hip-far', an=band(-46, -70), af=band(-40, -60)),                                # 7 near leg swings over
         F(gb[0], ln='hip-near', lf='hip-far', an=band(-40, -70), af=band(-36, -66)),                                  # 8 legs wrap
         gb[0], gb[1], gb[2], gb[3], gb[0]]
    return T, B, None, None

def mount_to_side():
    """v2 (Christopher 2026-11-30: the top looked like he gave up the position): an arms-only push the mounter fights:
    v2.3 (Christopher: keep the v2 motion, fix the torso/hip shear, the buttock looked chipped): the v2 pelvis lean (which slid the hips off the legs) becomes a whole-body shift (rot dx), the torso lean is the remainder above a still pelvis; after rendering run tools/hipfill.py mountMuscleOutHit 0-7 34 50 and tools/hipfill.py mountMuscleOutHit 8-15 v 20 27 (closes the bare notch at the buttock); he is rocked back, leans into it to hold the Mount, is overpowered by the second push and tipped off the far side."""
    mt, mb, st, sb = rng(MT, 4), rng(MB, 4), rng(SCT, 4), rng(SCB, 4)
    T = [mt[0], mt[1], mt[2],
         F(mt[0], rot=(0, -2, -4, False), lean=(0, -3), an=band(-70, -110), af=band(-76, -116), expr='pain'),     # 3 IMPACT: rocked back by the push, hands bracing
         F(mt[0], rot=(0, -2, -4, False), lean=(0, -3), an=band(-70, -110), af=band(-76, -116), expr='pain'),
         F(mt[0], rot=(0, 2, -2, False), lean=(0, 4), an=band(-80, -100), af=band(-84, -104), expr='squint'),     # 5 leans into it, fighting to keep the Mount
         F(mt[0], rot=(0, 1, 0, False), lean=(0, 2), an=band(-84, -104), af=band(-88, -108), expr='squint'),
         F(mt[0], rot=(0, -3, -7, False), lean=(0, -5), an=band(-110, -150), af=band(-120, -155), root=(-1, 0), expr='pain'),  # 7 overpowered: driven up and back
         F(st[0], rot=(90, -10, -5, False), an=band(-120, -160), af=band(-110, -150), root=(-1, 0), expr='pain'),  # 8 tipped off the far side (a quarter turn)
         F(st[0], rot=(90, -10, -2, False), expr='pain'),
         F(st[0], expr='pain'),                                                                                     # 10 lands chest-down across
         st[1], st[2], st[3], st[0], st[1]]
    B = [mb[0],
         F(mb[0], an=band(-20, -60), af=band(-15, -50), expr='squint'),                     # 1 hands to his hips, legs stay down
         F(mb[0], an=band(-40, -100), af=band(-35, -90), expr='squint'),                    # 2 elbows load under his chest
         F(mb[0], an=band(-70, -72), af=band(-66, -68), expr='squint'),                     # 3 IMPACT: first push, arms lock out
         F(mb[0], an=band(-70, -72), af=band(-66, -68), expr='squint'),
         F(mb[0], an=band(-58, -90), af=band(-54, -86), expr='squint'),                     # 5 he leans back in, elbows bend
         F(mb[0], an=band(-50, -90), af=band(-46, -86), expr='squint'),                     # 6 reloads
         F(mb[0], an=band(-60, -62), af=band(-56, -58), expr='squint'),                     # 7 second push, drives him up and over
         F(mb[0], an=band(-50, -52), af=band(-46, -48), expr='squint'),                     # 8 follows through to full extension
         F(mb[0], an=band(-56, -90), af=band(-50, -84), expr='squint'),
         F(sb[0], expr='squint'), sb[1], sb[2], sb[3], sb[0], sb[1]]
    return T, B

SPEC = {
    'sideControlMuscleOut': dict(kind='muscle', move='Muscle Out', who='everyone', end='Guard',
        intent='Muscle Out from the bottom of Side Control (STR power escape, one step back = Guard) v2: keeps the legs flat and gets both hands on the top fighter\'s chest, then on the impact frame 3 starts the push with the arms only (held on 4), pushes again and drives the arms to full lock-out, shoving him back up onto his knees; slides the near knee in, the legs come up around his waist and it settles into the guardBottom idle.',
        hit='The top fighter, muscled out of Side Control: holds the sideControlTop idle until the impact frame 3, is pressed up off the chest (held), is pushed back up to the knees and the guard player\'s legs wrap his waist; settles into the guardTop idle.'),
    'sideControlHipEscape': dict(kind='hip', move='Hip Escape', who='Judo, Jiu-Jitsu', end='Guard',
        intent='Hip Escape from the bottom of Side Control (Judo and Jiu-Jitsu, ruled 2026-11-27): forearm frame across the top fighter\'s neck, plants the feet, then on the impact frame 3 shoots the hips away (shrimp, held on 4), a second hip move makes room for the knee shield and the legs come back over into the guardBottom idle.',
        hit='The top fighter, hip-escaped: holds the sideControlTop idle until the impact frame 3, his shoulder is driven off as the hips leave (held), he drops forward onto his knees reaching after them and ends in the guardTop idle.'),
    'sideControlShrimpGuard': dict(kind='shrimp', move='Shrimp to Guard', who='Jiu-Jitsu', end='Guard',
        intent='Shrimp to Guard from the bottom of Side Control (Jiu-Jitsu): frames, then on the impact frame 3 makes a big shrimp away (held on 4), re-plants and shrimps again, swings the near leg over and locks a closed guard (guardBottom idle).',
        hit='The top fighter, shrimped away from: holds the sideControlTop idle until the impact frame 3, the hips tear out from under him (held), he slides and crawls after, comes up to the knees and the legs lock around his waist (guardTop idle).'),
}

def run(V=None):
    names = []
    poses_b = poses(SCB, 'scb-near', 'scb-far') + poses(GSS, 'shield-near', 'kick-near') + poses(GMO, 'hip-near', 'hip-far') + poses(MHE, 'bridge-near', 'bridge-far') + poses(MB, 'lying-near', 'lying-far') + poses(GB, 'cg-near', 'cg-far')
    poses_t = poses(SCT, 'sc-near', 'sc-far')
    def base(spec, extra):
        s = withx(spec); s['legs']['poses'] += extra
        seen = set(); s['legs']['poses'] = [p for p in s['legs']['poses'] if not (p['name'] in seen or seen.add(p['name']))]
        return s
    def events(n, move, effect):
        e = [{'frame': i, 'type': 'startup' if i < IMPACT else 'active' if i == IMPACT else 'recovery'} for i in range(n)]
        e[IMPACT].update({'move': move, 'damage': 'none', 'effect': effect, 'impactHold': 2})
        return {'rule': 'per-frame gameplay data per facing; frame 3 is the impact, held on frame 4', 'E': e, 'W': copy.deepcopy(e)}
    for name, d in SPEC.items():
        T, B, _, _ = side_to_guard(d['kind'])
        n = len(T); assert n == len(B), name
        swap = 7 if d['kind'] == 'muscle' else 5
        pair = {'rule': 'paired Side Control escape: the bottom fighter (W) escapes to Guard; Side Control layering (top behind) to frame %d, Guard layering after; root motion opens the gap from 4 to 12 px' % (swap - 1),
                'partnerDx': 4, 'layering': LAY_S, 'topBehind': True, 'mountLayering': {'fromFrame': 0, 'order': LAY_S, 'untilFrame': swap - 1, 'orderAfter': LAY_G, 'bottomOverFrom': swap}}
        b = build(base(SCB, poses_b), name, B, status=CAND.format('%s: Side Control bottom -> Guard bottom' % d['move']), intent=d['intent'],
                  pair=dict(pair, partner=name + 'Hit', top='partner'),
                  clips={'rule': 'plays from sideControlBottom; ends in the Guard (next: guardBottom)', name: {'frames': list(range(n)), 'fps': 10, 'next': 'guardBottom'}},
                  events=events(n, d['move'], 'escape one step back: Side Control -> Guard (%s)' % d['who']),
                  rmRule='per-frame step (screen px): the hips move away from the top fighter', rotRule='flat on the back (270) throughout', fx=None)
        t = build(base(SCT, withx(GT)['legs']['poses']), name + 'Hit', T, status=CAND.format('%s, top side: Side Control top -> Guard top' % d['move']), intent=d['hit'],
                  pair=dict(pair, partner=name, top='self'),
                  clips={'rule': 'plays on the top fighter; ends in the Guard (next: guardTop)', name + 'Hit': {'frames': list(range(n)), 'fps': 10, 'next': 'guardTop'}},
                  events=None, rmRule='per-frame step (screen px)', rotRule='quarter turns only: chest-down (90) to frame 4 (or 5), kneeling upright after', fx=None)
        save(stamp(b), D + name + '.json'); save(stamp(t), D + name + 'Hit.json'); names += [name, name + 'Hit']
    T, B = mount_to_side(); n = len(T)
    pair = {'rule': 'paired Mount escape: the mounted fighter (W) pushes the mounter off into Side Control; Mount layering to frame 7, Side Control layering (top behind) from 8',
            'partnerDx': 2, 'layering': LAY_M, 'mountLayering': {'fromFrame': 0, 'order': LAY_M, 'untilFrame': 7, 'orderAfter': LAY_S, 'topBehindFrom': 8}}
    b = build(base(MB, poses_b), 'mountMuscleOut', B, status=CAND.format('Muscle Out: Mount bottom -> Side Control bottom'),
              intent='Muscle Out from under a plain Mount (STR power escape, one step back = Side Control): v2, upper body only: hands to the mounter\'s hips and chest, then on the impact frame 3 pushes to lock-out (held on 4); he leans back in, the elbows reload and the second push drives him up and off the far side; it settles into the sideControlBottom idle.',
              pair=dict(pair, partner='mountMuscleOutHit', top='partner'),
              clips={'rule': 'plays from mountBottom; ends in Side Control (next: sideControlBottom)', 'mountMuscleOut': {'frames': list(range(n)), 'fps': 10, 'next': 'sideControlBottom'}},
              events=events(n, 'Muscle Out', 'escape one step back: Mount -> Side Control (everyone)'), rmRule='in place', rotRule='flat on the back (270) throughout', fx=None)
    t = build(base(MT, poses_t), 'mountMuscleOutHit', T, status=CAND.format('Muscle Out, top side: Mount top -> Side Control top'),
              intent='The mounter, muscled off: holds the mountTop idle until the impact frame 3, is rocked back by the push (held), leans into it fighting to keep the Mount, is overpowered by the second push, driven up and tipped off the far side, landing chest-down across in the sideControlTop idle (v2).',
              pair=dict(pair, partner='mountMuscleOut', top='self'),
              clips={'rule': 'plays on the mounter; ends in Side Control (next: sideControlTop)', 'mountMuscleOutHit': {'frames': list(range(n)), 'fps': 10, 'next': 'sideControlTop'}},
              events=None, rmRule='per-frame step (screen px): 2 px back so the pair ends 4 px apart', rotRule='quarter turns only: kneeling astride to frame 7, chest-down (90) from 8', fx=None)
    save(stamp(b), D + 'mountMuscleOut.json'); save(stamp(t), D + 'mountMuscleOutHit.json'); names += ['mountMuscleOut', 'mountMuscleOutHit']
    return names

if __name__ == '__main__':
    print(' '.join(run()))
