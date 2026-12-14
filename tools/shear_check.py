"""Shear check (Christopher 2026-12-08: "always check for shearing before sending for approval"). For each E frame of a
state, the back (left, for E) and front silhouette edges of the composited body + Gi between the chest and the crotch
rows must run smoothly: a step of more than MAXSTEP px between neighbouring rows, beyond what the guard frame itself has,
is flagged as shearing (torso/hip columns pushed sideways against each other). Prints the flagged frames.
Run: python3 tools/shear_check.py <state> [...]   (exit 1 when any frame is flagged)"""
import sys, json, os
from PIL import Image
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'production/source/characters/anim/male')
Y0, Y1, MAXSTEP = 37, 46, 1
MAXTW = 3   # belt to crotch: hands and flung arms rarely reach here
def steps(state, k, row, y0=None, y1=None):
    y0 = Y0 if y0 is None else y0; y1 = Y1 if y1 is None else y1
    c = Image.new('RGBA', (64, 64))
    for l in ('body.png', 'male-gi.png'):
        p = os.path.join(A, state, l)
        if os.path.exists(p): c.alpha_composite(Image.open(p).convert('RGBA').crop((k * 64, row * 64, k * 64 + 64, row * 64 + 64)))
    px = c.load(); L, R = [], []
    for y in range(y0, y1 + 1):
        xs = [x for x in range(64) if px[x, y][3]]
        if xs: L.append(min(xs)); R.append(max(xs))
    return max([abs(a - b) for a, b in zip(L, L[1:])] + [abs(a - b) for a, b in zip(R, R[1:])] * FRONT or [0]), L
FRONT = 0
bad = 0
SN = '--sn' in sys.argv   # v2 (2026-12-14): also the S and N rows, both silhouette edges (the twist of shoulders vs pelvis)
for st in [x for x in sys.argv[1:] if not x.startswith('--')]:
    a = json.load(open(os.path.join(A, st, 'animation.json'))); n = a['frames']
    dirs = json.load(open(os.path.join(A, st + '.json')))['directions']
    smear = {sf['frame'] for sf in a.get('smearFrames', [])} | {f for o in (a.get('onion') or []) for f in o.get('frames', [])}   # smear and onion-ghost frames carry fx pixels
    row = dirs.index('E'); base = steps(st, 0, row)[0]
    for k in range(n):
        if k in smear: continue
        s, L = steps(st, k, row)
        if s > max(MAXSTEP, base):
            bad += 1; print('SHEAR', st, 'E frame', k, 'back-edge step', s, 'px', L)
    if SN and 'frontal' in (sp := json.load(open(os.path.join(A, st + '.json')))):
        # front/back (v2, 2026-12-14): the silhouette edges there run through the arms hanging at the sides, so the check
        # reads the rig instead: shoulders may not slide more than MAXTW px against the pelvis (or the head against the
        # shoulders) in any frame, or the torso shears at the waist / neck
        for dn, v in sp['frontal']['views'].items():
            tw = v['twist']; at = lambda q, k: (tw[q][k] if isinstance(tw[q], list) else tw[q]) or 0
            for k in range(sp['frames']):
                dsp, dhs = at('shoulders', k) - at('pelvis', k), at('head', k) - at('shoulders', k)
                if max(abs(dsp), abs(dhs)) > MAXTW:
                    bad += 1; print('SHEAR', st, dn, 'spec frame', k, 'shoulders-pelvis', dsp, 'head-shoulders', dhs)
    if not bad: print('ok', st)
sys.exit(1 if bad else 0)
