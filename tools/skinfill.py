"""Exposed seat skin -> nearest cloth of the same layer: rotseat's fill without its notch/crease pass, safe on upright and
seated frames whose belt sits low (Christopher 2026-12-17 "fix the seats of mat return": rotseat's notch pass ate the
seated Back Control taker's belt).

usage: python3 tools/skinfill.py STATE FRAMES        (FRAMES like 5-15)
Per seat layer (tools/seat_layers.py) and per row: body skin within rotseat.RADIUS px of the gi sash that neither the
layer nor the arms cover takes the colour of the nearest cloth pixel (never sash red)."""
import sys, json
import numpy as np
from PIL import Image
sys.path.insert(0, '/home/user/astro-fighters-playtest/tools')
import rotseat as R
from seat_layers import seat_layers

def run(st, fa):
    d = R.D + st + '/'; m = json.load(open(d + 'animation.json')); C = (m.get('frameSize') or [64, 64])[0]
    spec = json.load(open(R.D + st + '.json')); rows = len(spec['directions'])
    L = lambda l: np.array(Image.open(d + l + '.png').convert('RGBA'))
    body = L('body'); cover = (L('arms')[..., 3] > 0) | (L('far-arm')[..., 3] > 0); SASH = R.red_mask(L('male-gi'))
    for lay in seat_layers():
        try: g = L(lay[:-4])
        except FileNotFoundError: continue
        ch = 0
        for row in range(rows):
            for k in R.frames_arg(fa, spec['frames']):
                s = np.s_[row * C:row * C + C, k * C:k * C + C]; gs = g[s]; red = R.red_mask(gs); belt = SASH[s]
                if not belt.any(): continue
                ex = R.exposed(body, cover | (g[..., 3] > 0), k, row, C) & R.near(belt, R.RADIUS)
                rgb = gs[..., :3].astype(int)
                # the gi: light cloth, never the sash; armours (red/blue/leather/plate): any non-outline pixel of the layer
                cloth = (gs[..., 3] > 0) & ((rgb.sum(-1) > 420) & ~red if lay == 'male-gi.png' else (rgb.sum(-1) > 120))
                cy, cx = np.nonzero(cloth)
                if not ex.any() or not len(cy): continue
                for y, x in zip(*np.nonzero(ex)):
                    j = np.argmin((cy - y) ** 2 + (cx - x) ** 2); gs[y, x] = gs[cy[j], cx[j]]; ch += 1
                g[s] = gs
        if ch: Image.fromarray(g).save(d + lay); print(st, lay, ch, 'px filled')

if __name__ == '__main__':
    run(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
