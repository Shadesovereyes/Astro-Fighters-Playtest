"""standseat.py STATE... : redraws the trousers of a standing fighter, belt to hem, as one clean cloth shape per leg.

The renderer builds the seat from the jacket hem, a pelvis block and a thigh band, which part or overlap in a wide or deep stance
(a lobe under the belt, belt-coloured stitches on the thigh, skin at the shorts' hip). Here each leg is one tapered tube from the
belt over the hip and knee to the hem, far leg first, near leg (with the buttock) over it; outline on the silhouette and
between the legs, light on the front of the near thigh. Belt tails, hip plates and boots are kept. Leg points come from the
frame's poses, tones are fixed per outfit. Upright frames only (a lift by bodyRotation.dy is followed); idle stance legs are left
as approved. Shorts too. 64 px sheets; run before widen.py."""
import json, math, os, sys
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'production/source/characters/anim/male')
# light, mid, far, far shade
TONES = {
    'male-gi': ((248, 238, 224), (221, 205, 180), (169, 151, 125), (114, 98, 80)),
    'male-red-armor': ((255, 255, 255), (173, 173, 173), (173, 173, 173), (173, 173, 173)),
    'male-blue-armor': ((255, 255, 255), (173, 173, 173), (173, 173, 173), (173, 173, 173)),
    'male-studded-leather': ((76, 68, 72), (51, 45, 48), (31, 27, 29), (31, 27, 29)),
    'male-scale-coat': ((122, 127, 153), (78, 82, 106), (48, 50, 74), (48, 50, 74)),
    'male-lamellar': ((167, 173, 187), (108, 114, 130), (61, 64, 80), (61, 64, 80)),
    'male-plate-harness': ((162, 167, 178), (106, 111, 122), (68, 72, 82), (68, 72, 82)),
    'male-muay-thai-shorts': ((232, 64, 74), (200, 30, 44), (138, 15, 30), (138, 15, 30)),
    'male-boxing-trunks': ((91, 142, 240), (47, 95, 207), (29, 60, 148), (29, 60, 148))}
BELTED = ('male-gi', 'male-red-armor', 'male-blue-armor')
SHORTS = ('male-muay-thai-shorts', 'male-boxing-trunks')
IDLE = ('stance-', 'guard-low-')
BLACK = (0, 0, 0)
dark = lambda c: sum(c[:3]) < 24


def tube(pts, x, y):
    """(inside, across) of a pixel in a chain of tapered segments; pts = (x, y, radius); across runs -1 (back) to 1 (front)"""
    best = None
    for (ax, ay, ar), (bx, by, br) in zip(pts, pts[1:]):
        dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy) or 1e-6
        t = ((x - ax) * dx + (y - ay) * dy) / (L * L)
        if (bx, by, br) == pts[-1] and t > 1: continue            # the hem is cut square to the shin
        t = min(max(t, 0), 1); r = ar + (br - ar) * t
        d = math.hypot(x - ax - dx * t, y - ay - dy * t)
        s = ((x - ax) * dy - (y - ay) * dx) / L                   # + = in front of a leg that runs down
        if d <= r and (best is None or d / r < best[0]): best = (d / r, s / r)
    return best and best[1]


def leg_points(pose, look, xb, xf, yb, far):
    w = (xf - xb + 1) / 2; cx = xb + w + (0.5 if far else 0)
    kx, ky = pose['kneeX'] + 2.5, pose['kneeRow'] + 0.5
    if 'ankle' in pose: ax, ay = pose['ankle'][0] + 1.5, pose['ankle'][1]
    else: ax, ay = pose['footX'] + 2.5, pose['wrapRow'] + 2
    r = w - (0.6 if far else 0)
    top = [(cx, yb, r), (cx, yb + 3.5, r)]
    if look in SHORTS:                                            # the hem sits just above the knee
        k = 0.8 if look == 'male-muay-thai-shorts' else 1.0
        hx, hy = cx, yb + 3.5
        return top + [(hx + (kx - hx) * k, hy + (ky - hy) * k, r - 0.2)]
    L = math.hypot(ax - kx, ay - ky); k = max(0.35, (L - 2.6) / L)
    slant = min(1, max(0, abs(ax - kx) / L - 0.3) * 2)           # a slanted shin: a narrower hem, or its front corner hangs as a point
    return top + [(kx, ky, 4.3 if not far else 4.0), (kx + (ax - kx) * k, ky + (ay - ky) * k, (4.7 if not far else 4.3) - 1.2 * slant)]


def main(st):
    spec = json.load(open(f'{D}/{st}.json')); N = spec['frames']; L = spec['legs']; poses = L['poses']
    bob = spec['bob']['dy']; rot = spec.get('bodyRotation') or {}
    ang, rdy = rot.get('angle') or [0] * N, rot.get('dy') or [0] * N
    pel = ((spec.get('lean') or {}).get('dx') or {}).get('pelvis') or [0] * N
    body = Image.open(f'{D}/{st}/body.png').convert('RGBA'); assert body.width == N * 64, 'run before widen.py'
    bp = body.load()
    for r in (0, 1):                 # one-pixel whiskers of the bare leg outline (a knee corner) would poke through the cloth
        for k in range(N):
            if ang[k] % 360 or poses[L['near'][k]]['name'].startswith(IDLE): continue
            on = lambda x, y: 0 <= x < 64 and 0 <= y < 64 and bp[k * 64 + x, r * 64 + y][3] > 0
            for _ in range(2):
                for x, y in [(x, y) for y in range(42 + rdy[k], 58) for x in range(64) if on(x, y) and dark(bp[k * 64 + x, r * 64 + y])
                             and sum(not on(x + i, y + j) for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))) >= 3]:
                    bp[k * 64 + x, r * 64 + y] = (0, 0, 0, 0)
    body.save(f'{D}/{st}/body.png')
    for look, (light, mid, fart, fars) in TONES.items():
        path = f'{D}/{st}/{look}.png'
        if not os.path.exists(path): continue
        im = Image.open(path).convert('RGBA'); p = im.load()
        cloth = {light, mid, fart, fars}
        for r in (0, 1):
            for k in range(N):
                near, far = poses[L['near'][k]], poses[L['far'][k]]
                if ang[k] % 360 or near['name'].startswith(IDLE): continue
                at = lambda x, y: (k * 64 + (63 - x if r else x), r * 64 + y + rdy[k])
                inb = lambda x, y: 0 <= x < 64 and 0 <= y + rdy[k] < 64
                yb = 39 + bob[k]
                row = [x for x in range(24 + pel[k], 42 + pel[k]) if p[at(x, yb - 1)][3]]
                if not row: continue
                xb, xf = min(row), max(row)
                if xf - xb > 10: xf = xb + 10
                fpts, npts = leg_points(far, look, xb, xf, yb, True), leg_points(near, look, xb, xf, yb, False)
                fm, nm = {}, {}
                for y in range(yb, 62):
                    for x in range(6, 62):
                        if not inb(x, y): continue
                        a = tube(fpts, x + .5, y + .5); b = tube(npts, x + .5, y + .5)
                        if a is not None: fm[x, y] = a
                        if b is not None: nm[x, y] = b
                hem = max(y for _, y in list(fm) + list(nm))
                zone = [(x, y) for y in range(yb, hem + 1) for x in range(6, 62) if inb(x, y)]
                orig = {q: p[at(*q)] for q in zone}
                boot = lambda q: q[1] > near['kneeRow'] if q[0] < 31 else q[1] > far['kneeRow']
                keep = {q for q, c in orig.items() if c[3] and not dark(c) and c[:3] not in cloth
                        and not (look in BELTED and q[0] < xb + 5 and not boot(q)) and not (look in SHORTS)}
                if look in BELTED:       # the tail hangs in one strip in front: loose stitches elsewhere go
                    tail = {q for q in keep if not boot(q) and q[1] <= yb + 9}
                    front = {}
                    for x, y in tail: front[y] = max(front.get(y, 0), x)
                    keep = {q for q in keep if boot(q)} | {q for q in tail if q[0] > front[q[1]] - 2}
                edge = {q for q, c in orig.items() if c[3] and dark(c) and any((q[0] + i, q[1] + j) in keep for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)))}
                if look not in SHORTS:       # bare leg just outside the tube, covered by the old cloth: the cloth takes it in
                    for _ in range(2):
                        for q in zone:
                            if q in nm or q in fm or q[1] >= hem - 1 or not bp[at(*q)][3] or not orig[q][3]: continue
                            for m in ((q[0] - 1, q[1]), (q[0] + 1, q[1]), (q[0], q[1] - 1), (q[0], q[1] + 1)):
                                if m in nm: nm[q] = nm[m]; break
                                if m in fm: fm[q] = fm[m]; break
                new = {}
                for q in set(fm) | set(nm):
                    x, y = q; n4 = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
                    if q in nm:
                        out = any(m not in nm and m not in fm and m[1] >= yb for m in n4)
                        seam = y > yb + 4 and any(m not in nm and m in fm for m in n4)
                        new[q] = BLACK if out or seam else light if -0.15 <= nm[q] <= 0.6 else mid
                    else:
                        out = any(m not in nm and m not in fm and m[1] >= yb for m in n4)
                        new[q] = BLACK if out else fars if fm[q] > 0.35 else fart
                for q in zone:
                    if q in keep or q in edge: continue
                    if q in new: p[at(*q)] = new[q] + (255,); continue
                    if orig[q][3] and (orig[q][:3] in cloth or dark(orig[q])) and not (boot(q) and look not in SHORTS and q[1] >= hem - 1):
                        p[at(*q)] = (0, 0, 0, 0)
                        if bp[at(*q)][3] and look not in SHORTS: p[at(*q)] = BLACK + (255,)      # skin the old cloth covered stays covered
        for r in (0, 1):             # whiskers of outline left on the cloth
            for k in range(N):
                if ang[k] % 360 or poses[L['near'][k]]['name'].startswith(IDLE): continue
                on = lambda x, y: 0 <= x < 64 and 0 <= y < 64 and (p[k * 64 + x, r * 64 + y][3] or bp[k * 64 + x, r * 64 + y][3])
                for _ in range(2):
                    for x, y in [(x, y) for y in range(42 + rdy[k], 58) for x in range(64) if p[k * 64 + x, r * 64 + y][3]
                                 and sum(not on(x + i, y + j) for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))) >= 3]:
                        p[k * 64 + x, r * 64 + y] = (0, 0, 0, 0); bp[k * 64 + x, r * 64 + y] = (0, 0, 0, 0)
        im.save(path)


for s in sys.argv[1:]: main(s)
