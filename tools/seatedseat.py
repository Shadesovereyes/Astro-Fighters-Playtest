"""seatedseat.py STATE [FRAMES...] [--flip]: redraws the buttock of a fighter seated on the mat (the Back Control taker's pose: hips on
rows 50-62, x 26-33, behind the belt tail) as one clean cloth shape. The rule of kneelseat.py for the seated pose: seams, lobes,
slits and skin inside the box go; interior pixels take the outfit's mid tone, pixels beside the edge its shade tone, the edge is
a closed black outline. Belts are kept; outfits with hip plates are redrawn below the plates only. Shorts are closed over the skin showing at the mat.
Rows E and W (mirrored). 64 px sheets; run before widen."""
import os, sys
from collections import Counter
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'production/source/characters/anim/male')
PLATES = ['male-studded-leather', 'male-scale-coat', 'male-lamellar', 'male-plate-harness', 'male-bandit-armor']
SHORTS = ['male-muay-thai-shorts', 'male-boxing-trunks']   # only the skin showing under the hem at the mat
LOOKS = ['male-gi', 'male-red-armor', 'male-blue-armor'] + PLATES + SHORTS
Y0, Y1, X0, X1 = 50, 64, 24, 34
red = lambda p: p[0] > p[2] + 60 and p[0] > p[1] + 60
blue = lambda p: p[2] > p[0] + 50 and p[2] > p[1] + 50
dark = lambda p: sum(p[:3]) < 60
flip = int('--flip' in sys.argv)   # a faceFlip state (the taken man, facing away): the E row holds the mirrored pose
args = [a for a in sys.argv[1:] if a != '--flip']; st = args[0]
body = Image.open(f'{D}/{st}/body.png').convert('RGBA'); assert body.width % 64 == 0
frames = [int(a) for a in args[1:]] or range(body.width // 64)
for look in LOOKS:
    path = f'{D}/{st}/{look}.png'
    if not os.path.exists(path): continue
    belt = blue if look == 'male-blue-armor' else red if look not in PLATES + SHORTS else (lambda p: False)
    L = Image.open(path).convert('RGBA'); lp = L.load(); comp = body.copy(); comp.alpha_composite(L); cp = comp.load(); n = 0; tones = {}
    # the trousers' tones: the two commonest cloth tones of the thigh in front of the belt tail
    for r in (0, 1):
        for k in frames:
            at = lambda x, y: (k * 64 + (x if r == flip else 63 - x), r * 64 + y)
            if (r, 'tones') not in tones:   # the outfit's two commonest thigh tones over ALL frames (a lifted leg shows its shaded side)
                A = lambda f, x, y: (f * 64 + (x if r == flip else 63 - x), r * 64 + y)
                thigh = Counter(lp[A(f, x, y)][:3] for f in range(L.width // 64) for y in range(48, 62) for x in (range(28, 36) if look in SHORTS else range(37, 46)) if lp[A(f, x, y)][3] and not dark(lp[A(f, x, y)]) and not belt(lp[A(f, x, y)]))
                two = sorted((c for c, _ in thigh.most_common(2)), key=sum); tones[r, 'tones'] = two[0], two[-1]
            shade, mid = tones[r, 'tones']
            top = 57 if look in SHORTS else Y0
            if look in PLATES:   # below the plates: the last full dark row under them
                rows = [y for y in range(54, 60) if sum(dark(cp[at(x, y)]) and cp[at(x, y)][3] > 0 for x in range(28, 34)) >= 5]
                top = (rows[-1] if rows else 57) + 1
            solid = {(x, y) for y in range(top - 1, Y1) for x in range(X0 - 1, X1 + 2) if cp[at(x, y)][3]}
            left = {y: min(xs) for y in range(top - 1, Y1) if (xs := [x for x in range(X0 - 1, X1 + 1) if (x, y) in solid])}
            for y in range(top, Y1 - 1):   # a one-row notch in the back edge is closed
                if y in left and left[y] > max(left.get(y - 1, 99), left.get(y + 1, 99)): left[y] = max(left[y - 1], left[y + 1])
            for y, x0 in left.items():     # and so are the slits between the lobes at the mat
                xs = [x for x in range(X0 - 1, X1 + 1) if (x, y) in solid]
                solid |= {(x, y) for x in range(x0, max(xs) + 1)}
            edge = lambda x, y: any((x + a, y + b) not in solid and y + b >= top - 1 and x + a <= X1 for a, b in ((-1, 0), (0, 1), (1, 0)))
            for y in range(top, Y1):
                for x in range(X0, X1):
                    q = at(x, y)
                    if (x, y) not in solid or (lp[q][3] and belt(lp[q])): continue
                    if dark(cp[q]) and any(lp[at(x + a, y)][3] and belt(lp[at(x + a, y)]) for a in (-1, 1)): continue
                    if dark(cp[q]) and any(y + b < Y1 and lp[at(x, y + b)][3] and belt(lp[at(x, y + b)]) for b in (-1, 1)): continue
                    c = (0, 0, 0) if edge(x, y) else shade if edge(x - 1, y) or edge(x, y + 1) else mid
                    if lp[q] != c + (255,): lp[q] = c + (255,); n += 1
    L.save(path); print(st, look, n)
