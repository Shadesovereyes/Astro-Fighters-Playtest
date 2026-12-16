"""Ground turn (RULE Christopher 2026-12-16 11:46 ET): when a throw leaves the target lying on his back with his head toward
the thrower, a short clip plays automatically before his next action so he faces his target again. Authored in E with the
target to the RIGHT: he starts on his back with his head toward the target (the prone pose mirrored), pulls the knees to
the chest, rocks up onto his seat curled, pivots round on the seat to face the target, and lies back into the approved
prone pose (head away, feet toward the target), so the get-up (or any action) starts from prone.
usage: python3 tools/ground_turn.py      render: node tools/character-posed.mjs male groundTurn (+ outline, despeckle, widen)"""
import sys, copy
sys.path.insert(0, '/mnt/project-files/hex-sprites/tools'); sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
from gen import build, save, load
from guardmoves import fr, D
import contact as CT

PR = load(D + 'prone.json'); BCB0 = load(D + 'backControlBottom.json')
band = lambda a, e: {'construction': 'band', 'angle': a, 'elbow': {'at': 8, 'angle': e}}
have = {q['name'] for q in PR['legs']['poses']}
NEW = [copy.deepcopy(q) for q in BCB0['legs']['poses'] if q['name'] not in have]
def leg(name, hip, ankle, foot='toe30k', bend=1):
    q = CT.leg_to(name, hip, ankle, foot, bend); NEW.append(q); return name
def F(base, **o): d = copy.deepcopy(base); d.update(o); return d
P0 = dict(fr(PR, 0), root=(0, 0))                      # approved prone frame 0: on the back, head left in E, front up
SEAT = dict(fr(BCB0, 0), root=(0, 0))                   # approved seated frame (Back Control bottom 0), legs out
LIE_ROT = tuple(P0['rot'])
BACK = (90, -LIE_ROT[1] - 1, LIE_ROT[2], True)       # mirrored + a quarter the other way: on his back, head toward the target (E: right); -1 px = pixel-identical to the W prone frame he landed in

# lying (rot 270 in E: upright forward -> up): knees pulled to the chest = ankles forward and up from the hip
tuckL = dict(ln=leg('gt-tuck-lie-n', (33, 44), (40, 47), 'toe30k', bend=-1), lf=leg('gt-tuck-lie-f', (31, 44), (38, 48), 'toe30k', bend=-1))
# seated, curled: knees up in front of the chest, feet flat near the seat
tuckS = dict(ln=leg('gt-tuck-sit-n', (33, 44), (43, 46), 'levelR', bend=-1), lf=leg('gt-tuck-sit-f', (31, 44), (41, 47), 'levelR', bend=-1))   # sitting: feet level with the seat, knees up
post = dict(an=band(30, 20), af=band(25, 15))           # hands posting on the mat behind the seat

frames = [
    F(P0, flip=True, rot=BACK, expr='squint'),                                    # 0 on his back, head toward the target
    F(P0, flip=True, rot=BACK, **tuckL, an=band(-20, -40), af=band(-25, -45), expr='squint'),  # 1 knees to the chest, arms hugging in
    F(SEAT, flip=True, **tuckS, **post, expr='squint'),              # 2 rocks up onto the seat, curled, facing away
    F(SEAT, flip=False, **tuckS, **post, expr='squint'),             # 3 pivots round on the seat to face the target
    F(P0, flip=False, **tuckL, an=band(-20, -40), af=band(-25, -45)),             # 4 lies back, knees still in
    F(P0, flip=False),                                                            # 5 the prone pose: head away, feet to the target
]
s = build(PR, 'groundTurn', frames, newPoses=NEW, status='E/W candidate v1 2026-12-16 (ground turn after a throw), awaiting user approval',
          intent=__doc__.split('usage')[0].strip(), clips={'rule': 'plays before the next action of a fighter left lying with his head toward his target; ends in prone',
          'groundTurn': {'frames': list(range(len(frames))), 'fps': 12, 'next': 'prone'}}, rmRule='per-frame step (screen px)')
s.pop('approved', None)
s['faceFlip'] = [bool(f.get('flip')) for f in frames]
s['cell'] = {'size': 96}
s['overlays']['noLagFrames'] = list(range(len(frames)))   # bob jumps 0 -> 14 when he sits up: lagged hair falls would float 14 px above the head
s['legs']['feet'] = dict(load(D + 'throwTomoeNageHit.json')['legs']['feet'], **s['legs'].get('feet', {}))   # the throw foot table (toe30k, levelR)
save(s, D + 'groundTurn.json'); print('groundTurn', len(frames))
