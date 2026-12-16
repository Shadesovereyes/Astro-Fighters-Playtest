"""Seat fill for turned (bodyRotation != 0) frames, which seatfill.py / seat_check.py skip (Christopher 2026-12-16 on the
North-South top: "fix the seat"). On a chest-down or rotated figure the gi can leave the buttocks/hip uncovered beside the
belt: body pixels (skin, or the dark seat crease) showing with no outfit, arm or far-arm pixel over them.
For each seat layer (tools/seat_layers.py: the gi and the armours), every exposed non-outline body pixel within RADIUS px
of the gi's belt/sash (red) pixels (the waist, the same place in every outfit) is painted with the layer's nearest cloth colour (rgb sum > 420, never sash red,
never outline). Head, hands and feet are far from the belt and are left alone.
Then, in the same zone, on chest-down frames (the seat faces up): (2) a dip of 1-2 columns in the top edge of the seat
(the notch between buttock and thigh) is closed (outline on top, cloth under it), and (3) an interior near-black pixel
within 3 rows of the top edge that is not belt/hem outline (touches no sash red, no transparency, not in a horizontal run of 3+) is painted cloth (the
crease that read as a gap between the buttocks).
usage: python3 tools/rotseat.py <state> [frames, e.g. 7-14 or 0,2]      (all frames when omitted)
       python3 tools/rotseat.py --check <state> [frames]                 (report only; exit 1 if any pixel is exposed)"""
import sys, json
import numpy as np
from PIL import Image
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
from seat_layers import seat_layers, D

RADIUS = 8
def frames_arg(a, n):
    if not a: return list(range(n))
    out = []
    for part in a.split(','):
        lo, _, hi = part.partition('-'); out += list(range(int(lo), int(hi or lo) + 1))
    return out

def exposed(body, cover, k, row, C):
    s = np.s_[row * C:row * C + C, k * C:k * C + C]
    b = body[s]; ex = (b[..., 3] > 0) & ~cover[s]
    dark = (b[..., :3].astype(int).sum(-1) < 40)          # the body's own outline stays
    return ex & ~dark

def red_mask(a):
    r, g, bb, al = (a[..., i].astype(int) for i in range(4))
    return (al > 0) & (r > 110) & (g < 70) & (bb < 70)

def near(mask, r):
    out = np.zeros_like(mask); ys, xs = np.nonzero(mask)
    for y, x in zip(ys, xs): out[max(0, y - r):y + r + 1, max(0, x - r):x + r + 1] = True
    return out

def notch_crease(gs, bs, zone, red):
    """(2) notch in the top edge, (3) interior crease; gs is the outfit layer cell (edited in place), bs the body cell"""
    n = 0; H, W = gs.shape[:2]
    op = lambda y, x: 0 <= y < H and 0 <= x < W and (gs[y, x, 3] > 0 or bs[y, x, 3] > 0)
    rgb = gs[..., :3].astype(int)
    cloth = (gs[..., 3] > 0) & (rgb.sum(-1) > 420) & ~red
    def cloth_near(y, x):
        cy, cx = np.nonzero(cloth); j = np.argmin((cy - y) ** 2 + (cx - x) ** 2); return gs[cy[j], cx[j]].copy()
    xs = [x for x in range(W) if zone[:, x].any()]
    top = {x: next((y for y in range(H) if op(y, x)), None) for x in range(W)}
    for x in xs:
        for w in (1, 2):   # dip of width w: columns x..x+w-1 lower than both sides
            L, R = top.get(x - 1), top.get(x + w)
            cols = [top.get(x + i) for i in range(w)]
            if None in (L, R) or None in cols: continue
            lvl = max(L, R)
            if all(c > lvl for c in cols) and all(zone[c, x + i] or zone[min(H - 1, c + 1), x + i] for i, c in enumerate(cols)):
                blk = np.array([0, 0, 0, 255], np.uint8)
                for i, c in enumerate(cols):
                    xx = x + i; gs[lvl, xx] = blk; n += 1
                    for y in range(lvl + 1, c + 1):
                        gs[y, xx] = cloth_near(y, xx); n += 1
                    top[xx] = lvl
    dark = (gs[..., 3] > 0) & (rgb.sum(-1) < 40)
    for y, x in zip(*np.nonzero(dark & zone)):
        nb = [(y + dy, x + dx) for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1))]
        if any(not op(a, b) for a, b in nb): continue                       # silhouette outline
        if top.get(x) is None or y - top[x] > 3: continue                  # only the crease at the seat's surface (thigh/knee lines stay)
        if any(0 <= a < H and 0 <= b < W and red[a, b] for a, b in nb): continue   # belt outline
        run_ = sum(1 for d in (-2, -1, 1, 2) if 0 <= x + d < W and dark[y, x + d])
        if run_ >= 2: continue                                              # hem / seam line
        gs[y, x] = cloth_near(y, x); n += 1
    return n

def run(state, fr_arg=None, check=False):
    d = D + state + '/'; m = json.load(open(d + 'animation.json'))
    C = (m.get('frameSize') or [64, 64])[0]; spec = json.load(open(D + state + '.json')); n = spec['frames']
    rows = len(spec['directions'])
    L = lambda l: np.array(Image.open(d + l + '.png').convert('RGBA'))
    body = L('body'); cover = (L('arms')[..., 3] > 0) | (L('far-arm')[..., 3] > 0)
    bad = 0; SASH = red_mask(L('male-gi'))
    for lay in seat_layers():
        try: g = L(lay[:-4])
        except FileNotFoundError: continue
        changed = 0
        for row in range(rows):
            for k in frames_arg(fr_arg, n):
                s = np.s_[row * C:row * C + C, k * C:k * C + C]
                gs = g[s]; red = red_mask(gs); belt = SASH[s]
                if not belt.any(): continue
                zone = near(belt, RADIUS)
                if not check and (spec.get('bodyRotation') or {'angle': [0] * n})['angle'][k] in (90, 270):
                    changed += notch_crease(gs, body[s], zone, red)
                ex = exposed(body, cover | (g[..., 3] > 0), k, row, C) & zone
                if not ex.any(): continue
                if check: bad += int(ex.sum()); print(f'SEAT {state} {lay} frame {k} row {row}: {int(ex.sum())} px exposed'); continue
                rgb = gs[..., :3].astype(int)
                cloth = (gs[..., 3] > 0) & (rgb.sum(-1) > 420) & ~red
                cy, cx = np.nonzero(cloth)
                if not len(cy): continue
                for y, x in zip(*np.nonzero(ex)):
                    j = np.argmin((cy - y) ** 2 + (cx - x) ** 2)
                    gs[y, x] = gs[cy[j], cx[j]]; changed += 1
                g[s] = gs
        if changed and not check: Image.fromarray(g).save(d + lay); print(f'{state} {lay}: {changed} px filled')
    return bad

if __name__ == '__main__':
    a = sys.argv[1:]; chk = a[0] == '--check'
    if chk: a = a[1:]
    b = run(a[0], a[1] if len(a) > 1 else None, chk)
    sys.exit(1 if chk and b else 0)
