"""Close the seat of a kneeling or squatting thrower (Christopher 2026-12-14, Harai Goshi mount drop: "do you not see the
exposed skin?", then "it looks like a gap between the thighs and the buttocks"). hipfill.py only closes notches on the
silhouette edge in a fixed band. Per outfit layer (male-*), in rows ROW0-ROW1, this does three things:
  1. skin: a body pixel with no outfit and no arm over it takes the nearest outfit colour in its row;
  2. holes: a transparent pixel between the row's first and last outfit pixel takes the nearest light outfit colour;
  3. notch (frames FRAMES only): where the back edge of the cloth steps in between the buttock above and the thigh below,
     the edge is carried out to the line of its neighbours: outline on the new edge, cloth inside, the old edge pixel
     becomes cloth. Back = left in the E row, right in the W row (unflipped frames);
  4. crease (every frame; not on belt/hem rows): a run of dark pixels going in from the back edge (the line where the buttock meets the
     thigh) keeps its first, silhouette, pixel and the rest become cloth from the row above or below.
usage: seatfill.py STATE ROW0 ROW1 [a-b]     (notch on frames a-b; skin, holes and creases on every frame)"""
import sys, glob
from PIL import Image
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
from seat_layers import seat_layers
from headmask import head_pixels, head_guard
D = '/home/user/astro-fighters-playtest/production/source/characters/anim/male/'
st, y0, y1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
NF = {k for part in sys.argv[4].split(',') for k in (lambda q: range(int(q[0]), int(q[-1]) + 1))(part.split('-'))} if len(sys.argv) > 4 else set()   # '9-14' or '2,11' or '2-3,11'
import json
FLIP = json.load(open(D + st + '.json')).get('faceFlip') or []; DIRS = json.load(open(D + st + '.json')).get('directions') or ['E', 'W']   # 4-row sheets are S E N W
B = Image.open(D + st + '/body.png').convert('RGBA'); A = Image.open(D + st + '/arms.png').convert('RGBA')
skin = lambda c: c[3] and c[0] > 150 and c[0] > c[2] + 40
dark = lambda c: sum(c[:3]) < 90
HEAD = head_pixels(D + st)   # never fill over the head (lying/seated frames put it in the seat rows)
for L in sorted(D + st + '/' + n for n in seat_layers()):
    G = Image.open(L).convert('RGBA'); n = 0
    keep = head_guard(D + st, G, HEAD)
    gi = L.endswith('male-gi.png')
    cloth = (lambda c: sum(c[:3]) > 420) if gi else (lambda c: sum(c[:3]) >= 90)
    def light_near(X, Y, x):
        for d in range(1, 6):
            for s in (1, -1):
                if 0 <= x + s * d < 64:
                    c = G.getpixel((X + s * d, Y))
                    if c[3] and cloth(c): return c   # cloth only (never the gi's sash red)
        for dy in (-1, 1, -2, 2):   # a row of outline only: take the cloth just above or below
            if 0 <= (Y % 64) + dy < 64:
                c = G.getpixel((X, Y + dy))
                if c[3] and cloth(c): return c
    for f in range(G.width // 64):
        for r in range(G.height // 64):
            ox, oy = f * 64, r * 64
            back_low = (DIRS[r] != 'W') != bool(FLIP[f] if f < len(FLIP) else False)   # turned-in frames: back on the other side
            mx = (lambda x: x) if back_low else (lambda x: 63 - x)
            def hem(y):   # a belt row or jacket-hem line runs across most of the row: never a crease
                xs = [x for x in range(64) if G.getpixel((ox + x, oy + y))[3]]
                cs = [G.getpixel((ox + x, oy + y)) for x in xs]
                return xs and (sum(map(dark, cs)) >= 0.6 * len(xs) or sum(c[0] > c[1] + 60 for c in cs) >= 0.5 * len(xs))   # or the belt
            if f in NF and DIRS[r] in 'EW':   # 3. notch on the back edge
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
            if True:
                for y in range(y0, y1 + 1):   # 4. crease (every frame)
                    if hem(y): continue
                    xs = [x for x in range(64) if G.getpixel((ox + mx(x), oy + y))[3]]
                    if not xs: continue
                    x = min(xs) + 1
                    red = lambda c: gi and c[3] and c[0] > c[1] + 60   # the gi sash
                    vert = lambda x: any(red(G.getpixel((ox + mx(x), oy + y + d))) for d in (-1, 1))
                    while x < 64 and G.getpixel((ox + mx(x), oy + y))[3] and (dark(G.getpixel((ox + mx(x), oy + y))) or (red(G.getpixel((ox + mx(x), oy + y))) and not vert(x))):
                        c = next((G.getpixel((ox + mx(x), oy + y + d)) for d in (-1, 1, -2, 2)
                                  if G.getpixel((ox + mx(x), oy + y + d))[3] and cloth(G.getpixel((ox + mx(x), oy + y + d)))), None)
                        c = c or light_near(ox + mx(x), oy + y, mx(x))
                        if not c: break
                        G.putpixel((ox + mx(x), oy + y), c); n += 1; x += 1
            for y in range(y0, y1 + 1):
                Y = oy + y
                xs = [x for x in range(64) if G.getpixel((ox + x, Y))[3]]
                for x in range(64):
                    X = ox + x
                    if G.getpixel((X, Y))[3] or A.getpixel((X, Y))[3]: continue
                    hole = xs and min(xs) < x < max(xs) and B.getpixel((X, Y))[3]   # never the space between the legs
                    if not (skin(B.getpixel((X, Y))) or hole): continue
                    c = light_near(X, Y, x)
                    if c: G.putpixel((X, Y), c); n += 1
    n -= keep(G)
    G.save(L); print(L.split('/')[-1], n)
