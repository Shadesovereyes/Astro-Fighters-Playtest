"""Close the bare-skin notch at the buttock/back of the thigh on kneeling frames (Christopher 2026-11-30, Mount Muscle Out:
"the buttock looks like there is a chunk missing"). Where the body layer shows past the side edge of an outfit's pants in
the hip band, the outfit is extended over it: an outline pixel stays an outline, other pixels take the outfit colour
next to them. Run after rendering.  usage: hipfill.py STATE FRAMES(a-b) ROW0 ROW1            side edges (upright kneeling frames)
       hipfill.py STATE FRAMES(a-b) v COL0 COL1           top edge, columns COL0-COL1 in the E row (mirrored in W): a body
                                                          lying chest-down, whose buttock is on top (Side Control top)"""
import sys, glob, os
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from headmask import head_pixels, head_guard
D = '/home/user/astro-fighters-playtest/production/source/characters/anim/male/'
st, fr = sys.argv[1], sys.argv[2]; V = sys.argv[3] == 'v'
y0, y1 = (int(sys.argv[4]), int(sys.argv[5])) if V else (int(sys.argv[3]), int(sys.argv[4]))
a, b = map(int, fr.split('-'))
B = Image.open(D + st + '/body.png').convert('RGBA')
HEAD = head_pixels(D + st)   # never fill over the head
for L in sorted(glob.glob(D + st + '/male-*.png')):
    G = Image.open(L).convert('RGBA'); n = 0
    keep = head_guard(D + st, G, HEAD)
    for f in range(a, b + 1):
        for r in range(G.height // 64):
            ox, oy = f * 64, r * 64
            if V:
                dark = lambda c: sum(c[:3]) < 90
                cols = range(y0, y1 + 1) if r == 0 else range(63 - y1, 64 - y0)
                for x in cols:
                    ys = [y for y in range(64) if G.getpixel((ox + x, oy + y))[3]]
                    if not ys: continue
                    top = min(ys); y = top - 1
                    while y >= 0 and top - y <= 3 and B.getpixel((ox + x, oy + y))[3] and not G.getpixel((ox + x, oy + y))[3]: y -= 1
                    last = y + 1
                    if last == top: continue
                    out = G.getpixel((ox + x, oy + top)); inner = G.getpixel((ox + x, oy + top + 1))
                    fill = inner if dark(out) and inner[3] and not dark(inner) else out
                    for yy in range(last, top):
                        G.putpixel((ox + x, oy + yy), (3, 1, 1, 255) if yy == last and dark(B.getpixel((ox + x, oy + yy))) else fill); n += 1
                    if dark(out): G.putpixel((ox + x, oy + top), fill)
                continue
            for y in range(y0, y1 + 1):
                xs = [x for x in range(64) if G.getpixel((ox + x, oy + y))[3]]
                if not xs: continue
                for side, edge, step in (('l', min(xs), -1), ('r', max(xs), 1)):
                    x = edge + step
                    while 0 <= x < 64 and abs(x - edge) <= 3 and B.getpixel((ox + x, oy + y))[3] and not G.getpixel((ox + x, oy + y))[3]:
                        x += step
                    last = x - step
                    if last == edge: continue
                    out = G.getpixel((ox + edge, oy + y)); inner = G.getpixel((ox + edge - step, oy + y))
                    dark = lambda c: sum(c[:3]) < 90
                    fill = inner if dark(out) and inner[3] and not dark(inner) else out
                    xx = edge + step
                    while xx != last + step:
                        bp = B.getpixel((ox + xx, oy + y))
                        G.putpixel((ox + xx, oy + y), (3, 1, 1, 255) if xx == last and dark(bp) else fill); n += 1
                        xx += step
                    if dark(out): G.putpixel((ox + edge, oy + y), fill)
    n -= keep(G)
    G.save(L); print(os.path.basename(L), n)
