"""Mat down after a failed Kani Basami (RULING Christopher 2026-12-08 16:48-16:51 ET): clips for the downed shooter.
Breakdowns: /mnt/project-files/balance-sheet/mat-down-breakdown-v1.md.

matUpKick / matUpKickHit: supine up-kick from the prone pose (no get-up after it).

usage: python3 tools/matdown_sheet.py        writes specs; render each state with character-posed.mjs (see matdown_pipeline.sh)"""
import copy, sys
sys.path.insert(0, '/mnt/project-files/hex-sprites/tools')
sys.path.insert(0, '/home/claude/astro-fighters-playtest/tools')
from gen import build, save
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


if __name__ == '__main__':
    print('matUpKick', upkick())
