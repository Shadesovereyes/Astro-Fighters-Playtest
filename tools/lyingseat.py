"""lyingseat.py [--fix] STATE... : seat check for a fighter LYING ON HIS BACK (head W at x<20, hips toward the mat line,
legs E). Body skin with no arm over it, in the hip band (x 30-56, rows 50-63), that is enclosed by the seat layer's cloth
(cloth within 3 px on both sides, horizontally or vertically) is the seat showing through. --fix paints it with the
nearest cloth colour of that layer. Christopher 2026-12-23: "seat still needs to be fixed" (guard player's buttock at the
mat line under the passer's knees). 64 px sheets, before tools/widen.py."""
import sys, glob, os
from PIL import Image
R = '/home/claude/astro-fighters-playtest/'; D = R + 'production/source/characters/anim/male/'
fix = '--fix' in sys.argv
SEAT = ['male-gi', 'male-blue-armor', 'male-red-armor', 'male-boxing', 'male-mma', 'male-muay-thai']
skin = lambda p: p[3] and sum(p[:3]) >= 60 and p[0] > p[2] + 30
for s in [a for a in sys.argv[1:] if a != '--fix']:
    body = Image.open(D + s + '/body.png').convert('RGBA'); arms = Image.open(D + s + '/arms.png').convert('RGBA')
    n = body.width // 64; rows = body.height // 64; tot = 0
    for lay in [l for l in SEAT if os.path.exists(D + s + '/' + l + '.png')]:
        im = Image.open(D + s + '/' + lay + '.png').convert('RGBA'); px = im.load()
        cl = lambda X, Y: 0 <= Y < im.height and px[X, Y][3] > 0
        hits = []
        for r in range(rows):
            for f in range(n):
                for y in range(50, 64):
                    for x in range(30, 57):
                        X, Y = f * 64 + x, r * 64 + y
                        xx = (f * 64 + 63 - x) if r == 1 else X      # W row is the mirror
                        X = xx
                        if not skin(body.getpixel((X, Y))) or arms.getpixel((X, Y))[3] or px[X, Y][3]: continue
                        h = any(cl(X - d, Y) for d in (1, 2, 3)) and any(cl(X + d, Y) for d in (1, 2, 3))
                        v = any(cl(X, Y - d) for d in (1, 2, 3)) and any(cl(X, Y + d) for d in (1, 2, 3) if r * 64 + y + d < r * 64 + 64)
                        if h or v: hits.append((f, r, X, Y))
        for f, r, X, Y in hits:
            if fix:
                for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1), (-2, 0), (2, 0), (0, -2), (-1, -1), (1, -1), (-3, 0), (3, 0)]:
                    q = px[X + dx, Y + dy] if 0 <= Y + dy < im.height else (0, 0, 0, 0)
                    if q[3] and q[:3] != (0, 0, 0): px[X, Y] = q; break
        if fix and hits: im.save(lay and D + s + '/' + lay + '.png')
        tot += len(hits)
        if hits: print(s, lay, len(hits), sorted({(f, 'EW'[r] if r < 2 else r) for f, r, _, _ in hits}))
    print(s, 'total', tot)
