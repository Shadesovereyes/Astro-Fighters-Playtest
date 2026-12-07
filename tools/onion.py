"""Whole-body onion trail (Christopher 2026-12-07 16:23 ET: fx that express the movement of the whole body may use motion
trails / onioning / blur on the whole body; fx for one limb must stay synced with that limb and never float off).

On each listed frame k, every layer sheet gains a dithered ghost of its own frame k-1 (checkerboard, full colour, every
look keeps its own ghost: ANIMATION_RULES own look), placed where frame k-1 stood relative to frame k (minus frame k's
root motion), and only where frame k's figure (union of all layers) is empty. E is drawn; W mirrors it.

usage: python3 tools/onion.py <state> k[,k...]"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ANIM = ROOT / 'production/source/characters/anim/male'
F = 64

def main(state, frames):
    d = ANIM / state; anim = json.loads((d / 'animation.json').read_text())
    rows = anim['sheetLayout']['rows']; re_, rw = rows.index('E'), rows.index('W')
    rm = anim.get('rootMotion', {}).get('E') or [[0, 0]] * anim['frames']
    names = [f for n, f in anim['layers'].items() if n != 'fx' and (d / f).exists()]
    sheets = {f: np.array(Image.open(d / f).convert('RGBA')) for f in names}
    union = np.maximum.reduce([a[..., 3] for a in sheets.values()])
    yy, xx = np.mgrid[0:F, 0:F]; checker = (xx + yy) % 2 == 0
    for f, a in sheets.items():
        out = a.copy()
        for k in frames:
            dx, dy = rm[k] if k < len(rm) else (0, 0)
            prev = a[re_ * F:(re_ + 1) * F, (k - 1) * F:k * F]
            ghost = np.zeros_like(prev)
            sx, sy = -int(dx), -int(dy)
            ys = slice(max(0, sy), min(F, F + sy)); yd = slice(max(0, -sy), min(F, F - sy))
            xs = slice(max(0, sx), min(F, F + sx)); xd = slice(max(0, -sx), min(F, F - sx))
            ghost[ys, xs] = prev[yd, xd]
            free = union[re_ * F:(re_ + 1) * F, k * F:(k + 1) * F] == 0
            m = (ghost[..., 3] > 0) & free & checker
            cell = out[re_ * F:(re_ + 1) * F, k * F:(k + 1) * F]; cell[m] = ghost[m]
            wcell = out[rw * F:(rw + 1) * F, k * F:(k + 1) * F]
            mw = m[:, ::-1] & (union[rw * F:(rw + 1) * F, k * F:(k + 1) * F] == 0)
            wcell[mw] = ghost[:, ::-1][mw]
        Image.fromarray(out).save(d / f)
    anim.setdefault('onion', []).append({'rule': 'Christopher 2026-12-07: whole-body movement shows a dithered ghost of the previous frame, per layer (own look)', 'frames': frames})
    (d / 'animation.json').write_text(json.dumps(anim, indent=2))
    print(state, 'onion', frames)

if __name__ == '__main__':
    main(sys.argv[1], [int(x) for x in sys.argv[2].split(',')])
