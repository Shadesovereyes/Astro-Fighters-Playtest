"""scseat8.py STATE... : the sc_seat_patch template (clean cloth seat) on every rot-90 frame, moved with the hips: the
template rows follow the frame's body top at x 24 relative to the first rot-90 frame; then uncovered skin left in
x 20-28 under the template (the thigh row) takes that layer's mid tone. 64 px sheets, E row and mirrored W row."""
import sys, json, os
from PIL import Image
from collections import Counter
D = '/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
SEAT = ['male-gi', 'male-blue-armor', 'male-red-armor', 'male-boxing', 'male-mma', 'male-muay-thai']
T = {41: '..000000', 42: '.0555555', 43: '03555552', 44: '03222222'}
SK = {(0xf6,0xa3,0x5b),(0xc8,0x78,0x45),(0x9e,0x4a,0x31),(0x70,0x24,0x1d),(0x3f,0x05,0x05)}
lum = lambda c: sum(c[:3])
for s in sys.argv[1:]:
    spec = json.load(open(D + s + '.json')); ang = (spec.get('bodyRotation') or {}).get('angle') or []
    frames = [k for k, a in enumerate(ang) if a == 90]
    body = Image.open(D + s + '/body.png').convert('RGBA'); bp = body.load()
    arms = [Image.open(D + s + '/' + l + '.png').convert('RGBA').load() for l in ('arms', 'far-arm')]
    def top(f, r=0):
        x = 24 if not r else 39
        for y in range(28, 52):
            if bp[f * 64 + x, r * 64 + y][3]: return y
    t0 = top(frames[0])
    for lay in [l for l in SEAT if os.path.exists(D + s + '/' + lay + '.png')] if False else [l for l in SEAT if os.path.exists(D + s + '/' + l + '.png')]:
        im = Image.open(D + s + '/' + lay + '.png').convert('RGBA'); px = im.load(); f0 = frames[0] * 64
        tones = Counter(px[f0 + x, y] for x in range(21, 27) for y in (45, 46) if px[f0 + x, y][3] and px[f0 + x, y][:3] not in ((0, 0, 0), (3, 1, 1)))
        mid = tones.most_common(1)[0][0]
        hi = max([c for c in tones] + [px[f0 + 28, 42]], key=lum)
        sh = px[f0 + 21, 45] if lum(px[f0 + 21, 45]) < lum(mid) and px[f0 + 21, 45][:3] not in ((0, 0, 0), (3, 1, 1)) else mid
        ol = px[f0 + 20, 44] if px[f0 + 20, 44][3] else (0, 0, 0, 255)
        col = {'0': ol, '5': hi, '2': mid, '3': sh}
        n = 0
        for f in frames:
            dy = top(f) - t0
            for r in (0, 1):
                X = lambda x: f * 64 + (63 - x if r else x)
                for y, row in T.items():
                    for i, ch in enumerate(row):
                        if ch != '.': px[X(20 + i), r * 64 + y + dy] = col[ch]
                for y in range(41 + dy, 49 + dy):
                    for x in range(20, 29):
                        Y = r * 64 + y
                        b = bp[X(x), Y]
                        if b[3] and b[:3] in SK and not px[X(x), Y][3] and not any(a[X(x), Y][3] for a in arms):
                            px[X(x), Y] = mid; n += 1
        im.save(D + s + '/' + lay + '.png')
        print(s, lay, 'filled', n, 'dy', [top(f) - t0 for f in frames])
