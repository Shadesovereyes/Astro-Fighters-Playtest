"""Foreshortening for punches thrown at the viewer in the S view (S/N v2, Christopher 2026-12-14 "make changes and
reevaluate"): the rig keeps every limb at one size, so a straight toward the camera only moved the glove to the chin.
Here the striking fist grows as it comes toward the viewer: at full extension (arm scale <= 0.4) 1.5x, part way
(<= 0.7) 1.25x. Every glove sheet ('*gloves*.png', near and far; gloves are overlays) is rescaled about its own centre; the leather is resampled (the bare fist is base geometry and stays as drawn: AGENTS.md, no resampling) and a fresh 1px outline drawn round it.
Run after hand_masks/glove_states/close_seams and before onion/smear (spec frame columns).
Usage: python3 tools/foreshorten.py <state> [module with the SN table, default boxing_sn]"""
import sys, os, json, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
import strikes_sn   # before gen: it puts the hex-sprites tools folder on the path
from gen import load
D = strikes_sn.D
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))

def factor(arm):
    if not arm or len(arm) < 4 or arm[3] != 'front' or arm[1] is not None: return None
    return 1.2 if arm[2] <= 0.4 else 1.25 if arm[2] <= 0.7 else None   # full extension: the glove is painted from the authored big fist (fistFrontBig) and grows a little more

def frames(table):
    """{(frame, side): (factor, lift)}: a straight to the head (arm raised past 60 deg) also rises 1px per 0.25 of
    growth, so the big glove covers the chin and mouth the way a punch at the lens covers the face"""
    out = {}
    for k, o in table.items():
        if factor(o.get('R')) and factor(o.get('L')): continue   # both hands out front: a plum tie or a two-hand push, not a punch
        for sd in 'RL':
            f = factor(o.get(sd))
            if f: out[(int(k), sd)] = (f, 0 if o[sd][2] <= 0.4 or abs(o[sd][0]) < 60 else -2)   # full extension: the raised arm already puts it at the chin
    return out

def comps(a, x0, y0):
    """the gloves of one 64x64 cell: 8-connected components of the coloured (non-outline) pixels, so two gloves whose
    outlines touch stay apart, each with the black outline pixels next to it"""
    seen = set(); out = []
    cell = a[y0:y0 + 64, x0:x0 + 64]
    op = (cell[:, :, 3] > 0) & cell[:, :, :3].any(axis=2)
    for y in range(64):
        for x in range(64):
            if op[y, x] and (x, y) not in seen:
                st = [(x, y)]; seen.add((x, y)); c = []
                while st:
                    p = st.pop(); c.append(p)
                    for dx in (-1, 0, 1):
                        for dy in (-1, 0, 1):
                            q = (p[0] + dx, p[1] + dy)
                            if 0 <= q[0] < 64 and 0 <= q[1] < 64 and op[q[1], q[0]] and q not in seen: seen.add(q); st.append(q)
                ol = {(p[0] + dx, p[1] + dy) for p in c for dx in (-1, 0, 1) for dy in (-1, 0, 1)}
                out.append(c + [q for q in ol if 0 <= q[0] < 64 and 0 <= q[1] < 64 and cell[q[1], q[0], 3] and not cell[q[1], q[0], :3].any()])
    return out

def grow(a, x0, y0, pts, f, clear=True, lift=0):
    """rescale the pixels pts (cell coords) about their centre by f: interior resampled, new 1px black outline"""
    col = {p: a[y0 + p[1], x0 + p[0]].copy() for p in pts}
    inner = {p for p, c in col.items() if c[:3].any()}
    if not inner: return
    xs = [p[0] for p in inner]; ys = [p[1] for p in inner]
    cx = (min(xs) + max(xs)) / 2; cy = (min(ys) + max(ys)) / 2
    hw = (max(xs) - min(xs)) / 2 * f + 1; hh = (max(ys) - min(ys)) / 2 * f + 1
    new = {}
    for y in range(int(cy - hh - 1), int(cy + hh + 2)):
        for x in range(int(cx - hw - 1), int(cx + hw + 2)):
            s = (round(cx + (x - cx) / f), round(cy + (y - cy) / f))
            if s in inner and 0 <= x < 64 and 0 <= y + lift < 64: new[(x, y + lift)] = col[s]
    if clear:
        for p in pts: a[y0 + p[1], x0 + p[0]] = 0
    for (x, y) in new:
        for dx, dy in N4:
            q = (x + dx, y + dy)
            if q not in new and 0 <= q[0] < 64 and 0 <= q[1] < 64: a[y0 + q[1], x0 + q[0]] = (0, 0, 0, 255)
    for (x, y), c in new.items(): a[y0 + y, x0 + x] = c

def run(state, mod='boxing_sn', table=None):
    M = importlib.import_module(mod)
    table = table if table is not None else M.SN[state]
    todo = frames(table) if not os.environ.get('LIMB', '').startswith('leg') else {}   # knees and kicks: the hands only reach
    if not todo: print(state, 'foreshorten: no straights at the viewer'); return
    import boxing_sn
    d = D + state + '/'; spec = load(D + state + '.json'); anim = json.load(open(d + 'animation.json'))
    row = anim['sheetLayout']['rows'].index('S')
    lays = {n: np.array(Image.open(d + n).convert('RGBA')) for n in os.listdir(d) if 'gloves' in n and n.endswith('.png')}
    pil = [Image.open(d + n).convert('RGBA') for n in ('arms.png', 'body.png')]
    gloved = 0
    for (k, sd), (f, lift) in sorted(todo.items()):
        hx, hy = boxing_sn.hand(spec, 'S', k, sd, pil)
        x0, y0 = k * 64, row * 64
        for n, a in lays.items():   # the glove that left its guard spot (frame 0) on each glove sheet: the striking one
            cen = lambda c: (sum(p[0] for p in c) / len(c), sum(p[1] for p in c) / len(c))
            g0 = [cen(c) for c in comps(a, 0, y0) if len(c) > 8]
            cs = [c for c in comps(a, x0, y0) if len(c) > 8]
            if not cs or not g0: continue
            moved = lambda c: min((cen(c)[0] - gx) ** 2 + (cen(c)[1] - gy) ** 2 for gx, gy in g0)
            c = max(cs, key=moved) if len(cs) > 1 else cs[0]
            if len(cs) == 1 and min((p[0] - hx) ** 2 + (p[1] - hy) ** 2 for p in c) > 36: continue
            grow(a, x0, y0, c, f, lift=lift); gloved += 1
    for n, a in lays.items(): Image.fromarray(a).save(d + n)
    print(state, 'foreshorten', {'%d%s' % k: v for k, v in sorted(todo.items())}, 'gloves', gloved)

if __name__ == '__main__':
    run(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'boxing_sn')
