"""chestdownseat.py [--fix] STATE... : seat check for a fighter CHEST-DOWN (bodyRotation 90, head E at x>=44, hips W, back
up), e.g. the sideControlTop frames at the end of the guard passes. Body skin with no arm and no seat cloth over it at
x < 40 (E row; mirrored in W) is the seat or lower back showing. --fix paints it with the nearest cloth colour of that
layer, repeating until none is left. Christopher 2026-12-23 ("seat is still unfixed why?", pinned on the passer's hips in
Side Control). 64 px sheets, before tools/widen.py."""
import sys, os, json
from PIL import Image
R = '/home/claude/astro-fighters-playtest/'; D = R + 'production/source/characters/anim/male/'
fix = '--fix' in sys.argv
SEAT = ['male-gi', 'male-blue-armor', 'male-red-armor', 'male-boxing', 'male-mma', 'male-muay-thai']
skin = lambda p: p[3] and sum(p[:3]) >= 60 and p[0] > p[2] + 30
N8 = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (1, -1), (-1, 1), (1, 1), (-2, 0), (2, 0), (0, -2), (0, 2)]
for s in [a for a in sys.argv[1:] if a != '--fix']:
    spec = json.load(open(D + s + '.json')); ang = (spec.get('bodyRotation') or {}).get('angle') or [0] * spec['frames']
    frames = [k for k, a in enumerate(ang) if a == 90]
    body = Image.open(D + s + '/body.png').convert('RGBA'); arms = Image.open(D + s + '/arms.png').convert('RGBA'); tot = 0
    for lay in [l for l in SEAT if os.path.exists(D + s + '/' + l + '.png')]:
        im = Image.open(D + s + '/' + lay + '.png').convert('RGBA'); px = im.load(); n = 0
        for _ in range(6):
            hits = []
            for r in (0, 1):
                for f in frames:
                    for y in range(20, 64):
                        for x in range(0, 40):
                            X = f * 64 + (63 - x if r else x); Y = r * 64 + y
                            if skin(body.getpixel((X, Y))) and not arms.getpixel((X, Y))[3] and not px[X, Y][3]: hits.append((f, X, Y))
            if not hits or not fix: break
            for f, X, Y in hits:
                for dx, dy in N8:
                    if f * 64 <= X + dx < f * 64 + 64 and 0 <= Y + dy < im.height:
                        q = px[X + dx, Y + dy]
                        if q[3] and q[:3] != (0, 0, 0): px[X, Y] = q; n += 1; break
        if fix and n: im.save(D + s + '/' + lay + '.png')
        left = len(hits)
        tot += left
        print(s, lay, 'filled', n, 'left', left)
