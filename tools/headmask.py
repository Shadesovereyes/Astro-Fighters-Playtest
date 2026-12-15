"""Head guard for the seat clean-ups (hipfill.py, seatfill.py). Christopher 2026-12-15, Yoko Wakare Arm bar: "what is going
on with this characters head?" - on lying and seated frames the head falls inside the seat rows, and the skin/hole fill
painted gi cloth over the face. A fill may never add outfit pixels on the head: every pixel within R of an eye pixel
(any *-eyes layer, per frame and facing row) is restored to what the layer held before the fill.
usage (as a module): keep = head_guard(STATE_DIR, G); ...fill G...; keep(G)"""
import glob
from PIL import Image

R = 9   # the head is ~10 px across; the eye sits at the front of the face, so 9 px reaches the back of the skull


def head_pixels(sdir):
    E = [Image.open(p).convert('RGBA') for p in glob.glob(sdir + '/*-eyes.png')]
    if not E: return set()
    W, H = E[0].size
    eyes = {(x, y) for im in E for y in range(H) for x in range(W) if im.getpixel((x, y))[3]}
    out = set()
    for (x, y) in eyes:
        cx, cy = x // 64 * 64, y // 64 * 64   # stay inside this frame's cell
        for yy in range(max(cy, y - R), min(cy + 64, y + R + 1)):
            for xx in range(max(cx, x - R), min(cx + 64, x + R + 1)):
                out.add((xx, yy))
    return out


def head_guard(sdir, G, mask=None):
    mask = head_pixels(sdir) if mask is None else mask
    before = {p: G.getpixel(p) for p in mask}
    def keep(G):
        n = 0
        for p, c in before.items():
            if G.getpixel(p) != c: G.putpixel(p, c); n += 1
        return n
    return keep
