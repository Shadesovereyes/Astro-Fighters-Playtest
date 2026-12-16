"""Close a dip in a turned fighter's top silhouette edge (Christopher 2026-12-16 Front Headlock v3 frame 2: "whats going on
with the seat of the pants here?": chest-down top, a 1 px notch between the seat and the small of the back by the belt).

usage: python3 tools/topnotch.py STATE FRAMES X0 X1 Y0 Y1      (96 px cell coords of the E row; FRAMES like 0-3 or 5,6)
For body + every seat layer (tools/seat_layers.py), per frame and per row (W mirrored): the top edge t(x) of the layer in
columns X0..X1 (rows Y0..Y1) is raised to the trapped-water level max(min t left, min t right); the new top pixel takes
the old outline colour, the rows under it the layer's own interior colour of that column; pinholes in the window are filled."""
import sys, json
import numpy as np
from PIL import Image
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
from seat_layers import seat_layers
D = '/home/user/astro-fighters-playtest/production/source/characters/anim/male/'

def frames(s):
    out = []
    for part in s.split(','):
        a, _, b = part.partition('-'); out += list(range(int(a), int(b or a) + 1))
    return out

def dark(p): return p[3] and int(p[0]) + int(p[1]) + int(p[2]) < 90

def fix(a, x0, x1, y0, y1):
    cols = list(range(x0, x1 + 1)); t = {}
    for x in cols:
        ys = np.nonzero(a[y0:y1 + 1, x, 3])[0]
        t[x] = y0 + ys[0] if len(ys) else None
    if any(v is None for v in t.values()): return 0
    n = 0
    for i, x in enumerate(cols):
        lvl = max(min(t[c] for c in cols[:i + 1]), min(t[c] for c in cols[i:]))
        if lvl >= t[x]: continue
        out = a[t[x], x].copy() if dark(a[t[x], x]) else np.array([0, 0, 0, 255], np.uint8)
        y = t[x] + 1
        while y <= y1 and dark(a[y, x]): y += 1
        fill = a[y, x].copy() if y <= y1 and a[y, x, 3] else a[t[x], x].copy()
        a[lvl, x] = out
        for yy in range(lvl + 1, t[x] + 1): a[yy, x] = fill; n += 1
    for y in range(y0 + 1, y1):                       # crease: very dark non-outline shade inside the cloth -> the shade above it
        for x in range(x0, x1 + 1):
            v = int(a[y, x, 0]) + int(a[y, x, 1]) + int(a[y, x, 2])
            if a[y, x, 3] and 60 < v < 150 and a[y - 1, x, 3] and int(a[y - 1, x, :3].astype(int).sum()) >= 150:
                a[y, x] = a[y - 1, x]; n += 1
    def dn(y, x): return [(y + j, x + i) for j in (-1, 0, 1) for i in (-1, 0, 1) if (i or j) and dark(a[y + j, x + i])]
    stray = []                                        # isolated 1-2 px outline blips inside the cloth (an old seat crease)
    for y in range(y0 + 1, y1):
        for x in range(x0 + 1, x1):
            if not dark(a[y, x]) or not all(a[y + j, x + i, 3] for j in (-1, 0, 1) for i in (-1, 0, 1)): continue
            d = dn(y, x)
            if not d or (len(d) == 1 and len(dn(*d[0])) == 1): stray.append((y, x))
    for y, x in stray:
        nb = [a[y + dy, x + dx] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if not dark(a[y + dy, x + dx])]
        if nb: a[y, x] = nb[0]; n += 1
    for y in range(y0 + 1, y1):                       # pinholes inside the cloth (background showing through)
        for x in range(x0 + 1, x1):
            if not a[y, x, 3] and all(a[y + dy, x + dx, 3] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                a[y, x] = a[y, x - 1] if not dark(a[y, x - 1]) else a[y, x + 1]; n += 1
    return n

def main():
    st, fr, x0, x1, y0, y1 = sys.argv[1], frames(sys.argv[2]), *map(int, sys.argv[3:7])
    C = (json.load(open(D + st + '/animation.json')).get('frameSize') or [64])[0]
    for L in ['body.png'] + seat_layers():
        p = D + st + '/' + L
        try: im = np.array(Image.open(p).convert('RGBA'))
        except FileNotFoundError: continue
        n = 0
        for k in fr:
            e = im[0:C, k * C:(k + 1) * C]; n += fix(e, x0, x1, y0, y1)
            if im.shape[0] >= 2 * C:
                w = im[C:2 * C, k * C:(k + 1) * C][:, ::-1]; n += fix(w, x0, x1, y0, y1)   # view of the mirrored W frame
        Image.fromarray(im).save(p); print(st, L, n, 'px')

if __name__ == '__main__': main()
