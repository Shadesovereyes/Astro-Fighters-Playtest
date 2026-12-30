"""S/N (front/back) views of the approved balance-sheet Karate clips (ruling 2026-12-11: approved standing strikes get S/N
views). Machinery: boxing_sn.sn on the approved karateGuard front/back view (rear fist at the hip, lead fist out in front),
strikes_sn leg poses for the kicks. What must read as Karate from the front: the striking hand comes from the hip and the
other fist snaps back to the hip as it lands (hikite), blocks show the forearm, kicks fold back to the chamber.
Spins (ka_sheet.BACK): S and N swap on the turn frame; the back kicks also show his back to the target while the leg is out,
so those frames (TURNED) swap too: S sees his back, with the foot coming at the viewer past the hip.
Frame numbers are the spec's (before smear --insert).
Run: bash tools/ka_sn_pipeline.sh <state> [...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import boxing_sn as B, strikes_sn, stances, mt_sn as M
from boxing_sn import LEAD, LEADBIG, REAR, REARBIG
strikes_sn.NEWLEGS.update({   # S poses (N mirrored), rows at body dy 0
    'kfront-R': ((30, 39), (31, 34), (31, 36), 'sSole'),      # front kick: sole at the viewer, stomach height
    'kjump-R': ((30, 39), (31, 30), (31, 29), 'sSole'),       # jumping front kick: sole at the viewer, face height
    'kround-R': ((30, 39), (37, 31), (46, 24), 'pointUR'),    # head roundhouse, shin across past the far side
    'kbandal-R': ((30, 39), (36, 37), (45, 33), 'pointUR'),   # ribs, on the 45 degree line
    'kgedan-R': ((30, 39), (36, 42), (44, 48), 'sFoot'),      # thigh, shin chopping down across
    'kcres-R': ((30, 39), (24, 29), (22, 19), 'sSole'),       # crescent: the foot upright, swinging in at head height
    'kcreslo-R': ((30, 39), (22, 37), (17, 30), 'sFoot'),     # crescent: going up on the near side
    'kcresdn-R': ((30, 39), (37, 38), (42, 44), 'sSole'),     # crescent: travelling down the far side
    'kstomp-R': ((30, 40), (31, 47), (32, 55), 'sSole'),      # stomp: heel on the foot in front
    'kjoint-R': ((30, 39), (32, 42), (33, 46), 'sSole'),      # joint kick: edge of the foot at knee height
    'kfly-R': ((30, 39), (32, 36), (33, 35), 'sSole'),        # flying side kick: sole at the viewer, chest height
    'klow-R': ((30, 39), (29, 45), (28, 51), 'sFoot'),        # foot leaving or reaching the floor (the guard's rear foot stands 4 rows higher, so mt_sn's hem lift leaves a gap here)
    'khigh-R': ((30, 39), (27, 35), (26, 43), 'sFoot'),       # side chamber: knee up and out, shin hanging
    'kknee-R': ((30, 39), (31, 32), (31, 42), 'sFoot'),       # the knee itself driven at the viewer
    # turned round: S render = the row that shows his front (target behind him): the leg goes away, only the bent thigh shows
    'kbackch-R': ((30, 39), (29, 45), (29, 49), 'sFoot'),
    'kback-R': ((30, 39), (29, 44), (29, 46), 'sFoot'), 'kbackhi-R': ((30, 39), (29, 43), (29, 45), 'sFoot'),
})
strikes_sn.NEWLEGS_N.update({'kbackch-R': ((34, 39), (35, 45), (35, 49), 'sFoot'), 'kback-R': ((34, 39), (33, 38), (33, 40), 'sSole'), 'kbackhi-R': ((34, 39), (33, 35), (33, 37), 'sSole')})
KICK, KICK2, LIFT = M.KICK_R, M.KICK_R2, M.LIFT_R
HIPR, HIPL = (14, -12, 0.85, 'up'), (-14, 12, 0.85, 'up')         # fists chambered at the hips
LG = (-68 + 136, None, 0.42, 'front')                             # the guard's lead fist
RS, LS = (-125, None, 0.4, 'front'), (125, None, 0.4, 'front')    # straight at the face
RB, LB = (-40, None, 0.5, 'front'), (40, None, 0.5, 'front')      # straight at the body
RHALF, LHALF = (-60, None, 0.55, 'front'), (60, None, 0.55, 'front')
def a(**kw): return kw
def hold(k, o, n=2): return {k + i: dict(o) for i in range(n)}
R1, L1 = {'R': 1}, {'L': -1}
SN = {
 'kaLeadPunch': {1: a(L=HIPL, tw=(0, 1, 0)), **hold(2, a(L=LS, R=HIPR, pdx=L1, tw=LEAD)), 4: a(L=LHALF)},
 'kaReversePunch': {1: a(L=LS, R=HIPR, tw=(0, -1, 0)), **hold(2, a(R=RS, L=HIPL, pdx=R1, tw=REARBIG), 3), 5: a(R=RHALF, L=LHALF, tw=(1, 1, 0))},
 'kaLungePunch': {1: a(L=LG, R=HIPR), 2: a(R=(35, -20, 0.95, 'up'), L=LG, kick=('R', 'klow-R'), var=['S-plantL1'], tw=(0, 1, 0)), **hold(3, a(R=RS, L=HIPL, pdx=R1, tw=REAR), 3), 6: a(R=RHALF, L=LHALF, kick=('R', 'klow-R'), var=['S-plantL1'])},
 'kaPalmHeel': {1: a(R=(35, -20, 0.9, 'up'), tw=(0, -1, 0)), **hold(2, a(R=(-140, None, 0.45, 'front'), L=HIPL, pdx=R1, tw=REAR)), 4: a(R=HIPR)},
 'kaSpearHand': {1: a(L=(60, None, 0.6, 'front'), R=(40, -10, 0.95, 'up'), tw=(0, -1, 0)), 2: a(L=(40, -60, 0.8, 'up'), R=(30, -30, 0.9, 'up')),
                 **hold(3, a(R=(-70, None, 0.45, 'front'), L=(-20, 70, 0.8, 'up'), pdx=R1, tw=REAR)), 5: a(R=HIPR)},
 'kaForeKnuckle': {1: a(L=LS), 2: a(L=LHALF, R=(10, 200, 0.8, 'up')), **hold(3, a(R=(-120, None, 0.42, 'front'), L=HIPL, pdx=R1, tw=REAR)), 5: a(R=HIPR)},
 'kaShortBody': {1: a(L=(-15, 170, 0.9, 'up')), 2: a(L=(-15, 170, 0.9, 'up'), R=(35, 10, 0.95, 'up'), tw=(0, -1, 0)),
                 **hold(3, a(R=(12, -70, 0.8, 'up'), L=HIPL, tw=REAR)), 5: a(R=HIPR)},
 'kaNagashi': {1: a(R=(25, 200, 0.9, 'up'), L=(-15, 160, 0.9, 'up'), tw=(0, -1, -2)), **hold(2, a(L=LS, R=(35, 190, 1, 'up'), pdx=L1, tw=(-1, -2, -3))), 4: a(L=LHALF)},
 'kaTobikomi': {1: a(L=HIPL), 2: a(L=LHALF, var=['air0']), **hold(3, a(L=LS, R=HIPR, pdx=L1, tw=LEADBIG, var=['air0'])), 5: a(L=LS)},
 'kaTsukkomi': {1: a(R=(35, 0, 0.95, 'up'), tw=(0, -1, 0)), **hold(2, a(R=RB, L=HIPL, pdx=R1, tw=REARBIG), 3), 5: a(R=HIPR, L=LHALF)},
 'kaEmpi': {1: a(L=LS), 2: a(L=LHALF, R=(40, 190, 0.9, 'up'), tw=(0, -1, 0)), **hold(3, a(R=(-75, 120, 0.8, 'up'), L=HIPL, pdx=R1, tw=REARBIG)), 5: a(R=HIPR)},
 'kaRisingPunch': {1: a(R=(20, 0, 1, 'up')), 2: a(R=(-20, -80, 0.8, 'up'), L=LHALF, tw=(1, 1, 0)), **hold(3, a(R=(-30, 188, 0.95, 'up'), L=HIPL, pdx=R1, tw=REAR)), 5: a(R=HIPR)},
 'kaHookPunch': {1: a(R=(40, 0, 1, 'up'), tw=(0, -1, 0)), 2: a(R=(60, -20, 0.95, 'up'), L=LHALF), **hold(3, a(R=(55, -92, 0.9, 'up'), L=HIPL, tw=REAR)), 5: a(R=HIPR)},
 'kaKnifeHand': {1: a(R=(100, 195, 1, 'up'), L=LG, tw=(0, -1, -1)), 2: a(R=(100, 195, 1, 'up'), L=LG, tw=(0, -1, -1)),
                 **hold(3, a(R=(95, -100, 0.95, 'up'), L=HIPL, tw=REARBIG)), 5: a(R=HIPR)},
 'kaRidgeHand': {1: a(R=(45, 30, 1, 'up'), tw=(0, -1, 0)), 2: a(R=(85, 75, 1, 'up'), tw=(0, -1, 0)), **hold(3, a(R=(125, -130, 0.95, 'up'), L=HIPL, tw=(2, 3, 1))), 5: a(R=HIPR)},
 'kaBackfist': {1: a(L=(-70, 80, 0.85, 'up'), tw=(0, 2, 0)), **hold(2, a(L=(-95, 185, 0.95, 'up'), tw=LEADBIG)), 4: a(L=(-70, 80, 0.85, 'up'), tw=(0, 1, 0))},
 'kaFrontKick': {1: a(kick=('R', 'klow-R'), var=LIFT), 2: a(kick=('R', 'tchamber-R'), var=KICK[:3] + ['S-plantL']), **hold(3, a(kick=('R', 'kfront-R'), var=KICK[:3] + ['S-plantL'])),
                 5: a(kick=('R', 'tchamber-R'), var=KICK[:3] + ['S-plantL']), 6: a(kick=('R', 'klow-R'), var=LIFT)},
 'kaRoundhouse': {1: a(kick=('R', 'klow-R'), var=LIFT), 2: a(kick=('R', 'khigh-R'), var=KICK, tw=(1, -1, -1)), **hold(3, a(R=(50, 40, 1, 'up'), kick=('R', 'kround-R'), var=KICK2, tw=(1, 2, 2))),
                  5: a(kick=('R', 'khigh-R'), var=KICK), 6: a(kick=('R', 'klow-R'), var=LIFT)},
 'kaGedanMawashi': {**hold(1, a(R=(20, 195, 1, 'up'), L=(-20, 165, 1, 'up'), kick=('R', 'khigh-R'), var=KICK)), **hold(3, a(R=(40, 25, 1, 'up'), L=(-20, 165, 1, 'up'), kick=('R', 'kgedan-R'), var=KICK2, tw=(1, 2, 1))), 5: a(kick=('R', 'klow-R'), var=LIFT)},
 'kaCrescent': {1: a(kick=('R', 'klow-R'), var=LIFT), 2: a(kick=('R', 'kcreslo-R'), var=KICK), **hold(3, a(kick=('R', 'kcres-R'), var=KICK, tw=(1, 1, 1))), 5: a(kick=('R', 'kcresdn-R'), var=KICK), 6: a(kick=('R', 'klow-R'), var=LIFT)},
 'kaBandal': {1: a(kick=('R', 'klow-R'), var=LIFT), **hold(2, a(R=(40, 25, 1, 'up'), kick=('R', 'kbandal-R'), var=KICK2, tw=(1, 1, 1))), 4: a(kick=('R', 'klow-R'), var=LIFT)},
 'kaAxeKick': {1: a(kick=('R', 'kcreslo-R'), var=KICK), **hold(2, a(kick=('R', 'axeup-R'), var=KICK)), **hold(4, a(kick=('R', 'kjump-R'), var=KICK)), 6: a(kick=('R', 'klow-R'), var=LIFT)},
 'kaStompKick': {**hold(1, a(kick=('R', 'khigh-R'), var=KICK)), **hold(3, a(kick=('R', 'kstomp-R'), var=['S-plantL1'])), 5: a(kick=('R', 'klow-R'), var=LIFT)},
 'kaJointKick': {1: a(kick=('R', 'klow-R'), var=LIFT), 2: a(kick=('R', 'chamber'), var=KICK, tw=(0, 1, 1)), **hold(3, a(kick=('R', 'kjoint-R'), var=KICK2, tw=(1, 2, 2))), 5: a(kick=('R', 'chamber'), var=KICK, tw=(0, 1, 1))},
 'kaKnee': {1: a(R=(-20, None, 0.55, 'front'), L=(20, None, 0.55, 'front')), 2: a(R=(-20, None, 0.55, 'front'), L=(20, None, 0.55, 'front'), kick=('R', 'klow-R'), var=LIFT),
            **hold(3, a(R=(30, 15, 1, 'up'), L=(-30, -15, 1, 'up'), kick=('R', 'kknee-R'), var=KICK, tw=(1, 1, 0))), 5: a(kick=('R', 'klow-R'), var=LIFT)},
 # turned kicks: poses below are for the row that sees the target side (see TURNED)
 'kaBackKick': {1: a(tw=(-1, -2, -1)), 2: a(kick=('R', 'kbackch-R'), var=LIFT), **hold(3, a(kick=('R', 'kback-R'), var=['S-hikeR', 'bend2', 'S-kneeL', 'S-plantL'])), 5: a(kick=('R', 'kbackch-R'), var=LIFT), 6: a(tw=(-1, -2, -1))},
 'kaSpinBackKick': {1: a(tw=(-2, -3, -2)), 2: a(), 3: a(kick=('R', 'kbackch-R'), var=['air0'] + LIFT), **hold(4, a(kick=('R', 'kbackhi-R'), var=['S-hikeR', 'bend2', 'S-kneeL', 'S-plantL']), 3), 7: a(kick=('R', 'kbackch-R'), var=LIFT)},
 'kaSpinHookKick': {k_: dict(o_) for k_, o_ in M.SN['mtSpinHookKick'].items()},
 'kaJumpFront': {1: a(R=HIPR, L=HIPL), 2: a(kick=('L', 'tchamber-L'), var=['air0', 'S-kneeR']), **hold(3, a(kick=('R', 'kjump-R'), kick2=('L', 'smair-L'), var=['air0'])), 5: a(R=HIPR)},
 'kaFlyingSide': {1: a(R=HIPR, L=HIPL), 2: a(kick=('R', 'chamber'), kick2=('L', 'smair-L'), var=['air0', 'S-turn1']), **hold(3, a(kick=('R', 'kfly-R'), kick2=('L', 'smair-L'), var=['air0', 'S-turn2'], tw=(1, 2, 2)), 3), 6: a(R=HIPR)},
 'kaTaiSabaki': {1: a(L=(-25, 175, 0.95, 'up'), tw=(-1, -2, -1)), **hold(2, a(L=(-15, 200, 0.95, 'up'), R=(25, -10, 0.95, 'up'), tw=(-2, -4, -3))), 4: a(L=LHALF, tw=(-1, -1, 0))},
 'kaIrimi': {1: a(R=(25, 195, 0.95, 'up'), L=LG, tw=(-1, -1, -1)), **hold(2, a(R=(25, 195, 0.95, 'up'), L=(90, None, 0.4, 'front'), pdx=L1, tw=LEADBIG)), 4: a(R=HIPR)},
 'kaBlocks': {1: a(R=(-20, -100, 0.8, 'up')), **hold(2, a(R=(75, -145, 1, 'up'), L=HIPL, tw=(1, 1, 0))), 4: a(R=(20, -160, 0.9, 'up'), L=LHALF),
              **hold(5, a(R=(10, 188, 0.95, 'up'), L=HIPL, tw=REAR)), 7: a(R=(-40, 150, 0.85, 'up'), tw=(0, -1, 0)), **hold(8, a(R=(-5, -25, 1, 'up'), L=HIPL, tw=REAR))},
 'kaCrescentParry': {1: a(R=(30, 20, 0.95, 'up'), L=(-60, 175, 1, 'up')), 2: a(R=(70, 100, 0.95, 'up'), L=(-70, -100, 0.95, 'up')), 3: a(R=(60, 175, 1, 'up'), L=(-30, -20, 0.95, 'up')),
                     **hold(4, a(R=(-110, None, 0.45, 'front'), L=(25, None, 0.6, 'front'), tw=(0, 1, 0)))},
}
for o_ in SN['kaSpinHookKick'].values():
    if 'lift' in o_: o_['kick'] = ('R', 'khigh-R' if o_.pop('lift')[1] < 44 else 'klow-R')
# the turned frames: his back is to the target, so the row that faces the viewer shows his back with the leg in front of it
# (kz 0 = the kicking leg behind the body in the S render, in front of it in the N render; the two rows are swapped after)
for s_, fr_ in (('kaBackKick', (2, 3, 4, 5)), ('kaSpinBackKick', (3, 4, 5, 6, 7))):
    for k_ in fr_:
        SN[s_][k_].update(R=(20, 195, 1, 'up'), L=(-20, 165, 1, 'up'))
        if 'kick' in SN[s_][k_]: SN[s_][k_]['kz'] = 0
TURNED = {'kaBackKick': [2, 3, 4, 5], 'kaSpinBackKick': [2, 3, 4, 5, 6, 7], 'kaSpinHookKick': [3]}

SOLE = {   # the sole at full extension, nearer the camera: authored, toes up. L/m/d = tones of each look's own footwear (bare skin where it has none)
 'up': ['..####..', '.#LLmL#.', '#LLLLLL#', '#LLLLLm#', '#mLLLmd#', '.#dmmd#.', '.#mLLm#.', '.#LLLm#.', '.#mLmd#.', '..####..'],
 'side': ['..#######..', '.#LLLmLLL#.', '#LLLLdmLLL#', '#mLLmddmLm#', '.#dmd##dd#.', '..###..##..']}
SOLE['down'] = SOLE['up'][::-1]
SOLES = {'kaFrontKick': (31, 35, 'up', 2), 'kaJumpFront': (31, 28, 'up', 2), 'kaFlyingSide': (32, 33, 'side', 3), 'kaJointKick': (33, 47, 'side', 2),
         'kaBackKick': (33, 38, 'down', 2), 'kaSpinBackKick': (33, 33, 'down', 3), 'kaAxeKick': (31, 28, 'up', 2), 'kaCrescent': (22, 15, 'up', 2)}   # centre x, y in the visible S row, art, frames held
LEGSWAP = {'kaLungePunch': (3, 4, 5)}   # the rear leg has stepped through and is now the front one: the legs mirrored below the belt

def shift(state, k):
    import ka_sheet as K
    return k + (1 if state in K.SMEAR and k >= K.CLIPS[state][1] else 0)

def post(state):
    """64 px sheets, after the swap: the sole at the viewer on the impact frames (row S), the stepped-through legs of the Lunge Punch"""
    import ka_sheet as K, astro
    from PIL import Image
    from collections import Counter
    d = B.D + state + '/'; dirs = astro.load(B.D + state + '.json')['directions']; rs = dirs.index('S'); rn = dirs.index('N'); act = K.CLIPS[state][1]
    if state not in SOLES and state not in LEGSWAP: return
    seat = Image.open(d + 'male-gi.png').convert('RGBA'); seat.load()
    for f in sorted(os.listdir(d)):
        if not f.endswith('.png') or f == 'fx.png': continue
        im = Image.open(d + f).convert('RGBA'); px = im.load()
        if state in SOLES:
            cx, cy, art, n = SOLES[state]; rows = SOLE[art]; x0 = cx - len(rows[0]) // 2; y0 = cy - len(rows) // 2
            if f == 'body.png': tone = {'L': (246, 163, 91, 255), 'm': (200, 120, 69, 255), 'd': (112, 36, 29, 255)}
            else:
                c = Counter(px[x, rs * 64 + y][:3] for y in range(59, 63) for x in range(64) if px[x, rs * 64 + y][3] and max(px[x, rs * 64 + y][:3]) > 12 and min(px[x, rs * 64 + y][:3]) < 165)
                tone = None
                if c:
                    b = c.most_common(1)[0][0]; t = lambda g, a: tuple(min(255, int(v * g + a)) for v in b) + (255,)
                    tone = {'L': t(1.7, 14), 'm': t(1.25, 4), 'd': t(0.75, 0)}
            for k in range(act, act + n):
                ox, oy = shift(state, k) * 64, rs * 64
                for j, r in enumerate(rows):
                    for i, ch in enumerate(r):
                        if ch != '.': px[ox + x0 + i, oy + y0 + j] = ((0, 0, 0, 255) if ch == '#' else tone[ch]) if tone else (0, 0, 0, 0)
        for k in LEGSWAP.get(state, ()):
            if f.startswith(('arms', 'boxing-gloves', 'thai-gloves', 'prajioud')) : continue
            for r in (rs, rn):
                dy = astro.load(B.D + state + '.json')['bob']['dy'][k]; X, Y = shift(state, k) * 64, r * 64; top = 41 + dy
                c = im.crop((X, Y + top, X + 64, Y + 64)).transpose(Image.FLIP_LEFT_RIGHT)
                bb = seat.crop((X, Y + top, X + 64, Y + top + 2)).getbbox(); sh = bb[0] + bb[2] - 64 if bb else 0   # mirrored about the middle of the seat
                im.paste(Image.new('RGBA', (64, 64 - top)), (X, Y + top)); im.paste(c.crop((max(0, -sh), 0, 64 - max(0, sh), 64 - top)), (X + max(0, sh), Y + top))
        im.save(d + f)

def sn(state):
    from gen import load, save
    spec = load(B.D + state + '.json')
    if 'frontal' in spec: spec.pop('frontal'); save(spec, B.D + state + '.json')
    spec['status'] = spec['status'].replace('S/N after approval', 'S/N approved by user 2026-12-30 12:53 ET (v1)'); save(spec, B.D + state + '.json')
    B.sn(state, SN[state], 'karateGuard', stances.CHAMBER_N if hasattr(stances, 'CHAMBER_N') else None)

def fx(state):
    """impact fx on row S: on the foot or knee for kicks, on the fist for hand strikes (a straight at the face lands over his chin)"""
    import ka_sheet, astro
    from PIL import Image
    from gen import load
    astro.face_front = lambda st, frames: None
    dy = load(B.D + state + '.json')['bob']['dy']; pts = {}; eyes = Image.open(B.D + state + '/brown-eyes.png').convert('RGBA'); hand0 = B.hand
    def hand(spec, d, k, side, layers):
        o = SN[state].get(k, {}).get(side)
        if d == 'S' and o and o[3] == 'front' and o[1] is None and o[2] <= 0.45 and abs(o[0]) > 90:
            bb = eyes.crop((k * 64, 0, k * 64 + 64, 64)).getbbox()
            if bb: return (bb[0] + bb[2]) // 2, bb[3] + 2
        return hand0(spec, d, k, side, layers)
    B.hand = hand
    act = ka_sheet.CLIPS[state][1]; spec = load(B.D + state + '.json')
    for k, o in SN[state].items():
        if state in SOLES and k >= act: pts[k] = SOLES[state][:2]
        elif 'kick' in o and o['kick'][1] in strikes_sn.NEWLEGS:
            q = strikes_sn.NEWLEGS[o['kick'][1]]; ax, ay = q[1 if 'knee' in o['kick'][1] else 2]; pts[k] = (ax, ay + max(dy[k], 0) - 1)
        elif state in ka_sheet.SMEAR and 'leg' not in ka_sheet.SMEAR[state][0]:
            lays = [Image.open(B.D + state + '/' + n).convert('RGBA') for n in ('arms.png', 'body.png')]
            pts[k] = hand(spec, 'S', k, 'L' if ka_sheet.SMEAR[state][0].startswith('far') else 'R', lays)
    B.fx(state, 'ka_sheet', pts)

def swap(state):
    """rows S <-> N on the turned frames, on the 64 px sheets after smear --insert (the in-between sits at the impact index)"""
    import ka_sheet as K
    act = K.CLIPS[state][1]; ins = state in K.SMEAR; fr = {k + (1 if ins and k >= act else 0) for k in TURNED[state]}
    if ins and act - 1 in TURNED[state]: fr.add(act)
    M.swap(state, sorted(fr))

def final(state):
    """last step (after widen): rows E and W pixel for pixel from HEAD, whatever the cell size; S/N timing, root height and
    events follow E"""
    import io, json, subprocess
    from PIL import Image
    R = strikes_sn.R; d = B.D + state + '/'; git = lambda f: subprocess.check_output(['git', '-C', R, 'show', 'HEAD:' + os.path.relpath(f, R)], stderr=subprocess.DEVNULL)
    h = json.loads(git(d + 'animation.json')); a = json.load(open(d + 'animation.json'))
    assert a['frames'] == h['frames'], (state, a['frames'], h['frames'])
    C = h['frameSize'][0]; old_rows = h['sheetLayout']['rows']; rows = a['sheetLayout']['rows']; n = 0
    for f in sorted(os.listdir(d)):
        if not f.endswith('.png'): continue
        try: old = Image.open(io.BytesIO(git(d + f))).convert('RGBA')
        except subprocess.CalledProcessError: print(state, 'not in HEAD:', f); continue
        new = Image.open(d + f).convert('RGBA'); assert new.size == (old.width, C * len(rows)), (state, f, new.size, old.size)
        for r in 'EW': new.paste(old.crop((0, old_rows.index(r) * C, old.width, old_rows.index(r) * C + C)), (0, rows.index(r) * C))
        new.save(d + f); n += 1
    rm = a.setdefault('rootMotion', {}); rm.update({q: h['rootMotion'][q] for q in 'EW'})
    for q in 'SN': rm[q] = [[0, y] for _, y in h['rootMotion']['E']]
    for q in 'EW':
        if q in h['events']: a['events'][q] = h['events'][q]
    a['clips'] = h['clips']
    json.dump(a, open(d + 'animation.json', 'w'), indent=2, ensure_ascii=False); print(state, 'E/W from HEAD on', n, 'sheets')

def fill(state):
    """rows S and N, belt to knee: bare skin showing inside a full outfit (gi, armours) where the crouch dropped its rows takes the
    nearest cloth pixel of the same sheet; an empty fx sheet is dropped"""
    import json
    from PIL import Image
    from seat_layers import seat_layers
    d = B.D + state + '/'; a = json.load(open(d + 'animation.json')); C = a['frameSize'][0]; ox, oy = a.get('cellOrigin', [0, 0]); rows = a['sheetLayout']['rows']; n = 0
    body = Image.open(d + 'body.png').convert('RGBA').load()
    if os.path.exists(d + 'fx.png') and not Image.open(d + 'fx.png').getbbox(): os.remove(d + 'fx.png')
    for f in seat_layers():
        im = Image.open(d + f).convert('RGBA'); src = im.copy().load(); px = im.load()
        for q in 'SN':
            for k in range(a['frames']):
                X, Y = k * C + ox, rows.index(q) * C + oy
                for y in range(38, 58):
                    for x in range(64):
                        b = body[X + x, Y + y]
                        if not b[3] or max(b[:3]) < 12 or min(b[:3]) > 165 or src[X + x, Y + y][3]: continue
                        c = [((i * i + j * j * 1.5), src[X + x + i, Y + y + j]) for j in range(-5, 6) for i in range(-5, 6) if 0 <= x + i < 64 and 30 < y + j < 60 and src[X + x + i, Y + y + j][3]
                             and max(src[X + x + i, Y + y + j][:3]) > 30 and not (src[X + x + i, Y + y + j][0] > 110 and max(src[X + x + i, Y + y + j][1:3]) < 40 and 'red' not in f)]
                        if c: px[X + x, Y + y] = min(c, key=lambda t: t[0])[1]; n += 1
        im.save(d + f)
    print(state, 'skin gaps filled', n)

if __name__ == '__main__':
    args = [x for x in sys.argv[1:] if not x.startswith('--')] or list(SN)
    for s in args:
        if '--swap' in sys.argv:
            if s in TURNED: swap(s)
            post(s)
        elif '--final' in sys.argv: final(s); fill(s)
        elif '--fill' in sys.argv: fill(s)
        elif '--fx' in sys.argv: fx(s)
        else: sn(s)
