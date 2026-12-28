"""kneelseat.py STATE FRAMES...: redraws a kneeling fighter's seat as one clean cloth shape (Christopher 2026-12-28 "fix the
seat on switch"). In the seat box (rows 49-57, x 20-42) every opaque pixel that is not the belt (red; blue on the blue armour), not an arm and not on the
silhouette's edge is repainted in the outfit layer: interior pixels take the layer's mid tone, pixels next to the edge its
shade tone, and the edge stays the outline. Belt outline pixels (dark, touching the red belt) are kept. Seams and lobes go;
tones are read per outfit layer from its own pixels in the box. Both rows (E, W). 64 px sheets; run before widen."""
import sys, os
from collections import Counter
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'production/source/characters/anim/male')
LOOKS = ['male-gi', 'male-red-armor', 'male-blue-armor', 'male-studded-leather', 'male-scale-coat', 'male-lamellar', 'male-plate-harness']
Y0, Y1, X0, X1 = 49, 58, 20, 43
red = lambda p: p[3] and p[0] > p[2] + 25 and p[0] > p[1] + 25 and sum(p[:3]) < 400
blue = lambda p: p[3] and p[2] > p[0] + 50 and p[2] > p[1] + 50   # the blue armour's belt
RED = red
dark = lambda p: sum(p[:3]) < 150
st, frames = sys.argv[1], [int(a) for a in sys.argv[2:]]
body = Image.open(f'{D}/{st}/body.png').convert('RGBA'); arms = Image.open(f'{D}/{st}/arms.png').convert('RGBA'); ap = arms.load()
R = body.height // 64
for look in LOOKS:
    p = f'{D}/{st}/{look}.png'
    if not os.path.exists(p): continue
    red = blue if look == 'male-blue-armor' else RED
    L = Image.open(p).convert('RGBA'); lp = L.load(); comp = body.copy(); comp.alpha_composite(L); cp = comp.load(); n = 0
    for r in range(R):
        for k in frames:
            ox, oy = k * 64, r * 64
            box = [(x, y) for y in range(oy + Y0, oy + Y1) for x in range(ox + X0, ox + X1)]
            tones = Counter(lp[x, y][:3] for x, y in box if lp[x, y][3] and not red(lp[x, y]) and not dark(lp[x, y]) and not ap[x, y][3])
            if len(tones) < 2: continue
            ranked = sorted(tones, key=lambda c: -tones[c])[:1]
            mid = ranked[0]; tgt = tuple(int(v * 0.8) for v in mid)   # shade: the layer's own darker tone nearest the mid tone's hue
            darker = [c for c in tones if sum(c) < sum(mid) - 30]
            shade = min(darker, key=lambda c: sum((a - b) ** 2 for a, b in zip(c, tgt))) if darker else tgt
            if sum((a - b) ** 2 for a, b in zip(shade, tgt)) > 1500: shade = tgt   # no same-hue darker tone in the layer: mid tone x 0.8
            edge = lambda x, y: any(not cp[x + dx, y + dy][3] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            near = lambda x, y: any(edge(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if cp[x + dx, y + dy][3])
            belt = lambda x, y: any(red(cp[x + dx, y + dy]) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            new = {}
            for x, y in box:
                q = cp[x, y]
                if not q[3] or red(q) or ap[x, y][3] or edge(x, y): continue
                if dark(q) and belt(x, y): continue
                new[x, y] = shade if near(x, y) else mid
            for (x, y), c in new.items():
                if lp[x, y][:3] != c or not lp[x, y][3]: lp[x, y] = c + (255,); n += 1
    L.save(p); print(st, look, n)
