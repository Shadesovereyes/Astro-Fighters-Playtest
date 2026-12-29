"""Contact solver for paired clips (balance-sheet throws v2, 2026-12-15).

Places a hand or a foot of one fighter on a point of the other, through the pair offset, the W mirror, faceFlip and
the quarter-turn bodyRotation, so grips and foot contacts are solved rather than guessed.

Frames are the throws_sheet frame dicts (bob, lean, ln/lf, an/af, root, rot=(angle, dx, dy, snap), flip). Pair space
is the preview cell: the E fighter (A) at x 0, the W fighter (B) at partnerDx (27), both plus their cumulative root
motion. A rotated frame used for contact must not ground-snap (its shift is unknown before render): give it dy.

Rig anatomy (64 px frame): shoulder pivot (32, 23); arm two 8 px links (upper to the elbow, forearm + hand); leg hip at
about (32, 42-44), thigh ~7, shin ~7, ankle to sole ~6; body-rotation pivot (32, 44)."""
import math

PIV = (32, 44)
SHOULDER = (32, 23)
UPPER = FORE = 8
THIGH = SHIN = 7


def _rot_fwd(p, q):
    """q clockwise quarter turns of a point relative to the pivot (renderer: (x, y) -> (-y, x) per turn)."""
    x, y = p
    for _ in range(q % 4): x, y = -y, x
    return x, y


def to_pair(fr, p, who, origin):
    """frame-local upright point -> pair space. who 'A' (E) or 'B' (W, mirrored); origin = (ox, oy) of the actor."""
    x, y = p
    bob = fr.get('bob') or (0, 0, 0)
    y += bob[1] if y < 21 else bob[0]                               # bob drops the body (head by its own amount)
    rot = fr.get('rot') or (0, 0, 0, False)
    a, dx, dy = rot[0], rot[1], rot[2]
    if who == 'B': x = 63 - x                                     # the W row is the E frame mirrored
    if fr.get('flip'): x = 63 - x                                  # faceFlip mirrors about the frame
    px = PIV[0] if who == 'A' else 63 - PIV[0]
    q = (a // 90) % 4 if who == 'A' else (-a // 90) % 4          # a mirrored direction turns the other way
    rx, ry = _rot_fwd((x - px, y - PIV[1]), q)
    ddx = dx if who == 'A' else -dx
    return origin[0] + rx + px + ddx, origin[1] + ry + PIV[1] + dy


def to_local(fr, P, who, origin):
    """pair-space point -> the actor's own upright frame coordinates (inverse of to_pair)."""
    rot = fr.get('rot') or (0, 0, 0, False)
    a, dx, dy = rot[0], rot[1], rot[2]
    px = PIV[0] if who == 'A' else 63 - PIV[0]
    q = (a // 90) % 4 if who == 'A' else (-a // 90) % 4
    ddx = dx if who == 'A' else -dx
    x, y = P[0] - origin[0] - ddx - px, P[1] - origin[1] - dy - PIV[1]
    x, y = _rot_fwd((x, y), (4 - q) % 4)
    x, y = x + px, y + PIV[1]
    if fr.get('flip'): x = 63 - x
    if who == 'B': x = 63 - x
    return x, y


# Hip bend (character-posed lean.bend "hip"): the trunk above the waist tilts as one rigid piece instead of being sheared.
# BEND = True makes the solver follow it (holds_sheet sets it); the numbers are the male profile rig's.
BEND = False
B_PX, B_PY, B_H, B_LUMBAR, B_SHOULDER, B_NECK_X, B_MAX = 33.5, 39, 6, 4, 23, 32, math.radians(72)


def _spine(th, h, step=0.1):
    X = Y = 0.0; n = int(round(h / step))
    phi = lambda t: 0 if t <= B_H else th * min(1, (t - B_H) / B_LUMBAR)
    for i in range(n):
        a = phi((i + 0.5) * step); X += math.sin(a) * step; Y += math.cos(a) * step
    return X, Y, phi(h)


_theta = {}
def tilt(ln):
    """the trunk's tilt (radians) for a lean (pelvis, head)"""
    want = ln[1] - ln[0]
    if want not in _theta:
        lo, hi = -B_MAX, B_MAX
        for _ in range(30):
            m = (lo + hi) / 2
            if _spine(m, B_PY - B_SHOULDER - 0.5)[0] < want: lo = m
            else: hi = m
        _theta[want] = (lo + hi) / 2
    return _theta[want]


def bent(fr, p):
    """a body point of the upright rig moved by the frame's hip bend (the head rides upright on the neck point)"""
    ln = fr.get('lean') or (0, 0); x, y = p
    if y >= B_PY: return x + ln[0], y
    def fwd(fx, fy):
        X, Y, a = _spine(tilt(ln), B_PY - fy); u = fx - B_PX
        return B_PX + ln[0] + X + u * math.cos(a), B_PY - Y + u * math.sin(a)
    if y < B_SHOULDER:
        nx, ny = fwd(B_NECK_X + .5, B_SHOULDER - .5)
        return x + round(nx - B_NECK_X - .5) + (fr.get('neck', 0) if y <= 22 else 0), y + round(ny - B_SHOULDER + .5)
    return fwd(x + .5, y + .5)[0] - .5, fwd(x + .5, y + .5)[1] - .5


def shoulder(fr):
    """the arm pivot of a frame (bob moves the arms, the head lean shears the shoulders)."""
    b = fr.get('bob') or (0, 0, 0)
    ln = fr.get('lean') or (0, 0)
    if BEND:
        x, y = bent(fr, (B_NECK_X, B_SHOULDER)); return SHOULDER[0] + round(x - B_NECK_X), SHOULDER[1] + round(y - B_SHOULDER) + b[2]
    return SHOULDER[0] + ln[1], SHOULDER[1] + b[2]


def _ang(dx, dy):
    """band angle (degrees from straight down, negative = toward the facing side) of a direction."""
    return round(math.degrees(math.atan2(-dx, dy)))


def arm_to(fr, target, bend=1, reach=UPPER + FORE - 2):
    """band arm whose hand lands on target (frame-local). The hand sits ~2 px short of the arm's tip. bend +1 puts the
    elbow below/behind the shoulder-hand line (natural), -1 above it. Out of reach: straight toward the target."""
    sx, sy = shoulder(fr)
    dx, dy = target[0] - sx, target[1] - sy
    L = math.hypot(dx, dy)
    base = _ang(dx, dy)
    if L >= reach: return {'construction': 'band', 'angle': base, 'elbow': {'at': 8, 'angle': base}}
    u, f = UPPER, reach - UPPER
    c = (u * u + L * L - f * f) / (2 * u * L)
    off = math.degrees(math.acos(max(-1, min(1, c))))
    up = base + bend * off
    ex, ey = sx - math.sin(math.radians(up)) * u, sy + math.cos(math.radians(up)) * u
    return {'construction': 'band', 'angle': round(up), 'elbow': {'at': 8, 'angle': _ang(target[0] - ex, target[1] - ey)}}


def leg_to(name, hip, ankle, foot='toe30k', bend=1):
    """band leg from hip to ankle with 7/7 links; the knee bends forward of the hip-ankle line (bend +1, the anatomical
    direction for a leg whose shin should fold to the hamstring side when the line points down/back). Out of reach:
    straight. Returns a leg pose dict."""
    hx, hy = hip; ax, ay = ankle
    dx, dy = ax - hx, ay - hy
    L = math.hypot(dx, dy)
    if L >= THIGH + SHIN - 0.5:
        s = (THIGH + SHIN) / max(L, 1e-6)
        ax, ay = hx + dx * s, hy + dy * s
        kx, ky = hx + dx * THIGH / (THIGH + SHIN) * s, hy + dy * THIGH / (THIGH + SHIN) * s
    else:
        h = math.sqrt(max(0, THIGH * THIGH - (L / 2) ** 2))
        mx, my = hx + dx / 2, hy + dy / 2
        nx, ny = -dy / L, dx / L                                    # left normal of hip->ankle
        kx, ky = mx + bend * nx * h, my + bend * ny * h
    return {'name': name, 'construction': 'band', 'hipX': round(hx), 'hipRow': round(hy), 'kneeX': round(kx), 'kneeRow': round(ky),
            'ankle': [round(ax), round(ay)], 'foot': foot}


def dist(fr_a, pa, who_a, org_a, fr_b, pb, who_b, org_b):
    """pair-space distance between a point of one actor and a point of the other (contact check)."""
    A = to_pair(fr_a, pa, who_a, org_a); B = to_pair(fr_b, pb, who_b, org_b)
    return math.hypot(A[0] - B[0], A[1] - B[1]), A, B
