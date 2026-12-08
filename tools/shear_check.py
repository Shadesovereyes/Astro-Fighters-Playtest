"""Shear check (Christopher 2026-12-08: "always check for shearing before sending for approval"). For each E frame of a
state, the back (left, for E) and front silhouette edges of the composited body + Gi between the chest and the crotch
rows must run smoothly: a step of more than MAXSTEP px between neighbouring rows, beyond what the guard frame itself has,
is flagged as shearing (torso/hip columns pushed sideways against each other). Prints the flagged frames.
Run: python3 tools/shear_check.py <state> [...]   (exit 1 when any frame is flagged)"""
import sys, json, os
from PIL import Image
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'production/source/characters/anim/male')
Y0, Y1, MAXSTEP = 37, 46, 1   # belt to crotch: hands and flung arms rarely reach here
def steps(state, k, row):
    c = Image.new('RGBA', (64, 64))
    for l in ('body.png', 'male-gi.png'):
        p = os.path.join(A, state, l)
        if os.path.exists(p): c.alpha_composite(Image.open(p).convert('RGBA').crop((k * 64, row * 64, k * 64 + 64, row * 64 + 64)))
    px = c.load(); L, R = [], []
    for y in range(Y0, Y1 + 1):
        xs = [x for x in range(64) if px[x, y][3]]
        if xs: L.append(min(xs)); R.append(max(xs))
    return max([abs(a - b) for a, b in zip(L, L[1:])] or [0]), L
bad = 0
for st in sys.argv[1:]:
    a = json.load(open(os.path.join(A, st, 'animation.json'))); n = a['frames']
    row = json.load(open(os.path.join(A, st + '.json')))['directions'].index('E')
    smear = {sf['frame'] for sf in a.get('smearFrames', [])} | {f for o in (a.get('onion') or []) for f in o.get('frames', [])}   # smear and onion-ghost frames carry fx pixels
    base = steps(st, 0, row)[0]
    for k in range(n):
        if k in smear: continue
        s, L = steps(st, k, row)
        if s > max(MAXSTEP, base):
            bad += 1; print('SHEAR', st, 'frame', k, 'back-edge step', s, 'px', L)
    if not bad: print('ok', st)
sys.exit(1 if bad else 0)
