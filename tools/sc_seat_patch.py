"""sc_seat_patch.py STATE... : redraw the seat of the chest-down Side Control top (bodyRotation 90 frames) in every seat
layer as one clean rounded cloth shape. The approved sideControlTop overlays leave the seat top jagged: body outline
pixels inside the cloth, a dark patch and skin at x 21-27 rows 41-44 (Christopher 2026-12-23: the nearest-colour fill
"is not an acceptable fix to the seat"). Template (x 20-28, rows 41-44, E row; the W row is mirrored):
contour (20,43)-(21,42)-(22..27,41) in the layer's outline colour, a highlight band under it, the layer's shade on the
back edge, its mid tone below. Needs the sideControlTop gi geometry (identical in every frame 8-15 of the guard passes)."""
import sys, json, os
from PIL import Image
from collections import Counter
D = '/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
SEAT = ['male-gi', 'male-blue-armor', 'male-red-armor', 'male-boxing', 'male-mma', 'male-muay-thai']
T = {41: '..000000', 42: '.0555555', 43: '03555552', 44: '03222222'}   # x 20..27
X0 = 20
for s in sys.argv[1:]:
    spec = json.load(open(D + s + '.json')); ang = (spec.get('bodyRotation') or {}).get('angle') or []
    frames = [k for k, a in enumerate(ang) if a == 90]
    for lay in [l for l in SEAT if os.path.exists(D + s + '/' + l + '.png')]:
        im = Image.open(D + s + '/' + lay + '.png').convert('RGBA'); px = im.load()
        f0 = frames[0] * 64
        # the layer's own tones, read from the thigh below the seat (x 21-26, rows 45-46) and its outline at (20,44)
        tones = Counter(px[f0 + x, y] for x in range(21, 27) for y in (45, 46) if px[f0 + x, y][3] and px[f0 + x, y][:3] not in ((0, 0, 0), (3, 1, 1)))
        lum = lambda c: sum(c[:3])
        mid = tones.most_common(1)[0][0]
        hi = max([c for c in tones] + [px[f0 + 28, 42]], key=lum)
        sh = px[f0 + 21, 45] if lum(px[f0 + 21, 45]) < lum(mid) and px[f0 + 21, 45][:3] not in ((0, 0, 0), (3, 1, 1)) else mid
        ol = px[f0 + 20, 44] if px[f0 + 20, 44][3] else (0, 0, 0, 255)
        col = {'0': ol, '5': hi, '2': mid, '3': sh}
        for f in frames:
            for r in (0, 1):
                for y, row in T.items():
                    for i, ch in enumerate(row):
                        x = X0 + i; X = f * 64 + (63 - x if r else x); Y = r * 64 + y
                        px[X, Y] = col[ch] if ch != '.' else (0, 0, 0, 0)
        im.save(D + s + '/' + lay + '.png')
        print(s, lay, 'ol', ol[:3], 'hi', hi[:3], 'mid', mid[:3], 'sh', sh[:3])
