"""Cover bare skin left inside the seat/thigh band of a kneeling or squatting thrower (Christopher 2026-12-14, Harai Goshi
mount drop: "do you not see the exposed skin?"). hipfill.py closes notches on the silhouette edge; this closes the interior
gap between the gi seat and the heels: a body pixel with no outfit and no arm over it, in rows ROW0-ROW1, takes the colour
of the nearest outfit pixel in the same row (each outfit layer male-* separately).
usage: seatfill.py STATE ROW0 ROW1     (all frames, every direction row)"""
import sys, glob
from PIL import Image
D = '/home/user/astro-fighters-playtest/production/source/characters/anim/male/'
st, y0, y1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
B = Image.open(D + st + '/body.png').convert('RGBA'); A = Image.open(D + st + '/arms.png').convert('RGBA')
skin = lambda c: c[3] and c[0] > 150 and c[0] > c[2] + 40
for L in sorted(glob.glob(D + st + '/male-*.png')):
    G = Image.open(L).convert('RGBA'); n = 0
    for f in range(G.width // 64):
        for r in range(G.height // 64):
            for y in range(y0, y1 + 1):
                Y = r * 64 + y
                for x in range(64):
                    X = f * 64 + x
                    if not skin(B.getpixel((X, Y))) or G.getpixel((X, Y))[3] or A.getpixel((X, Y))[3]: continue
                    for d in range(1, 5):
                        cand = [G.getpixel((X + s * d, Y)) for s in (-1, 1) if 0 <= x + s * d < 64]
                        cand = [c for c in cand if c[3] and sum(c[:3]) > 90]
                        if cand: G.putpixel((X, Y), cand[0]); n += 1; break
    G.save(L); print(L.split('/')[-1], n)
