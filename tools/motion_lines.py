"""Motion lines that grow along the striking fist's real path (Christopher 2026-12-07 16:12 ET: no basic arrow/glyph cues;
subtle motion lines that grow in the direction of movement, or motion blur).

For each frame from `start` up to (not including) the impact frame, the fist's tip is found on the arm layer (near arm:
arms.png, far arm: far-arm.png; most forward pixel). On frame j two thin lines follow the path of the tip through frames
start..j, offset to either side of the path, so they lengthen frame by frame as the fist travels; the newest segment is
white, older segments light grey, the oldest dithered. Nothing is drawn on the impact frame (impact frames carry no smear),
and nothing over the fighter's own body (drawn behind every figure layer present). E is drawn, W is its mirror.

usage: python3 tools/motion_lines.py <state> <near|far> <start> <impact> [--gap 2]"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ANIM = ROOT / 'production/source/characters/anim/male'
F = 64
WHITE, GREY = (255, 255, 255, 255), (227, 227, 227, 230)

def tip(a, k, row, band=None):
    cell = a[row * F:(row + 1) * F, k * F:(k + 1) * F, 3].copy()
    if band: cell[:band[0]] = 0; cell[band[1]:] = 0
    ys, xs = np.nonzero(cell)
    if not len(xs): return None
    i = max(range(len(xs)), key=lambda i: (xs[i], -ys[i]))
    return float(xs[i]) - 1.5, float(ys[i]) + 1.5   # just inside the knuckles

def line(p, q):
    n = int(max(abs(q[0] - p[0]), abs(q[1] - p[1]))) + 1
    return [(round(p[0] + (q[0] - p[0]) * t / max(n - 1, 1)), round(p[1] + (q[1] - p[1]) * t / max(n - 1, 1))) for t in range(n)]

def arc_main(state, side, start, impact, S, C, gap=2):
    """curved strikes (hooks, overhand, shovel): the fist's 2D travel is only a few px in profile, so the lines follow an
    implied curve: a quadratic Bezier from S through control C to the fist (S, C relative to the impact fist, E facing).
    On each pre-impact frame the curve is drawn from S up to that frame's share of it and shifted so its newest end sits
    on that frame's fist, so the lines lengthen frame by frame. Two parallel lines (offset by gap), newest part white,
    middle light grey, oldest dithered. Not drawn over the fighter's body, arms or gi; none on the impact frame."""
    d = ANIM / state; anim = json.loads((d / 'animation.json').read_text())
    rows = anim['sheetLayout']['rows']; re_, rw = rows.index('E'), rows.index('W')
    arm = np.array(Image.open(d / ('arms.png' if side == 'near' else 'body.png')).convert('RGBA'))
    occ = np.maximum.reduce([np.array(Image.open(d / f).convert('RGBA'))[..., 3] for f in ('body.png', 'arms.png', 'male-gi.png') if (d / f).exists()])
    fxp = d / 'fx.png'; fx = np.array(Image.open(fxp).convert('RGBA'))
    B = lambda u: ((1 - u) ** 2 * S[0] + 2 * (1 - u) * u * C[0], (1 - u) ** 2 * S[1] + 2 * (1 - u) * u * C[1])
    n = impact - start
    for j in range(n):
        k = start + j; t = tip(arm, k, re_, None if side == 'near' else (14, 40))
        if not t: continue
        f = (j + 1) / (n + 1); end = B(f); steps = 40
        for side_off in (-gap, gap):
            prev = None
            for i in range(steps + 1):
                u = f * i / steps; p = B(u); q = B(min(u + 0.01, 1)); dx, dy = q[0] - p[0], q[1] - p[1]; L = max((dx * dx + dy * dy) ** .5, 1e-6)
                x = round(t[0] + p[0] - end[0] - dy / L * side_off); y = round(t[1] + p[1] - end[1] + dx / L * side_off)
                if (x, y) == prev: continue
                prev = (x, y); age = i / steps
                if age < 0.4 and (x + y) % 2: continue
                if not (0 <= x < F and 0 <= y < F) or occ[re_ * F + y, k * F + x]: continue
                col = WHITE if age > 0.75 else GREY
                fx[re_ * F + y, k * F + x] = col; mx = F - 1 - x
                if not occ[rw * F + y, k * F + mx]: fx[rw * F + y, k * F + mx] = col
    Image.fromarray(fx).save(fxp)
    anim.setdefault('motionLines', []).append({'rule': 'Christopher 2026-12-07: subtle motion lines grow along the strike curve before impact, none on the impact frame', 'arm': side, 'frames': [start, impact - 1], 'curve': {'S': S, 'C': C}})
    (d / 'animation.json').write_text(json.dumps(anim, indent=2))
    print(state, 'curve lines', side, start, impact)

def main(state, side, start, impact, gap=2):
    d = ANIM / state; anim = json.loads((d / 'animation.json').read_text())
    rows = anim['sheetLayout']['rows']; re_, rw = rows.index('E'), rows.index('W')
    arm = np.array(Image.open(d / ('arms.png' if side == 'near' else 'body.png')).convert('RGBA'))   # the far arm is drawn in body.png: its fist is the body's most forward pixel between rows 14 and 40
    figs = [np.array(Image.open(d / f).convert('RGBA'))[..., 3] for f in set(anim['layers'].values()) if f != 'fx.png' and (d / f).exists()]
    occ = np.maximum.reduce(figs) if figs else None
    fxp = d / 'fx.png'
    fx = np.array(Image.open(fxp).convert('RGBA')) if fxp.exists() else np.zeros_like(arm)
    pts = [tip(arm, k, re_, None if side == 'near' else (14, 40)) for k in range(start, impact)]
    for j in range(1, len(pts)):
        k = start + j; path = [p for p in pts[:j + 1] if p]
        if len(path) < 2: continue
        for si, (p, q) in enumerate(zip(path, path[1:])):
            dx, dy = q[0] - p[0], q[1] - p[1]; L = max((dx * dx + dy * dy) ** .5, 1e-6)
            nx, ny = -dy / L, dx / L
            newest = si == len(path) - 2; oldest = si == 0 and len(path) > 2
            col = WHITE if newest else GREY
            for off in (-gap, gap + 1):
                for n, (x, y) in enumerate(line((p[0] + nx * off, p[1] + ny * off), (q[0] + nx * off, q[1] + ny * off))):
                    if oldest and n % 2: continue
                    if not (0 <= x < F and 0 <= y < F): continue
                    if occ is not None and occ[re_ * F + y, k * F + x]: continue
                    fx[re_ * F + y, k * F + x] = col
                    mx = F - 1 - x
                    if occ is None or not occ[rw * F + y, k * F + mx]: fx[rw * F + y, k * F + mx] = col
    Image.fromarray(fx).save(fxp)
    if 'fx' not in anim['layers']: anim['layers']['fx'] = 'fx.png'
    anim.setdefault('motionLines', []).append({'rule': 'Christopher 2026-12-07: subtle motion lines grow along the fist path before impact, none on the impact frame', 'arm': side, 'frames': [start + 1, impact - 1]})
    (d / 'animation.json').write_text(json.dumps(anim, indent=2))
    print(state, 'motion lines', side, start, impact)

if __name__ == '__main__':
    a = sys.argv[1:]
    if '--arc' in a:
        i = a.index('--arc'); v = [float(x) for x in a[i + 1:i + 5]]; arc_main(a[0], a[1], int(a[2]), int(a[3]), v[:2], v[2:]); sys.exit()
    main(a[0], a[1], int(a[2]), int(a[3]), int(a[a.index('--gap') + 1]) if '--gap' in a else 2)
