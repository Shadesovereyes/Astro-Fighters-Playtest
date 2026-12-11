"""S/N (front/back) views of the approved balance-sheet Boxing clips (Christopher 2026-12-11: "animate the N and S views
of approved abilities before moving on to new ones. Grapples/takedowns do not need N and S views only standing strikes").

Same machinery as universal_sn.py / strikes_sn.py: the base is the approved boxing guard's S/N view (stances.frontal
'guard'), the strike frames override the frontal arms. R = the rear arm (E's near arm, the viewer's left in S),
L = the lead arm (E's far arm). Arm = (upper-arm angle, forearm angle or None, scale, fist); angles from straight down,
positive turns toward screen left in S (outward for R, inward for L). tw = (pelvis, shoulders, head) twist.
The target is toward the viewer in S and away in N: straights come at the viewer foreshortened from the centre line,
hooks swing the elbow out to shoulder height and the forearm back across, uppercuts and shovels rise close to the body,
the overhand comes over the top and chops down across the face.
Frames are the spec's (before smear --insert), so the pipeline's inserted in-between copies frame k-1 in S/N.
Run per state: tools/sheet_pipeline_sn.sh <state> (MOD=boxing_sheet SN=boxing_sn)."""
import sys, os, math, json, subprocess, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import universal_sn as U
import strikes_sn, stances
from gen import load, save
R_, D = strikes_sn.R, strikes_sn.D
G = stances.GA
JAB = (80, None, 0.3, 'front'); LONGJAB = (80, None, 0.25, 'front'); UPJAB = (115, None, 0.35, 'front'); BODYJAB = (25, None, 0.6, 'front')   # the glove at the viewer covers the chin (body: the belly)
CROSS = (-80, None, 0.3, 'front')
L_BACK = (-15, 170, 0.95, 'up'); R_LOAD = (18, 192, 1, 'up'); R_BACK = (15, 190, 0.95, 'up')
L_HOOKLOAD = (-55, 160, 0.95, 'up'); L_HOOK = (-100, 95, 0.9, 'up', 4); L_HOOKTHRU = (-95, 105, 0.9, 'up', 4)   # elbow up and out at shoulder height, forearm back across: the glove lands in front of the chin
R_HOOKLOAD = (55, 200, 0.95, 'up'); R_HOOK = (100, -95, 0.9, 'up', 4); R_HOOKTHRU = (95, -105, 0.9, 'up', 4)
LEAD = (-1, -2, -1); LEADBIG = (-2, -3, -2); REAR = (2, 3, 2); REARBIG = (2, 4, 2)
SN = {
 # straights: the lead hand shoots at the viewer from the centre line, the rear glove stays at the chin
 'boxJab': {1: dict(L=(70, None, 0.45, 'front'), tw=(0, -1, 0)), 2: dict(L=JAB, pdx={'L': -1}, tw=LEAD), 3: dict(L=JAB, pdx={'L': -1}, tw=LEAD), 4: dict(L=L_BACK, tw=(0, -1, 0))},
 'boxDoubleJab': {1: dict(L=JAB, pdx={'L': -1}, tw=LEAD), 2: dict(L=(70, None, 0.45, 'front'), tw=(0, -1, 0)), 3: dict(L=(75, None, 0.38, 'front'), tw=LEAD),
                  4: dict(L=JAB, pdx={'L': -1}, tw=LEADBIG), 5: dict(L=JAB, pdx={'L': -1}, tw=LEADBIG), 6: dict(L=L_BACK, tw=(0, -1, 0))},
 'boxStepInJab': {1: dict(L=(65, None, 0.5, 'front'), tw=(0, -1, 0)), 2: dict(L=(75, None, 0.38, 'front'), tw=LEAD), 3: dict(L=JAB, pdx={'L': -1}, tw=LEADBIG),
                  4: dict(L=JAB, pdx={'L': -1}, tw=LEADBIG), 5: dict(L=L_BACK, tw=(0, -1, 0))},
 'boxLongJab': {1: dict(L=(75, None, 0.38, 'front'), tw=LEAD), 2: dict(L=LONGJAB, pdx={'L': -2}, tw=LEADBIG), 3: dict(L=LONGJAB, pdx={'L': -2}, tw=LEADBIG), 4: dict(L=L_BACK, tw=(0, -1, 0))},
 'boxUpJab': {1: dict(L=(-30, 150, 0.9, 'up'), tw=(0, -1, 0)), 2: dict(L=(95, None, 0.6, 'front'), tw=LEAD),   # dips low, then the jab rises under the guard
              3: dict(L=UPJAB, pdx={'L': -1}, tw=LEADBIG), 4: dict(L=UPJAB, pdx={'L': -1}, tw=LEADBIG), 5: dict(L=L_BACK, tw=(0, -1, 0))},
 'boxBodyJab': {1: dict(L=(30, None, 0.7, 'front'), tw=(0, -1, 0)), 2: dict(L=BODYJAB, pdx={'L': -1}, tw=LEAD), 3: dict(L=BODYJAB, pdx={'L': -1}, tw=LEAD), 4: dict(L=L_BACK, tw=(0, -1, 0))},
 'boxCross': {1: dict(R=R_LOAD, tw=(0, -1, 0)), 2: dict(R=CROSS, pdx={'R': 1}, tw=REAR), 3: dict(R=CROSS, pdx={'R': 1}, tw=REAR), 4: dict(R=R_BACK, tw=(1, 1, 1))},
 'boxPullCounter': {1: dict(L=(-25, 150, 0.9, 'up'), tw=(-1, -1, 0)), 2: dict(L=(-25, 150, 0.9, 'up'), tw=(-1, -2, -1)),   # leans back off the jab, lead hand catching low
                    3: dict(R=CROSS, pdx={'R': 1}, tw=REARBIG), 4: dict(R=CROSS, pdx={'R': 1}, tw=REARBIG), 5: dict(R=R_BACK, tw=(1, 1, 1))},
 'boxCrossCounter': {1: dict(L=(75, None, 0.38, 'front'), tw=(0, -1, -1)),   # lead hand pawing out to meet the jab, head slipping
                     2: dict(R=(-105, None, 0.35, 'front'), pdx={'R': 1}, tw=REARBIG), 3: dict(R=(-105, None, 0.35, 'front'), pdx={'R': 1}, tw=REARBIG),
                     4: dict(R=R_BACK, L=L_BACK, tw=(1, 1, 1))},   # the cross comes over the top of the lead arm
 # hooks: the elbow swings out to shoulder height, the forearm comes back across in front
 'boxLeadHook': {1: dict(L=L_HOOKLOAD, tw=(0, 1, 1)), 2: dict(L=L_HOOK, tw=LEADBIG), 3: dict(L=L_HOOKTHRU, tw=LEADBIG), 4: dict(L=L_BACK, tw=(0, -1, 0))},
 'boxCheckHook': {1: dict(L=L_HOOKLOAD, tw=(0, 1, 1)), 2: dict(L=L_HOOK, tw=(-2, -4, -2)), 3: dict(L=L_HOOKTHRU, tw=(-2, -4, -2)), 4: dict(L=L_BACK, tw=(-1, -2, -1))},
 'boxPivotHook': {1: dict(L=L_HOOKLOAD, tw=(0, 1, 1)), 2: dict(L=(-80, 170, 0.95, 'up'), tw=(-1, -1, -1)), 3: dict(L=L_HOOK, tw=(-3, -4, -2)), 4: dict(L=L_HOOKTHRU, tw=(-3, -4, -2)),
                  5: dict(L=L_BACK, tw=(-1, -1, 0))},
 'boxRearHook': {1: dict(R=R_HOOKLOAD, tw=(0, -1, -1)), 2: dict(R=(80, 190, 0.95, 'up'), tw=(1, 2, 1)), 3: dict(R=R_HOOK, tw=REARBIG), 4: dict(R=R_HOOKTHRU, tw=REARBIG), 5: dict(R=R_BACK, tw=(1, 1, 1))},
 'boxLoopingHook': {1: dict(R=(115, 60, 1, 'up'), tw=(0, -1, -1)), 2: dict(R=(110, 10, 1, 'up'), tw=(1, 1, 0)),   # wide loop out and round
                    3: dict(R=(100, -100, 0.9, 'up'), tw=(2, 4, 3)), 4: dict(R=(92, -115, 0.9, 'up'), tw=(2, 4, 3)), 5: dict(R=R_BACK, tw=(1, 1, 1))},
 # to the body: low, close, rising
 'boxShovelHook': {1: dict(L=(-35, -20, 1, 'up'), tw=(0, 1, 0)), 2: dict(L=(-55, 150, 0.85, 'up'), tw=LEAD), 3: dict(L=(-55, 150, 0.85, 'up'), tw=LEAD), 4: dict(L=L_BACK, tw=(0, -1, 0))},
 'boxBodyRip': {1: dict(R=(35, 20, 1, 'up'), tw=(0, -1, 0)), 2: dict(R=(70, -20, 0.95, 'up'), tw=(1, 2, 1)), 3: dict(R=(70, -45, 0.85, 'up'), tw=REAR), 4: dict(R=(70, -45, 0.85, 'up'), tw=REAR),
                5: dict(R=R_BACK, tw=(1, 1, 1))},
 # over the top: the rear fist rises high and chops down across the face
 'boxOverhand': {1: dict(R=(35, 170, 1, 'up'), tw=(0, -1, -1)), 2: dict(R=(150, 110, 0.85, 'up'), tw=(1, 1, 0)), 3: dict(R=(-140, -60, 0.75, 'up'), pdx={'R': 1}, tw=REARBIG),
                 4: dict(R=(-135, -50, 0.75, 'up'), pdx={'R': 1}, tw=REARBIG), 5: dict(R=R_BACK, tw=(1, 1, 1))},
 # Gazelle: deep crouch with the lead fist low, springs up into a rising lead hook
 'boxGazellePunch': {1: dict(L=(-35, 20, 1, 'up'), tw=(0, 1, 0)), 2: dict(L=(-60, 150, 0.95, 'up'), tw=LEAD), 3: dict(L=(-100, 135, 0.8, 'up'), tw=LEADBIG),
                     4: dict(L=(-100, 135, 0.8, 'up'), tw=LEADBIG), 5: dict(L=L_BACK, tw=(0, -1, 0))},
}

def sn(state):
    """the freshly built E/W spec (boxing_sheet.py) + the S/N frontal views"""
    spec = load(D + state + '.json')
    assert 'frontal' not in spec, 'rebuild the E/W spec first (boxing_sheet.py %s)' % state
    spec = stances.frontal('guard', spec); fr = spec['frontal']; F = spec['frames']
    hb = spec['bob'].get('head') or spec['bob']['dy']
    if min(hb) < 0:   # a jump lifts the body above the guard: the front/back head stays at row 0 (the afro's top row), as universal_sn
        for d in ('S', 'N'):
            v = fr['views'][d]; h0 = v.get('headDy') or 0
            v['headDy'] = [(h0[k] if isinstance(h0, list) else h0) + max(0, -hb[k]) for k in range(F)]
    for d in ('S', 'N'):
        v = fr['views'][d]; ab = v['armBand']; sg = 1 if d == 'S' else -1
        for k, o in SN[state].items():
            for sd in 'RL':
                t = o.get('N' + sd) if d == 'N' and ('N' + sd) in o else (o.get(sd) if d == 'S' else (strikes_sn.mirror_arm(o[sd]) if sd in o else None))
                if t is None: continue
                if d == 'N' and o.get(sd) in (L_BACK, R_BACK, R_LOAD): t = stances.GN[sd]   # settling back into the guard: from behind, upper arms only (no glove popping over the shoulder)
                elif d == 'N' and 'N' + sd not in o and o[sd][3] == 'front' and o[sd][1] is None: t = (15 if sd == 'R' else -15, None, 1, 'up')   # a straight thrown away from the viewer: only the upper arm shows, the glove hidden in front of him (as the approved Muay Thai jab N)
                a, e, sc, fist, *eat = t; b = ab[sd]
                if d == 'N' and sd in o and not (o[sd][1] is not None and ((10 < o[sd][1] % 360 < 170) if sd == 'R' else (190 < o[sd][1] % 360 < 350))): e = None; sc = 1   # upper arm only (showTo below)
                b['angle'][k] = a; b['scale'][k] = sc; b['fist'][k] = fist
                b['elbow'][k] = {'at': eat[0] if eat else 7, 'angle': e} if e is not None else None
                if d == 'N':   # from behind a glove in front of the torso or face is hidden: upper arm only, unless the forearm swings out wide past the body
                    se = o[sd][1] if sd in o else None
                    wide = se is not None and ((10 < se % 360 < 170) if sd == 'R' else (190 < se % 360 < 350))
                    sh = b.get('showTo'); sh = sh if isinstance(sh, list) else [sh] * F
                    sh[k] = None if wide else 7; b['showTo'] = sh
                if 'pdx' in o and sd in o['pdx']: b['pivotDx'][k] = sg * o['pdx'][sd]
            if 'tw' in o:
                for i, part in enumerate(('pelvis', 'shoulders', 'head')): v['twist'][part][k] += sg * o['tw'][i]
                for sd in 'RL': v['hipDx'][sd][k] += sg * o['tw'][0]
    if any(o.get(sd, (0, 0, 0, ''))[3] == 'front' for o in SN[state].values() for sd in 'RL'):   # a fist at the viewer, knuckles on (the approved karate S fist); the glove is drawn over it
        spec['arms']['band']['fistFront'] = {'use': 'fist seen knuckles-on, punched toward the viewer (S view)', 'anchor': [2, 2], 'rows': ['.mLm.', 'mLLLm', 'mLLLs', 'sLLms', '.sDs.']}
    spec['status'] = spec['status'].replace('S/N to author', 'S/N CANDIDATE 2026-12-11 (v1)')
    save(spec, D + state + '.json'); print(state, 'S/N', F, 'frames')

def hand(spec, d, k, side, layers):
    """the side's hand centre in view d, frame k (band geometry), snapped to the nearest coloured arm pixel"""
    ab = spec['frontal']['views'][d]['armBand'][side]; at = lambda v: v[k] if isinstance(v, list) else v
    sc = at(ab['scale']) or 1; el = at(ab['elbow']); a = math.radians(at(ab['angle'])); px, py = ab['pivot']
    px += at(ab.get('pivotDx') or 0) or 0
    dy = (spec['bob'].get('arms') or spec['bob']['dy'])[k]
    u0 = (el['at'] if el else 12) * sc; x = px - math.sin(a) * u0; y = py + dy + math.cos(a) * u0
    if el: e = math.radians(el['angle']); x -= math.sin(e) * (12 - el['at']) * sc; y += math.cos(e) * (12 - el['at']) * sc
    row = ('S', 'E', 'N', 'W').index(d); best = None
    for img in layers:
        for yy in range(int(y) - 4, int(y) + 5):
            for xx in range(int(x) - 4, int(x) + 5):
                if 0 <= xx < 64 and 0 <= yy < 64:
                    q = img.getpixel((k * 64 + xx, row * 64 + yy))
                    if q[3] == 255 and q[:3] != (0, 0, 0) and (best is None or (xx - x) ** 2 + (yy - y) ** 2 < best[0]): best = ((xx - x) ** 2 + (yy - y) ** 2, xx, yy)
    return (best[1], best[2]) if best else (round(x), round(y))

def fx(state):
    """the clip's impact splashes (astro anchored table) on rows S and N at the striking glove: in S on the glove (the
    target is toward the viewer), in N only where it shows outside the figure (the target is beyond him)"""
    from PIL import Image
    import astro, boxing_sheet   # noqa: registers the clips
    d = D + state + '/'; spec = load(D + state + '.json'); f = d + 'fx.png'
    lays = [Image.open(d + n).convert('RGBA') for n in ('body.png', 'arms.png', 'male-gi.png') if os.path.exists(d + n)]
    out = Image.open(f).convert('RGBA') if os.path.exists(f) else Image.new('RGBA', lays[0].size)
    if out.height < 256: n4 = Image.new('RGBA', (out.width, 256)); n4.paste(out.crop((0, 0, out.width, 64)), (0, 64)); n4.paste(out.crop((0, 64, out.width, 128)), (0, 192)); out = n4
    for row in (0, 2): out.paste(Image.new('RGBA', (out.width, 64)), (0, row * 64))
    hexc = lambda c: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)
    for k, items in (astro.CLIPS[state][6].get('anchored') or {}).items():
        for name, an, dx, dy, *_ in items:
            side = 'L' if an == 'farhand' else 'R'; pat = astro.NPAT[name]; h, w = len(pat), len(pat[0])
            for row, v in ((0, 'S'),):   # N: the contact is in front of him, hidden by his back
                hx, hy = hand(spec, v, k, side, lays[1:2] + lays[:1])
                x0 = hx - (w - 1) // 2; y0 = hy + (dy if dy < 0 else 0) - (h - 1) // 2
                for yy, line in enumerate(pat):
                    for xx, ch in enumerate(line):
                        if ch == '.': continue
                        X, Y = x0 + xx, y0 + yy
                        if not (0 <= X < 64 and 0 <= Y < 64): continue
                        if v == 'N' and any(l.getpixel((k * 64 + X, row * 64 + Y))[3] for l in lays): continue
                        out.putpixel((k * 64 + X, row * 64 + Y), hexc(astro.NPAL[ch]))
    out.save(f); print(state, 'S/N fx', sorted(astro.CLIPS[state][6].get('anchored') or {}))

def restore(state):
    """the approved E/W pixels from HEAD into rows E and W of every 4-row sheet (S, E, N, W); a sheet HEAD lacks keeps its render"""
    strikes_sn.restore(state)
    a = json.load(open(D + state + '/animation.json'))
    h = json.loads(subprocess.check_output(['git', '-C', R_, 'show', 'HEAD:' + os.path.relpath(D + state + '/animation.json', R_)]))
    bad = [k for k in ('frames', 'clips') if a[k] != h[k]] + [dn for dn in ('E', 'W') if a['events'].get(dn) != h['events'].get(dn) or a.get('rootMotion', {}).get(dn) != h.get('rootMotion', {}).get(dn)]
    print(state, 'animation.json E/W', 'MATCH HEAD' if not bad else 'DIFFERS: %s' % bad)

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')] or list(SN)
    for s in args:
        if '--restore' in sys.argv: restore(s)
        elif '--fx' in sys.argv: fx(s)
        else: sn(s)
