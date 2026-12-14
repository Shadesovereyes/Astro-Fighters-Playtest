"""S/N (front/back) views of the approved balance-sheet Muay Thai clips (Christopher 2026-12-11: S/N for approved standing
strikes only; the clinch knee stays E/W like every clinch pair). Machinery: boxing_sn.sn on the approved Muay Thai guard
front/back view (stances.frontal 'muayThaiGuard'), strikes_sn's leg poses for kicks and knees (lift = the reference trouser
leg risen toward the viewer, kick = band leg pose). Spins (mt_sheet.BACK): on the turn frame the S row shows his back
and the N row his front (the rows swap there, instead of every row taking the N figure).
Run: MOD=mt_sheet SN=mt_sn bash tools/sheet_pipeline_sn.sh <state>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import boxing_sn as B, strikes_sn, stances
from boxing_sn import L_HOOKLOAD, L_HOOK, L_HOOKTHRU, L_BACK, R_BACK, R_LOAD, LEAD, LEADBIG, REAR, REARBIG
strikes_sn.NEWLEGS.update({   # S poses (N mirrored), rows at body dy 0
    'tchamber-R': ((30, 39), (31, 34), (31, 41), 'sFoot'),    # rear teep chamber: knee up at the chest
    'teep-R': ((30, 39), (31, 36), (31, 40), 'sSole'),        # rear teep: sole pushed out at the viewer, leg foreshortened
    'lteep-L': ((34, 39), (34, 42), (34, 47), 'sSole'),       # lead leg teep to the thigh: sole low at the viewer
    'axeup-R': ((30, 39), (25, 29), (21, 17), 'sSole'),       # axe kick: straight leg raised high beside the head, heel above the head line
    'axedown-R': ((30, 39), (30, 37), (30, 43), 'sSole'),     # axe kick: heel driven down at the viewer
    'mthigh-R': ((30, 39), (37, 31), (46, 25), 'pointUR'),    # head-height roundhouse, shin across past the far side
    'hook-R': ((30, 39), (23, 27), (16, 18), 'sFoot'),        # spinning hook kick: leg swept out past the near side at head height, heel leading
    # v2 (2026-12-14): each knee its own entry path: Curved swings the thigh out wide first, Diagonal turns the trunk hard
    # across (S-turn2), Ti Khao Trong comes straight up (a band leg knee at the viewer hid behind the plum arms and shorts)
    'cwide-R': ((30, 39), (20, 36), (20, 44), 'sFoot'),       # curved knee load: thigh swung out wide to the near side, shin hanging
})
KICK_R = ['S-hikeR', 'bend2', 'S-kneeL', 'S-turn1', 'S-plantL']; KICK_R2 = ['S-hikeR', 'bend2', 'S-kneeL', 'S-turn2', 'S-plantL']; LIFT_R = ['S-hikeR1', 'bend1', 'S-plantL1']
KICK_L = ['bend2', 'S-kneeR', 'S-plantR']; LIFT_L = ['bend1', 'S-plantR1']
TIE = dict(R=(-20, None, 0.55, 'front'), L=(20, None, 0.55, 'front'))          # both hands reaching to the neck (plum)
PULL = dict(R=(-40, 170, 0.7, 'up'), L=(40, 190, 0.7, 'up'))                    # the head pulled down onto the knee
SN = {
 'mtShortHook': {1: dict(L=L_HOOKLOAD, tw=(0, 1, 1)), 2: dict(L=L_HOOK, tw=LEADBIG), 3: dict(L=L_HOOKTHRU, tw=LEADBIG), 4: dict(L=L_BACK, tw=(0, -1, 0))},
 'mtLongHook': {1: dict(R=(115, 60, 1, 'up'), tw=(0, -1, -1)), 2: dict(R=(110, 10, 1, 'up'), tw=(1, 1, 0)), 3: dict(R=(100, -100, 0.9, 'up'), tw=(2, 4, 3)),
                4: dict(R=(92, -115, 0.9, 'up'), tw=(2, 4, 3)), 5: dict(R=R_BACK, tw=(1, 1, 1))},
 'mtOverhand': {1: dict(R=(35, 170, 1, 'up'), tw=(0, -1, -1)), 2: dict(R=(150, 110, 0.85, 'up'), tw=(1, 1, 0)), 3: dict(R=(-140, -60, 0.75, 'up'), pdx={'R': 1}, tw=REARBIG),
                4: dict(R=(-135, -50, 0.75, 'up'), pdx={'R': 1}, tw=REARBIG), 5: dict(R=R_BACK, tw=(1, 1, 1))},
 'mtSpinBackfist': {1: dict(tw=(-1, -2, -1)), 2: dict(tw=(-2, -3, -2)), 3: dict(),   # 3: back to the camera (rows swap)
                    4: dict(R=(-95, -100, 0.85, 'up'), tw=(2, 3, 2)), 5: dict(R=(-95, -100, 0.85, 'up'), tw=(2, 3, 2)), 6: dict(R=(-90, -95, 0.85, 'up'), tw=(1, 2, 1)), 7: dict(R=R_BACK)},
 'mtRearTeep': {1: dict(kick=('R', 'tchamber-R'), var=LIFT_R), 2: dict(R=(30, 20, 1, 'up'), kick=('R', 'teep-R'), var=KICK_R[:3] + ['S-plantL']),
                3: dict(R=(30, 20, 1, 'up'), kick=('R', 'teep-R'), var=KICK_R[:3] + ['S-plantL']), 4: dict(kick=('R', 'tchamber-R'), var=LIFT_R)},
 'mtLegTeep': {1: dict(kick=('L', 'tchamber-L'), var=LIFT_L), 2: dict(L=(-70, 110, 0.9, 'up'), kick=('L', 'lteep-L'), var=KICK_L), 3: dict(L=(-70, 110, 0.9, 'up'), kick=('L', 'lteep-L'), var=KICK_L),
               4: dict(kick=('L', 'tchamber-L'), var=LIFT_L)},
 'mtAxeKick': {1: dict(lift=('R', 49), var=LIFT_R), 2: dict(R=(25, 30, 1, 'up'), kick=('R', 'axeup-R'), var=KICK_R), 3: dict(R=(25, 30, 1, 'up'), kick=('R', 'axeup-R'), var=KICK_R),
               4: dict(R=(25, 30, 1, 'up'), kick=('R', 'axedown-R'), var=KICK_R), 5: dict(R=(25, 30, 1, 'up'), kick=('R', 'axedown-R'), var=KICK_R), 6: dict(lift=('R', 48), var=LIFT_R)},
 'mtQuestionMark': {1: dict(lift=('R', 49), var=LIFT_R), 2: dict(lift=('R', 43), var=LIFT_R, tw=(0, -1, 0)), 3: dict(lift=('R', 43), var=LIFT_R, tw=(0, -1, 0)),   # chambered like a low kick
                    4: dict(R=(35, 60, 1, 'up'), lift=('R', 40), var=KICK_R, tw=(1, -1, -1)), 5: dict(R=(70, 60, 1, 'up'), L=(-40, 175, 1, 'up'), kick=('R', 'mthigh-R'), var=KICK_R2, tw=(1, 2, 2)),
                    6: dict(R=(70, 60, 1, 'up'), L=(-40, 175, 1, 'up'), kick=('R', 'mthigh-R'), var=KICK_R2, tw=(1, 2, 2)), 7: dict(R=(30, 70, 1, 'up'), lift=('R', 41), var=KICK_R)},
 'mtSpinHookKick': {1: dict(tw=(-1, -2, -1)), 2: dict(tw=(-2, -3, -2)), 3: dict(),
                    4: dict(lift=('R', 41), var=KICK_R), 5: dict(kick=('R', 'hook-R'), var=KICK_R2, tw=(-1, -2, -2)), 6: dict(kick=('R', 'hook-R'), var=KICK_R2, tw=(-1, -2, -2)),
                    7: dict(kick=('R', 'hook-R'), var=KICK_R2, tw=(-1, -2, -1)), 8: dict(lift=('R', 46), var=LIFT_R)},
 'mtDiagonalKnee': {1: dict(tw=(0, -1, 0)), 2: dict(L=(-40, 175, 0.9, 'up'), lift=('R', 46), var=LIFT_R), 3: dict(R=(-40, 200, 0.8, 'up'), L=(50, None, 0.55, 'front'), lift=('R', 41), var=['S-hikeR', 'bend2', 'S-kneeL', 'S-turn2', 'S-plantL'], tw=(2, 3, 2)),
                    4: dict(R=(-40, 200, 0.8, 'up'), L=(50, None, 0.55, 'front'), lift=('R', 41), var=['S-hikeR', 'bend2', 'S-kneeL', 'S-turn2', 'S-plantL'], tw=(2, 3, 2)), 5: dict(lift=('R', 48), var=LIFT_R)},
 'mtHorizontalKnee': {1: dict(L=(40, None, 0.6, 'front'), lift=('R', 49), var=LIFT_R), 2: dict(L=(40, None, 0.6, 'front'), R=(20, 40, 1, 'up'), lift=('R', 45), var=KICK_R, tw=(-1, -1, 0)),
                      3: dict(L=(45, None, 0.55, 'front'), R=(40, 30, 1, 'up'), lift=('R', 43), var=KICK_R2, tw=(2, 3, 1)), 4: dict(L=(45, None, 0.55, 'front'), R=(40, 30, 1, 'up'), lift=('R', 43), var=KICK_R2, tw=(2, 3, 1)),
                      5: dict(lift=('R', 48), var=LIFT_R)},
 'mtCurvedKnee': {1: TIE, 2: dict(TIE, kick=('R', 'cwide-R'), var=KICK_R, tw=(-1, -1, 0)), 3: dict(PULL, lift=('R', 42), var=KICK_R, tw=(-1, 1, 0)), 4: dict(PULL, lift=('R', 42), var=KICK_R, tw=(-1, 1, 0)),
                  5: dict(TIE, lift=('R', 48), var=LIFT_R)},
 'mtTiKhaoTrong': {1: TIE, 2: dict(TIE, lift=('R', 46), var=LIFT_R), 3: dict(PULL, lift=('R', 40), var=KICK_R, tw=(1, 1, 0)), 4: dict(PULL, lift=('R', 40), var=KICK_R, tw=(1, 1, 0)), 5: dict(lift=('R', 48), var=LIFT_R)},
 'mtFlyingKnee': {1: dict(TIE, lift=('R', 49), var=LIFT_R), 2: dict(TIE, lift=('R', 44), var=['air0'] + LIFT_R), 3: dict(PULL, lift=('R', 40), lift2=('L', 47), var=['air0', 'S-hikeR', 'S-turn1']),
                  4: dict(PULL, lift=('R', 40), var=['air0', 'S-hikeR', 'S-turn1']), 5: dict(lift=('R', 48), var=LIFT_R)},
 'mtSokNgad': {1: dict(R=(20, 160, 1, 'up'), tw=(0, -1, 0)), 2: dict(R=(20, 160, 1, 'up'), tw=(0, -1, 0)), 3: dict(R=(-30, 175, 0.7, 'up'), pdx={'R': 1}, tw=REAR), 4: dict(R=(-30, 175, 0.7, 'up'), pdx={'R': 1}, tw=REAR),
               5: dict(R=R_BACK, tw=(1, 1, 1))},   # rising elbow: the forearm straight up through the centre line, the point of the elbow at the chin
 'mtSokPung': {1: dict(R=(45, 200, 1, 'up'), tw=(0, -1, 0)), 2: dict(R=(-70, 140, 0.8, 'up'), pdx={'R': 1}, tw=REARBIG), 3: dict(R=(-72, 138, 0.8, 'up'), pdx={'R': 1}, tw=REARBIG), 4: dict(R=R_BACK, tw=(1, 1, 1))},
 'mtSokTong': {1: dict(R=(150, 195, 0.9, 'up'), tw=(0, -1, -1)), 2: dict(R=(165, 195, 0.9, 'up'), tw=(0, -1, -1)), 3: dict(R=(-150, 10, 0.8, 'up'), pdx={'R': 1}, tw=REAR), 4: dict(R=(-150, 10, 0.8, 'up'), pdx={'R': 1}, tw=REAR),
               5: dict(R=R_BACK, tw=(1, 1, 1))},   # downward elbow: raised high, the point chopped down on the crown
 'mtSokFan': {1: dict(R=(140, 200, 0.9, 'up'), tw=(0, -1, -1)), 2: dict(R=(140, 200, 0.9, 'up'), tw=(0, -1, -1)), 3: dict(R=(-115, 150, 0.8, 'up'), pdx={'R': 1}, tw=REARBIG), 4: dict(R=(-115, 150, 0.8, 'up'), pdx={'R': 1}, tw=REARBIG),
              5: dict(R=R_BACK, tw=(1, 1, 1))},   # slashing elbow: comes down diagonally across the face
 'mtSpinElbow': {1: dict(tw=(-1, -2, -1)), 2: dict(tw=(-2, -3, -2)), 3: dict(),
                 4: dict(R=(-90, 110, 0.8, 'up'), tw=REARBIG), 5: dict(R=(-90, 110, 0.8, 'up'), tw=REARBIG), 6: dict(R=(-85, 120, 0.8, 'up'), tw=REAR), 7: dict(R=R_BACK)},
 'mtStraightSpinElbow': {1: dict(tw=(-1, -2, -1)), 2: dict(tw=(-2, -3, -2)), 3: dict(),
                         4: dict(R=(-70, 175, 0.65, 'up'), tw=REARBIG), 5: dict(R=(-70, 175, 0.65, 'up'), tw=REARBIG), 6: dict(R=(-65, 175, 0.7, 'up'), tw=REAR), 7: dict(R=R_BACK)},
 'mtSokGlabFan': {1: dict(L=(-10, 200, 1, 'up'), tw=(0, 1, 0)), 2: dict(L=(-10, 200, 1, 'up'), tw=(0, 1, 0)), 3: dict(L=(165, 15, 0.8, 'up'), tw=LEADBIG), 4: dict(L=(165, 15, 0.8, 'up'), tw=LEADBIG),
                  5: dict(L=L_BACK, tw=(0, -1, 0))},   # reverse elbow: the lead elbow whips up and back over the shoulder
 'mtJumpingElbow': {1: dict(R=(-60, 200, 1, 'up'), lift=('R', 49), var=LIFT_R), 2: dict(R=(170, 195, 0.9, 'up'), lift=('R', 44), var=['air0'] + LIFT_R),
                    3: dict(R=(-150, 10, 0.8, 'up'), pdx={'R': 1}, lift=('R', 43), var=['air0', 'S-hikeR', 'S-turn1'], tw=REAR), 4: dict(R=(-150, 10, 0.8, 'up'), pdx={'R': 1}, lift=('R', 43), var=['air0', 'S-hikeR', 'S-turn1'], tw=REAR),
                    5: dict(R=R_BACK, tw=(1, 1, 1))},
}
for o in SN['mtFlyingKnee'].values(): o.pop('lift2', None)

def sn(state):
    import json
    from gen import load, save
    spec = load(B.D + state + '.json')
    if 'frontal' in spec:   # spin clips carry a frontal record for the back-to-camera frame: S/N replace it
        spec.pop('frontal'); save(spec, B.D + state + '.json')
    B.sn(state, SN[state], 'muayThaiGuard', stances.MT_N)

def swap(st, frames):
    """the turn frame: S shows his back (the N render), N his front (the S render); run after the gloves, so each glove
    is found on its own render. E/W rows are restored from HEAD afterwards"""
    import astro
    from PIL import Image
    d = astro.D + st + '/'; dirs = astro.load(astro.D + st + '.json')['directions']; rs, rn = dirs.index('S'), dirs.index('N')
    for n in sorted(os.listdir(d)):
        if not n.endswith('.png') or n == 'fx.png': continue
        im = Image.open(d + n).convert('RGBA')
        if im.height < 64 * len(dirs): continue
        for k in frames:
            cs = im.crop((k * 64, rs * 64, k * 64 + 64, rs * 64 + 64)); cn = im.crop((k * 64, rn * 64, k * 64 + 64, rn * 64 + 64))
            im.paste(cn, (k * 64, rs * 64)); im.paste(cs, (k * 64, rn * 64))
        im.save(d + n)
    print(st, 'turn frames: S <-> N swapped', frames)

def fx(state):
    import mt_sheet, astro
    if state in mt_sheet.BACK: astro.face_front = lambda st, frames: None   # swapped after the gloves (--restore)
    from gen import load
    dy = load(B.D + state + '.json')['bob']['dy']; pts = {}
    for k, o in SN[state].items():
        if 'kick' in o and o['kick'][1] in strikes_sn.NEWLEGS:
            ax, ay = strikes_sn.NEWLEGS[o['kick'][1]][1 if 'knee' in o['kick'][1] else 2]; pts[k] = (ax, ay + max(dy[k], 0) - 1)
        elif 'lift' in o:
            sd, hem = o['lift']; pts[k] = (strikes_sn.SOCK_X[('S', sd)] + 2, hem - 3)
    B.fx(state, 'mt_sheet', pts)

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')] or list(SN)
    for s in args:
        if '--restore' in sys.argv:
            import mt_sheet
            if s in mt_sheet.BACK: swap(s, mt_sheet.BACK[s])
            B.restore(s)
        elif '--fx' in sys.argv: fx(s)
        else: sn(s)
