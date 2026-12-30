"""Seat check (Christopher 2026-12-14: buttock exposure / gap between thighs and buttocks must never reach a review).
For every frame and direction row of a state, in rows ROW0-ROW1 of each outfit layer (male-*), flags:
  skin   - body pixels with no outfit and no arm over them;
  hole   - transparent pixels between the row's first and last outfit pixel;
  crease - 2+ dark pixels in a row going in from the back edge, with cloth above and below (a line between buttock and thigh);   } gi only: armour
  notch  - the back edge stepping in by 2+ px past both its upper and lower neighbours, where those agree (not a raised leg).               } has designed steps
Only seat-clothing layers (seat_layers.py). The back side follows the spec's faceFlip per frame.
Back = low x in the E row, high x in the W row. Exit 1 if anything is flagged.
usage: seat_check.py STATE [ROW0 ROW1] [--frames a-b] [--basic]   (--basic: skin and hole only, e.g. raised-leg frames)"""
import sys, glob, signal
signal.signal(signal.SIGPIPE, signal.SIG_DFL)
from PIL import Image
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
from seat_layers import seat_layers
D = '/home/user/astro-fighters-playtest/production/source/characters/anim/male/'
a = sys.argv[1:]; st = a[0]
y0, y1 = (int(a[1]), int(a[2])) if len(a) > 2 and a[1].isdigit() else (44, 54)
fr = None
if '--frames' in a: fr = sorted({k for part in a[a.index('--frames') + 1].split(',') for k in (lambda q: range(int(q[0]), int(q[-1]) + 1))(part.split('-'))})
import json
DIRS = json.load(open(D + st + '.json')).get('directions') or ['E', 'W']   # 4-row sheets are S E N W
FLIP = json.load(open(D + st + '/animation.json')).get('faceFlip') or json.load(open(D + st + '.json')).get('faceFlip') or []
ROT = (json.load(open(D + st + '.json')).get('bodyRotation') or {}).get('angle') or []   # rotated (lying) frames have no seat at rows 44-54: skipped
B = Image.open(D + st + '/body.png').convert('RGBA'); A = Image.open(D + st + '/arms.png').convert('RGBA')
skin = lambda c: c[3] and c[0] > 150 and c[0] > c[2] + 40
dark = lambda c: c[3] and sum(c[:3]) < 90
bad = 0
for L in sorted(D + st + '/' + n for n in seat_layers()):
    G = Image.open(L).convert('RGBA'); name = L.split('/')[-1][:-4]
    for f in (fr or range(G.width // 64)):
        if f < len(ROT) and ROT[f]: continue
        for r in range(G.height // 64):
            ox, oy = f * 64, r * 64
            back_low = (DIRS[r] != 'W') != bool(FLIP[f] if f < len(FLIP) else False)   # turned-in (faceFlip) frames have the back on the other side
            mx = (lambda x: x) if back_low else (lambda x: 63 - x)
            plain = name == 'male-gi' and '--basic' not in a   # armour skirts/plates have designed steps and double lines: skin/hole only
            P = lambda x, y: G.getpixel((ox + mx(x), oy + y))
            out = []; left = {}
            for y in range(y0 - 3, y1 + 4):
                xs = [x for x in range(64) if P(x, y)[3]]; left[y] = min(xs) if xs else None
            for y in range(y0, y1 + 1):
                xs = [x for x in range(64) if P(x, y)[3]]
                for x in range(64):
                    X, Y = ox + mx(x), oy + y
                    if G.getpixel((X, Y))[3] or A.getpixel((X, Y))[3]: continue
                    if skin(B.getpixel((X, Y))): out.append(f'skin@{mx(x)},{y}')
                    elif xs and min(xs) < x < max(xs) and B.getpixel((X, Y))[3] and not dark(B.getpixel((X, Y))): out.append(f'hole@{mx(x)},{y}')
                if plain and xs and sum(dark(P(x, y)) for x in xs) < 0.6 * len(xs) and dark(P(min(xs), y)) and P(min(xs) + 1, y - 1)[3] and P(min(xs) + 1, y + 1)[3] and dark(P(min(xs) + 1, y)) and dark(P(min(xs) + 2, y)) is False and P(min(xs) + 2, y)[3]:
                    out.append(f'crease@{mx(min(xs))},{y}')
                up = [left[y - k] for k in (1, 2, 3) if left.get(y - k) is not None]
                dn = [left[y + k] for k in (1, 2, 3) if left.get(y + k) is not None]
                if plain and left[y] is not None and up and dn and abs(min(up) - min(dn)) <= 2 and left[y] - max(min(up), min(dn)) >= 2: out.append(f'notch@{mx(left[y])},{y}')
            if out: bad += 1; print(f'SEAT {st} {name} frame {f} {DIRS[r]}:', ' '.join(out[:6]))
sys.exit(1 if bad else 0)
