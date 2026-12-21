"""giface_clear.py <state> [frames]: clear gi-layer pixels that fall inside the head box (the hair bounding box, extended
7 rows down to the chin) on the given frames (default all). Some bob/lean combinations (body bob ~13-14 with a lowered
head: FHTOP, SEATED, the Anaconda kneel-up) make the gi renderer paint a cloth patch over the face (front chokes v1,
2026-12-21); the face skin and outline underneath are in the body layer."""
import sys, json
from PIL import Image
R = '/home/user/astro-fighters-playtest/production/source/characters/anim/male/'
st = sys.argv[1]; d = R + st + '/'; sp = json.load(open(d[:-1] + '.json')); n = sp['frames']
frames = set(range(n))
if len(sys.argv) > 2:
    frames = set()
    for part in sys.argv[2].split(','):
        a, _, b = part.partition('-'); frames.update(range(int(a), int(b or a) + 1))
m = json.load(open(d + 'animation.json')); C = (m.get('frameSize') or [64])[0]
gp = d + 'male-gi.png'; g = Image.open(gp).convert('RGBA'); h = Image.open(d + 'fade-hair.png').convert('RGBA')
tot = 0
for row in range(len(sp['directions'])):
    for k in frames:
        hb = h.crop((k * C, row * C, k * C + C, row * C + C)).getbbox()
        if not hb: continue
        x0, y0, x1, y1 = hb
        for y in range(y0, min(C, y1 + 7)):
            for x in range(x0, x1):
                X, Y = k * C + x, row * C + y
                if g.getpixel((X, Y))[3]: g.putpixel((X, Y), (0, 0, 0, 0)); tot += 1
g.save(gp); print(st, 'cleared', tot)
