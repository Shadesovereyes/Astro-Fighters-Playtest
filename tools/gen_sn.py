"""S/N (front/back) views of the approved balance-sheet General strikes (Christopher 2026-12-11: S/N for approved standing
strikes). boxing_sn machinery on the plain guard front/back view; Soccer Kick and Stomp land on a downed target in
front (toward the viewer in S, low). Run: MOD=gen_sheet SN=gen_sn bash tools/sheet_pipeline_sn.sh <state>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import boxing_sn as B, strikes_sn, stances
from boxing_sn import L_BACK, R_BACK, REAR, REARBIG, LEAD
strikes_sn.NEWLEGS.update({
    'soccer-R': ((30, 39), (29, 46), (30, 52), 'sSole'),     # soccer kick: the rear foot swung through low at the viewer (the downed target's head)
    'stomp-R': ((30, 39), (29, 47), (29, 55), 'sSole'),      # stomp: the heel driven down in front, at the viewer's feet
})
OPEN = {'genShove'}   # open palms at the viewer (no fist)
SN = {
 'genWildSwing': {1: dict(R=(160, 175, 1, 'up'), L=(-45, -70, 1, 'up'), tw=(-1, -2, -1)), 2: dict(R=(160, 175, 1, 'up'), L=(-45, -70, 1, 'up'), tw=(-1, -2, -1)),   # hauled back, guard thrown open
                  3: dict(R=(110, 75, 1, 'up'), L=(-35, -40, 1, 'up'), tw=(0, 1, 1)), 4: dict(R=(-65, -85, 0.85, 'up'), L=(-25, -30, 1, 'up'), tw=REARBIG),   # flat arc lands at the head
                  5: dict(R=(-65, -85, 0.85, 'up'), L=(-25, -30, 1, 'up'), tw=REARBIG), 6: dict(R=(-45, -25, 1, 'up'), L=(-15, -20, 1, 'up'), tw=(2, 3, 1)), 7: dict(R=R_BACK, L=L_BACK)},
 'genPushPunch': {1: dict(R=(25, 150, 1, 'up'), L=(-12, 10, 1, 'up'), tw=(0, -1, 0)), 2: dict(R=(-80, None, 0.3, 'front'), L=(-12, 10, 1, 'up'), pdx={'R': 1}, tw=REARBIG),
                  3: dict(R=(-80, None, 0.3, 'front'), L=(-12, 10, 1, 'up'), pdx={'R': 1}, tw=REARBIG), 4: dict(R=R_BACK, L=L_BACK)},
 'genFlurry': {1: dict(R=(30, 185, 1, 'up'), L=(-30, 175, 1, 'up')), 2: dict(R=(-70, None, 0.4, 'front'), L=(-30, 175, 1, 'up'), tw=REAR),
               3: dict(R=(30, 185, 1, 'up'), L=(70, None, 0.4, 'front'), tw=LEAD), 4: dict(R=(-70, None, 0.4, 'front'), L=(-30, 175, 1, 'up'), tw=REAR),
               5: dict(R=(-70, None, 0.4, 'front'), L=(-30, 175, 1, 'up'), tw=REAR), 6: dict(R=R_BACK, L=L_BACK)},
 'genShove': {1: dict(R=(-25, 170, 0.8, 'up'), L=(25, 190, 0.8, 'up')), 2: dict(R=(-45, None, 0.4, 'front'), L=(45, None, 0.4, 'front'), tw=(0, 0, 0)),
              3: dict(R=(-45, None, 0.4, 'front'), L=(45, None, 0.4, 'front')), 4: dict(R=R_BACK, L=L_BACK)},
 'genSoccerKick': {1: dict(R=(-40, 170, 1, 'up'), L=(40, 30, 1, 'up'), kick=('R', 'smkick-R'), kz=0, var=['S-plantL1']), 2: dict(R=(-40, 170, 1, 'up'), L=(40, 30, 1, 'up'), kick=('R', 'smkick-R'), kz=0, var=['S-plantL1']),
                   3: dict(R=(35, 40, 1, 'up'), L=(-50, -40, 1, 'up'), kick=('R', 'soccer-R'), var=['S-hikeR1', 'S-plantL'], tw=(1, 1, 0)), 4: dict(R=(35, 40, 1, 'up'), L=(-50, -40, 1, 'up'), kick=('R', 'soccer-R'), var=['S-hikeR1', 'S-plantL'], tw=(1, 1, 0)),
                   5: dict(lift=('R', 48), var=['S-hikeR1', 'bend1', 'S-plantL1'])},
 'genStomp': {1: dict(R=(-30, 170, 0.85, 'up'), L=(30, 190, 0.85, 'up'), lift=('R', 41), var=['S-hikeR', 'bend1', 'S-plantL1']), 2: dict(R=(-30, 170, 0.85, 'up'), L=(30, 190, 0.85, 'up'), lift=('R', 41), var=['S-hikeR', 'bend1', 'S-plantL1']),
              3: dict(R=(20, 30, 1, 'up'), L=(-20, -30, 1, 'up'), kick=('R', 'stomp-R'), var=['bend1', 'S-plantL1']), 4: dict(R=(20, 30, 1, 'up'), L=(-20, -30, 1, 'up'), kick=('R', 'stomp-R'), var=['bend1', 'S-plantL1']),
              5: dict(lift=('R', 48), var=['S-hikeR1', 'bend1', 'S-plantL1'])},
}

def sn(state):
    from gen import load, save
    B.sn(state, SN[state])
    if state in OPEN:
        spec = load(B.D + state + '.json')
        spec['arms']['band']['fistFront'] = {'use': 'open hand seen from the front, palm toward the viewer, fingers up (shove S view)', 'anchor': [2, 4], 'rows': ['mLmL.', 'LLLLm', 'LLLLm', 'mLLLs', '.sDs.']}
        save(spec, B.D + state + '.json')

def fx(state):
    from gen import load
    dy = load(B.D + state + '.json')['bob']['dy']; pts = {}
    for k, o in SN[state].items():
        if 'kick' in o and o['kick'][1] in ('soccer-R', 'stomp-R'):
            ax, ay = strikes_sn.NEWLEGS[o['kick'][1]][2]; pts[k] = (ax, ay + max(dy[k], 0) - 1)
    B.fx(state, 'gen_sheet', pts)

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')] or list(SN)
    for s in args:
        if '--restore' in sys.argv: B.restore(s)
        elif '--fx' in sys.argv: fx(s)
        else: sn(s)
