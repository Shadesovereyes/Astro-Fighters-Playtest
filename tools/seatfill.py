"""Close the seat of a kneeling or squatting thrower (Christopher 2026-12-14, Harai Goshi mount drop: "do you not see the
exposed skin?", then "it looks like a gap between the thighs and the buttocks"). hipfill.py only closes notches on the
silhouette edge in a fixed band. Per outfit layer (male-*), in rows ROW0-ROW1, this does three things:
  1. skin: a body pixel with no outfit and no arm over it takes the nearest outfit colour in its row;
  2. holes: a transparent pixel between the row's first and last outfit pixel takes the nearest light outfit colour;
  3. notch (frames FRAMES only): where the back edge of the cloth steps in between the buttock above and the thigh below,
     the edge is carried out to the line of its neighbours: outline on the new edge, cloth inside, the old edge pixel
     becomes cloth. Back = left in the E row, right in the W row (unflipped frames).
usage: seatfill.py STATE ROW0 ROW1 [a-b]"""
import sys, glob
from PIL import Image
D = '/home/user/astro-fighters-playtest/production/source/characters/anim/male/'
st, y0, y1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
NF = set(range(*(lambda a, b: (a, b + 1))(*map(int, sys.argv[4].split('-'))))) if len(sys.argv) > 4 else set()
B = Image.open(D + st + '/body.png').convert('RGBA'); A = Image.open(D + st + '/arms.png').convert('RGBA')
skin = lambda c: c[3] and c[0] > 150 and c[0] > c[2] + 40
dark = lambda c: sum(c[:3]) < 90
for L in sorted(glob.glob(D + st + '/male-*.png')):
    G = Image.open(L).convert('RGBA'); n = 0
    def light_near(X, Y, x):
        for d in range(1, 6):
            for s in (1, -1):
                if 0 <= x + s * d < 64:
                    c = G.getpixel((X + s * d, Y))
                    if c[3] and sum(c[:3]) > 420: return c   # cloth only, never the sash red
    for f in range(G.width // 64):
        for r in range(G.height // 64):
            ox, oy = f * 64, r * 64
            if f in NF:   # 3. notch on the back edge (mirror the W row so the back is always low x)
                mx = (lambda x: x) if r == 0 else (lambda x: 63 - x)
                left = {}
                for y in range(y0 - 4, y1 + 5):
                    xs = [x for x in range(64) if G.getpixel((ox + mx(x), oy + y))[3]]
                    left[y] = min(xs) if xs else None
                for y in range(y0, y1 + 1):
                    if left[y] is None: continue
                    up = [left[y - a] for a in range(1, 5) if left.get(y - a) is not None]
                    dn = [left[y + a] for a in range(1, 5) if left.get(y + a) is not None]
                    if not up or not dn: continue
                    bound = max(min(up), min(dn))
                    if left[y] <= bound: continue
                    edge = G.getpixel((ox + mx(left[y]), oy + y))
                    fill = light_near(ox + mx(left[y]), oy + y, mx(left[y])) or edge
                    for x in range(bound, left[y] + 1):
                        G.putpixel((ox + mx(x), oy + y), (0, 0, 0, 255) if x == bound else fill); n += 1
            for y in range(y0, y1 + 1):
                Y = oy + y
                xs = [x for x in range(64) if G.getpixel((ox + x, Y))[3]]
                for x in range(64):
                    X = ox + x
                    if G.getpixel((X, Y))[3] or A.getpixel((X, Y))[3]: continue
                    hole = xs and min(xs) < x < max(xs)
                    if not (skin(B.getpixel((X, Y))) or hole): continue
                    c = light_near(X, Y, x)
                    if c: G.putpixel((X, Y), c); n += 1
    G.save(L); print(L.split('/')[-1], n)
