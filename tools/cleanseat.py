"""cleanseat.py STATE : redraws the seat of every kneeling, lying and chest-down frame as one clean cloth shape, in place of
hipfill.py + seatfill.py (their nearest-colour copies smeared belt red into the red and lamellar armour). Rows from the belt
(body bob) down to 54, from the back edge to the belt tail: the back contour runs straight down from the hip and rounds in at the calf, so
the notch between hip and thigh closes; slits, seams and skin go; interior = the outfit's cloth tone, shade beside the outline. Belts
and hip plates are kept. Shorts too. E and W rows, faceFlip read from the spec. 64 px sheets; run before widen."""
import json, os, sys
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'production/source/characters/anim/male')
PLATES = ['male-studded-leather', 'male-scale-coat', 'male-lamellar', 'male-plate-harness']
SHORTS = ['male-muay-thai-shorts', 'male-boxing-trunks']
LOOKS = ['male-gi', 'male-red-armor', 'male-blue-armor'] + PLATES + SHORTS
TONES = {   # (cloth, shade) of each outfit's trousers: fixed, so the seat does not flicker between frames
    'male-gi': ((248, 238, 224), (221, 205, 180)), 'male-red-armor': ((255, 255, 255), (173, 173, 173)), 'male-blue-armor': ((255, 255, 255), (173, 173, 173)),
    'male-studded-leather': ((76, 68, 72), (51, 45, 48)), 'male-scale-coat': ((78, 82, 106), (56, 59, 78)), 'male-lamellar': ((108, 114, 130), (61, 64, 81)),
    'male-plate-harness': ((106, 111, 122), (68, 72, 82)), 'male-muay-thai-shorts': ((200, 30, 44), (138, 15, 30)), 'male-boxing-trunks': ((47, 95, 207), (29, 60, 148))}
X0, X1, Y1 = 24, 36, 55
red = lambda p: p[0] > p[2] + 60 and p[0] > p[1] + 60
blue = lambda p: p[2] > p[0] + 50 and p[2] > p[1] + 50
dark = lambda p: sum(p[:3]) < 60


def contour(left, top):
    """the back edge as one line: straight down from the hip, rounded in over the last two rows above the calf"""
    hip = min(x for y, x in left.items() if y <= max(top + 1, 49))
    return {y: hip + (2 if y >= 54 else 1 if y == 53 else 0) for y in range(top, Y1 + 1)}


def bridge(L, cp, lp, at, mid, shade):
    """sprawled with straight legs: the waist and the thigh pieces of the shorts part at the hip; the rows between them are closed
    across the whole width, outline on both edges"""
    solid = lambda x, y: cp[at(x, y)][3] > 0
    gap = [y for y in range(38, 52) if not any(solid(x, y) for x in range(31, 36))]
    if not gap or len(gap) > 6: return
    a, b = gap[0] - 2, gap[-1] + 3                                   # whole cloth rows on either side of the two outlines
    if sum(lp[at(x, b)][3] > 0 and not dark(lp[at(x, b)]) for x in range(20, 50)) < 4: return   # the calf, not the shorts' thigh
    ext = lambda y: (lambda xs: (min(xs), max(xs)))([x for x in range(20, 50) if solid(x, y)])
    (l0, r0), (l1, r1) = ext(a), ext(b)
    for y in range(a, b + 1):
        t = (y - a) / (b - a); l, r = round(l0 + (l1 - l0) * t), round(r0 + (r1 - r0) * t)
        for x in range(20, 50):
            q = at(x, y); c = (0, 0, 0, 0) if x < l or x > r else ((0, 0, 0) if x in (l, r) else shade if x == l + 1 else mid) + (255,)
            if c[3]: lp[q] = cp[q] = c


def turned(L, cp, bp, lp, look, belt, at):
    """a frame lying on its back or chest-down, worked in its own upright pixels: the buttock runs straight down from the hip
    and rounds into the underside of the near thigh (B); with straight legs it slopes into the back of the leg instead"""
    solid = lambda x, y: cp[at(x, y)][3] > 0
    mid, shade = TONES[look]
    top = 35 if look not in SHORTS else 36
    xs = [x for y in range(36, 40) for x in range(X0, 36) if solid(x, y)]
    if not xs: return 0
    if look in SHORTS: bridge(L, cp, lp, at, mid, shade)
    hip, B = max(min(xs), 27), 38
    while B < 56 and solid(35, B + 1): B += 1
    straight = B > 51
    if straight:
        B = 47; foot = min([x for x in range(X0, 36) if solid(x, 47)] or [hip])
        edge = {y: hip if y < 41 else round(hip + (foot - hip) * (y - 41) / 6) for y in range(top, B + 1)}
    else:
        edge = {y: hip + {B: 4, B - 1: 2, B - 2: 1}.get(y, 0) for y in range(top, B + 1)}
    if look in PLATES:
        rows = [y for y in range(40, B) if sum(solid(x, y) and dark(cp[at(x, y)]) for x in range(28, 34)) >= 5]
        top = ((rows[-1] if look == 'male-lamellar' else rows[0]) if rows else B - 4) + 1
        if not straight and B < top + 2:      # the plates hang past the thigh: a little cloth still closes under them
            B = top + 2; edge = {y: hip + {B: 4, B - 1: 2, B - 2: 1}.get(y, 0) for y in range(top, B + 1)}
    n = 0
    for y in range(top, B + (0 if straight else 7)):
        for x in range(X0, 34 if y > B else X1):
            q = at(x, y); inbelt = lambda a, b: lp[at(a, b)][3] and belt(lp[at(a, b)])
            if y > B or x < edge[y]:
                if y >= B - 3 and not straight: lp[q] = (0, 0, 0, 0); bp[q] = (0, 0, 0, 0)
                continue
            if inbelt(x, y) or inbelt(x + 1, y) and dark(cp[q]): break
            if inbelt(x, y - 1) and dark(cp[q]): continue
            out = x == edge[y] or not straight and (y == B or x < edge.get(y + 1, 0))
            c = (0, 0, 0) if out else shade if x == edge[y] + 1 or not straight and y == B - 1 else mid
            if lp[q] != c + (255,): lp[q] = c + (255,); n += 1
    if not straight:      # what is left of the old lobes under the new edge, from the back up to the thigh or the calf
        for y in range(B + 1, B + 7):
            for x in list(range(16, X0)) + [x for x in (35, 34) if not solid(36, y)]:
                q = at(x, y); lp[q] = (0, 0, 0, 0); bp[q] = (0, 0, 0, 0)
    return n


def threads(img, k, r):
    """one-pixel lines, 3 px or longer with nothing on either side, left behind by a turned leg band"""
    p = img.load(); ox, oy = k * 64, r * 64
    on = lambda x, y: 0 <= x < 64 and 0 <= y < 64 and p[ox + x, oy + y][3] > 0
    for swap in (0, 1):
        g = (lambda a, b: on(b, a)) if swap else on
        thin = {(a, b) for a in range(64) for b in range(64) if g(a, b) and not g(a - 1, b) and not g(a + 1, b)}
        for a, b in sorted(thin):
            if (a, b - 1) in thin: continue
            e = b
            while (a, e + 1) in thin: e += 1
            if e - b >= 2:
                for c in range(b, e + 1): p[(ox + c, oy + a) if swap else (ox + a, oy + c)] = (0, 0, 0, 0)


def crumbs(L, body, k, r):
    """loose cloth pixels left beside the outline: open on three sides or more"""
    p, b = L.load(), body.load(); ox, oy = k * 64, r * 64
    on = lambda x, y: 0 <= x < 64 and 0 <= y < 64 and (p[ox + x, oy + y][3] or b[ox + x, oy + y][3])
    for _ in range(3):
        loose = [(x, y) for y in range(64) for x in range(64) if p[ox + x, oy + y][3] and not dark(p[ox + x, oy + y])
                 and sum(not on(x + a, y + c) for a, c in ((1, 0), (-1, 0), (0, 1), (0, -1))) >= 3]
        for x, y in loose: p[ox + x, oy + y] = (0, 0, 0, 0)


def main(st, only_turned=False, snap={}):
    spec = json.load(open(f'{D}/{st}.json')); N = spec['frames']
    ang = (spec.get('bodyRotation') or {}).get('angle') or [0] * N
    bob = (spec.get('bob') or {}).get('dy')
    flip = spec.get('faceFlip') or [False] * N
    if not bob: sys.exit(f'{st}: no body bob in the spec ({list(spec)})')
    body = Image.open(f'{D}/{st}/body.png').convert('RGBA'); assert body.width == N * 64
    bare = body.copy(); bp = body.load()
    rot = spec.get('bodyRotation') or {}
    for look in LOOKS:
        path = f'{D}/{st}/{look}.png'
        if not os.path.exists(path): continue
        belt = blue if look == 'male-blue-armor' else red if look in ('male-gi', 'male-red-armor') else (lambda p: False)
        L = Image.open(path).convert('RGBA'); lp = L.load(); comp = bare.copy(); comp.alpha_composite(L); cp = comp.load(); n = 0
        for r in (0, 1):
            for k in range(N):
                if ang[k] % 360:
                    if (rot.get('groundSnap') or [False] * N)[k] and k not in snap: print(f'{st} frame {k}: ground-snapped, seat not redrawn'); continue
                    def at(x, y, k=k, r=r):
                        u, v = (63 - x if flip[k] else x) - 32, y - 44
                        for _ in range(ang[k] // 90 % 4): u, v = -v, u
                        X, Y = u + 32 + rot['dx'][k], v + 44 + rot['dy'][k] + snap.get(k, 0)
                        X, Y = min(max(X, 0), 63), min(max(Y, 0), 63)
                        return k * 64 + (63 - X if r else X), r * 64 + Y
                    n += turned(L, cp, bp, lp, look, belt, at); continue
                if only_turned: continue
                mirror = (r == 1) != bool(flip[k])
                at = lambda x, y: (k * 64 + (63 - x if mirror else x), r * 64 + y)
                inbelt = lambda x, y: lp[at(x, y)][3] and belt(lp[at(x, y)])
                mid, shade = TONES[look]
                top = 44 + int(bob[k]) - 10
                if look in SHORTS: top += 1
                if look in PLATES:
                    rows = [y for y in range(top + 4, Y1) if sum(dark(cp[at(x, y)]) and cp[at(x, y)][3] > 0 for x in range(28, 34)) >= 5]
                    top = ((rows[-1] if look == 'male-lamellar' else rows[0]) if rows else Y1 - 3) + 1
                left = {}
                for y in range(top, Y1 + 1):
                    xs = [x for x in range(X0, X1) if cp[at(x, y)][3]]
                    if xs: left[y] = xs[0]
                if len(left) < 2: continue
                left = contour(left, top)
                for y in range(top, Y1):
                    for x in range(left.get(y, 99), X1):
                        q = at(x, y)
                        if inbelt(x, y): break                       # the belt tail: the thigh starts beyond it
                        if x + 1 < 64 and inbelt(x + 1, y) and dark(cp[q]): break   # its outline
                        if inbelt(x, y - 1) and dark(cp[q]): continue
                        c = (0, 0, 0) if x == left[y] else shade if x == left[y] + 1 else mid
                        if lp[q] != c + (255,): lp[q] = c + (255,); n += 1
        for r in (0, 1):
            for k in range(N):
                if ang[k] % 360: threads(L, k, r); crumbs(L, body, k, r)
        L.save(path); print(st, look, n)
    for r in (0, 1):
        for k in range(N):
            if ang[k] % 360: threads(body, k, r)
    body.save(f'{D}/{st}/body.png')


if __name__ != '__main__': pass
elif sys.argv[1] == '--turned':      # --turned STATE RENDERLOG: the turned frames only; ground-snapped ones too, their drop read from the render log
    main(sys.argv[2], True, {int(l.split()[1]): int(l.split()[2]) for l in open(sys.argv[3]) if l.startswith('SNAP ')})
else:
    for s in sys.argv[1:]: main(s)
