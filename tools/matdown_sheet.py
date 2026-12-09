"""Mat down after a failed Kani Basami (RULING Christopher 2026-12-08 16:48-16:51 ET): clips for the downed shooter.
Breakdowns: /mnt/project-files/balance-sheet/mat-down-breakdown-v1.md.

matUpKick / matUpKickHit: supine up-kick from the prone pose (no get-up after it).
matHeelHookDrag / matHeelHookDragHit: a submission thrown from the mat becomes Heel Hook (card 2026-12-08 21:58Z: drag
down, hold the submission): the shooter sits up, grabs the near ankle and pulls the standing target forward onto its
knees into the shooter's guard (shooter guardBottom, target guardTop); the Heel Hook lock then plays from the Guard.

usage: python3 tools/matdown_sheet.py        writes specs; render each state with character-posed.mjs (see matdown_pipeline.sh)"""
import copy, sys
sys.path.insert(0, '/mnt/project-files/hex-sprites/tools')
sys.path.insert(0, '/home/claude/astro-fighters-playtest/tools')
from gen import build, save, load
import shots_sheet as S
from guardmoves import fr, D

P, F, B = S.P, S.F, S.B
PR = dict(fr(S.PRONE, 0), root=(0, 0))
CAND = 'E/W candidate v1 2026-12-08 ({}), awaiting user approval; S/N to author'
# upright-frame leg coordinates; the prone frame is rot 270: +x = up on screen, +row = toward the feet (the target)
NEW_A = [copy.deepcopy(p) for p in S.SB0['legs']['poses'] if p['name'] in ('lying-near', 'lying-far')] + [
    P('uk-load', 32, 42, 41, 39, 43, 48, 'toe30k'),     # knee up over the hips, shin folded back toward the target
    P('uk-chamber', 32, 42, 42, 37, 45, 46, 'levelR'),  # tight chamber, foot flexed heel-first
    P('uk-half', 32, 42, 41, 44, 46, 50, 'levelR'),     # travel
    P('uk-out', 32, 42, 40, 48, 47, 55, 'levelR'),      # impact: leg out and up at the knee, sole to the target
]
DX = 33   # pair spacing: the target stands just past the shooter's feet


def upkick():
    a = [PR,
         F(PR, ln='uk-load'),
         F(PR, ln='uk-chamber'),
         F(PR, ln='uk-half', root=(2, 0)),               # hips slide in behind the kick
         F(PR, ln='uk-out', bob=(-1, -1, -1), root=(3, 0)),   # impact, hips off the mat
         F(PR, ln='uk-out', bob=(-1, -1, -1)),           # held
         F(PR, ln='uk-chamber', root=(-3, 0)),
         F(PR, ln='uk-load', root=(-2, 0)),
         PR]
    b = [B(0), B(0), B(0), B(0),
         B(0, root=(-3, 0), expr='squint'),  # knee buckles back on the impact frame, never before it
         B(0, expr='squint'),
         B(0, root=(3, 0)), B(0), B(0)]
    n = len(a); act = 4
    ev = [{'frame': i, 'type': 'startup' if i < act else 'active' if i == act else 'recovery'} for i in range(n)]
    ev[act].update({'move': 'matUpKick', 'damage': 'hit', 'effect': 'Up Kick (the shooter stays down)'})
    evs = {'rule': 'per-frame gameplay data per facing; the active frame is the heel landing', 'E': ev, 'W': copy.deepcopy(ev)}
    pair = lambda other: {'rule': f'paired: shooter on its back, the target standing {DX} px away past its feet', 'partner': other, 'partnerDx': DX}
    fx = S.fxrec({4: [('puff', (57, 40))], 5: [('speck', (58, 38))]}, 'a puff at the heel on the impact, specks on the hold')
    s = build(S.SA, 'matUpKick', a, newPoses=NEW_A, status=CAND.format('Up Kick from the mat, kicker'),
              intent='Up Kick (mat down after a failed Kani Basami): on its back, the near knee chambers over the hips, the heel drives out and up at the standing target\'s knee (held 2), snaps back to the chamber and lies flat again; no get-up.',
              pair=pair('matUpKickHit'), clips={'rule': 'plays from prone; ends prone (no get-up)', 'matUpKick': {'frames': list(range(n)), 'fps': 12, 'next': 'prone'}},
              events=evs, fx=fx, rmRule='per-frame step (screen px)', bobRule='per frame (see intent)')
    s.pop('approved', None); save(s, D + 'matUpKick.json')
    t = build(S.SB, 'matUpKickHit', b, newPoses=S.NEW_B, status=CAND.format('Up Kick from the mat, target'),
              intent='Up Kick target: standing guard; on the impact frame the kicked knee buckles back (root -3, squint), then recovers to guard.',
              pair=pair('matUpKick'), clips={'rule': 'plays from guard; ends guard', 'matUpKickHit': {'frames': list(range(n)), 'fps': 12, 'next': 'guard'}},
              fx=None, rmRule='per-frame step (screen px)', bobRule='per frame (see intent)')
    t.pop('approved', None); save(t, D + 'matUpKickHit.json')
    return n


def poses(*specs, extra=()):
    """union of leg poses by name (first wins): the drag mixes the shot's top (kneeling) and bottom (caught leg) frames"""
    out, seen = [], set()
    for p in list(extra) + [p for sp in specs for p in sp['legs']['poses']]:
        if p['name'] not in seen: seen.add(p['name']); out.append(copy.deepcopy(p))
    return out


BCB = load(D + 'backControlBottom.json'); SEAT = dict(fr(BCB, 0), root=(0, 0)); SEAT_DX = int(sys.argv[2]) if len(sys.argv) > 2 else -12; FLIP = len(sys.argv) > 1 and sys.argv[1] == 'flip'   # seated, legs out (approved Back Control bottom)
HH_R = int(sys.argv[3]) if len(sys.argv) > 3 else -6; HH_T = int(sys.argv[4]) if len(sys.argv) > 4 else 13
HH_POSES = [P('hh-trapped', 33, 52, 42, 47, 50, 41, 'levelR'),   # target: the trapped leg straight, foot up in the shooter's armpit
            P('hh-over', 33, 52, 41, 44, 49, 50, 'levelR')]     # shooter: near knee up, foot on the target's hip (ashi garami)
DRAG_DX = 33   # where the defended Kani leaves the pair


def drag():
    A, GT, GB = S.A, S.GTOP, S.GBOT
    band = S.band
    # shooter (bottom, faces E): prone, sits up, both hands on the near ankle, pulls and falls back into the closed guard
    a = [PR,
         F(SEAT, lean=(1, 2), an=band(-60, -60), af=band(-65, -65), expr='squint', root=(SEAT_DX, 0)),          # sits up where its hips lay, reaching
         F(SEAT, lean=(2, 3), an=band(-62, -62), af=band(-66, -66), expr='squint', root=(9, 0)),               # grabs the ankle (held)
         F(SEAT, lean=(-1, -3), an=band(-50, -85), af=band(-54, -90), expr='squint', root=(-1, 0)),             # pulls it in, leaning back
         F(SEAT, lean=(-2, -4), an=band(-30, -150), af=band(-35, -155), expr='squint', root=(HH_R, 0)),       # sits back with the foot clamped in the armpit
         F(SEAT, lean=(-2, -4), ln='hh-over', an=band(-30, -150), af=band(-35, -155), expr='squint'),                       # legs locked over the hip (ashi garami)
         F(SEAT, ln='hh-over', bob=(14, 15, 14), lean=(-3, -5), an=band(-25, -160), af=band(-30, -165), expr='pain'),       # twists the heel: leans back and turns (held)
         F(SEAT, ln='hh-over', bob=(14, 15, 14), lean=(-3, -5), an=band(-25, -160), af=band(-30, -165), expr='pain')]
    # target (top, faces W): standing, the leg is caught and hauled, it stumbles forward onto its knees into the guard
    b = [S.B(0), S.B(0),
         S.B(5, ln='caught-high', expr='squint'),                                                     # leg caught, no reaction before it
         S.B(5, ln='caught-high', expr='pain', root=(6, 0)),
         F(SEAT, lean=(-1, -2), an=band(30, 20), af=band(35, 25), expr='pain', root=(HH_T, 0)),             # pulled off its feet onto its seat
         F(SEAT, ln='hh-trapped', lean=(-1, -3), an=band(40, 30), af=band(45, 35), expr='pain'),                               # posts behind, leg trapped
         F(SEAT, ln='hh-trapped', lean=(-2, -4), an=band(45, 30), af=band(50, 35), expr='pain'),                               # the heel turns: leans away from the twist
         F(SEAT, ln='hh-trapped', lean=(-2, -4), an=band(45, 30), af=band(50, 35), expr='pain')]
    n = len(a); assert len(b) == n; act = 3
    ev = [{'frame': i, 'type': 'startup' if i < act else 'active' if i == act else 'recovery'} for i in range(n)]
    ev[act].update({'move': 'matHeelHookDrag', 'damage': 'none', 'effect': 'drag down to Guard (user Guard bottom, target Guard top); the Heel Hook lock follows'})
    evs = {'rule': 'per-frame gameplay data per facing; the active frame is the haul', 'E': ev, 'W': copy.deepcopy(ev)}
    ml = {'fromFrame': 4, 'order': ['shooter body (its legs under the trapped leg)', 'target body, look', 'target arms', 'shooter far arm + arms (clamping the heel)'], 'bottomArmsOver': True}
    pair = lambda other, top: {'rule': f'paired: the shooter on its back, the target standing {DRAG_DX} px away; ends in the Guard (guardBottom / guardTop, partnerDx 12)',
                               'partner': other, 'partnerDx': DRAG_DX, 'layering': S.LAY, 'mountLayering': ml, 'landing': 'Guard (heel hook held)', **({'top': 'partner'} if top else {})}
    s = build(S.SB, 'matHeelHookDrag', a, newPoses=poses(S.SB0, S.SA0, BCB, extra=S.NEW_B + NEW_A + HH_POSES), status=CAND.format('Heel Hook drag from the mat, shooter'),
              intent='Heel Hook from the mat (Christopher 2026-12-09: a submission): from its back the shooter sits up, grabs the near ankle with both hands and hauls the target onto its seat, traps the leg (near knee over the hip, ashi garami), clamps the heel in the armpit and twists (held); ends in the held heel hook.',
              pair=pair('matHeelHookDragHit', True), clips={'rule': 'plays from prone; ends guardBottom', 'matHeelHookDrag': {'frames': list(range(n)), 'fps': 12, 'next': 'guardBottom'}},
              events=evs, rmRule='per-frame step (screen px)', bobRule='per frame (see intent)')
    s.pop('approved', None)
    if FLIP: s['faceFlip'] = [i in (1, 2, 3) for i in range(n)]
    s.setdefault('overlays', {})['noLagFrames'] = [1, 2, 4, 5]   # prone -> seated and seated -> lean back: hair follows the head
    save(s, D + 'matHeelHookDrag.json')
    t = build(S.SA, 'matHeelHookDragHit', b, newPoses=poses(S.SA0, S.SB0, BCB, extra=S.NEW_A + S.NEW_B + HH_POSES), status=CAND.format('Heel Hook drag from the mat, target'),
              intent='Heel Hook target: standing guard; the near leg is caught and hauled, it lands on its seat with the leg trapped straight into the shooter\'s armpit, posting behind and leaning away from the twist; ends in the held heel hook.',
              pair=pair('matHeelHookDrag', False), clips={'rule': 'plays from guard; ends guardTop', 'matHeelHookDragHit': {'frames': list(range(n)), 'fps': 12, 'next': 'guardTop'}},
              fx=S.fxrec({4: [('dustBig', (30, 63))]}, 'dust where the knees hit the mat'), rmRule='per-frame step (screen px)', bobRule='per frame (see intent)')
    # the fall onto the seat drops the head ~10 px in one frame: the lagging hair falls would hang where the standing head was
    # (Christopher 2026-12-09: 'the hair stutters behind the character'), so they follow with no lag on the drop
    t.pop('approved', None); t.setdefault('overlays', {})['noLagFrames'] = [4, 5]; save(t, D + 'matHeelHookDragHit.json')
    return n


if __name__ == '__main__':
    print('matUpKick', upkick()); print('matHeelHookDrag', drag())
