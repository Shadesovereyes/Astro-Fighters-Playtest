"""Caster-centred field at its real AoE size (EMP Field v4, Christopher 2026-11-03: one field, with the small in-clip dome's look at the radius-2 size; v3, Christopher 2026-11-03: the field covers a radius of 2): a wide
scene on a faint hex underlay (testbed hexStep 34, pointy hexes), the caster on the centre hex facing E, fighters on hexes
1, 2 and 3 to the east facing W. From the active frame the field radiates outward to (radius + 0.5) * hexStep * sqrt(3),
the size the testbed gives the Guardian Barrier dome, then stands crackling with pulses running outward; fighters inside
play the target state on loop once the wave front has passed them; the fighter on hex 3 stays outside in its guard.
usage: astro_field.py anim A B active radius out"""
import json, sys, os, math, random
from PIL import Image, ImageDraw
anim, A, B, act, radius, out = sys.argv[1:7]; act, radius = int(act), int(radius)
LAY = ['far-arm', 'body', 'skin-fx', 'male-gi', 'fade-hair', 'brown-eyes', 'arms', 'arms-fx', 'fx']
HS = 34; HW = HS * math.sqrt(3); R = (radius + 0.5) * HW; RY = R * 0.92
W, H = int(2 * R + 2 * HW) + 40, int(RY) + 70; CX = W // 2 - int(HW)
FEET = H - 30; CY = FEET   # v4: the dome stands on the caster's floor line
MINT, GREEN, DEEP, WHITE = (0xb8, 0xff, 0xc8), (0x39, 0xe7, 0x5f), (0x14, 0xa0, 0x3c), (255, 255, 255)
def cell(state, k, d, x, img):
    s = json.load(open(os.path.join(anim, state + '.json'))); row = s['directions'].index(d); k = min(k, s['frames'] - 1)
    for l in LAY:
        p = os.path.join(anim, state, l + '.png')
        if os.path.exists(p): img.alpha_composite(Image.open(p).convert('RGBA').crop((k * 64, row * 64, k * 64 + 64, row * 64 + 64)), (x - 32, FEET - 63))
def hexes(img):
    d = ImageDraw.Draw(img)
    for q in range(-4, 5):
        for r in range(-2, 3):
            x = CX + HW * (q + r / 2); y = FEET + 1.5 * HS * r * 0.5   # rows squashed by half: the arena's floor is seen at an angle
            dist = max(abs(q), abs(r), abs(q + r)); col = (0x9a, 0xd8, 0xa8, 120) if dist <= radius else (0xa8, 0xae, 0xbb, 90)
            pts = [(x + HS * math.cos(math.radians(60 * i - 30)), y + HS * 0.5 * math.sin(math.radians(60 * i - 30))) for i in range(6)]
            d.polygon(pts, outline=col)
rnd = random.Random(5); ARCS = [(rnd.uniform(0, 2 * math.pi), rnd.randint(4, 9)) for _ in range(40)]
def field(img, t, grow):   # v4: a dome standing on the floor line, the in-clip dome's look: jagged white / mint / green arc, dotted deep-green inner shell, arcs crawling over it, dotted pulse domes running outward
    lay = Image.new('RGBA', img.size); px = lay.load(); r0, h0 = R * grow, RY * grow
    def put(x, y, c, a):
        x, y = round(x), round(y)
        if 0 <= x < W and 0 <= y < H and y <= FEET + 1:
            o = px[x, y]
            if o[3] < a: px[x, y] = c + (a,)
    n = max(64, int(r0 * 5))
    for i in range(n + 1):
        a = math.pi * i / n; j = rnd.choice((-1, 0, 0, 0, 1)) if i % 9 == 0 else 0
        for k_, c in ((0, WHITE), (1, MINT), (2, GREEN)):
            put(CX + (r0 - k_ - j) * math.cos(a), CY - (h0 - k_ - j) * math.sin(a), c, 235 if k_ < 2 else 200)
        if i % 4 == 0: put(CX + (r0 - 6) * math.cos(a), CY - (h0 - 6) * math.sin(a), DEEP, 200)
    for a0, L in ARCS[:int(10 + 30 * grow)]:   # arcs crawling over the shell
        a = (a0 + t * 0.21) % math.pi; x, y = CX + (r0 - 1) * math.cos(a), CY - (h0 - 1) * math.sin(a)
        for s_ in range(L):
            a2 = a + rnd.uniform(-1.2, 1.2) + math.pi; x += math.cos(a2) * 0.9; y -= math.sin(a2) * 0.9
            put(x, y, WHITE if s_ < 2 else MINT, 220)
    for ph in ((t % 6) / 6, ((t + 3) % 6) / 6) if grow >= 1 else ():   # dotted pulse domes radiating outward
        rr, hh = R * (0.2 + 0.8 * ph), RY * (0.2 + 0.8 * ph); m = int(rr * 5)
        for i in range(m + 1):
            if i % 3 == 2: continue
            a = math.pi * i / m; put(CX + rr * math.cos(a), CY - hh * math.sin(a), MINT if i % 3 else GREEN, int(170 * (1 - ph) + 40))
    img.alpha_composite(lay)
sa = json.load(open(os.path.join(anim, A + '.json'))); sb = json.load(open(os.path.join(anim, B + '.json')))
na, nb = sa['frames'], sb['frames']; n = na + 12; RISE = 5; frames = []
for t in range(n):
    img = Image.new('RGBA', (W, H), (0xc8, 0xcd, 0xd7, 255)); hexes(img)
    grow = 0 if t < act else min(1.0, (t - act + 1) / RISE); fade = 1.0
    if grow: field(img, t, 1 - (1 - grow) ** 2)
    cell(A, min(t, na - 1), 'E', CX, img)
    for h in (1, 2, 3):
        x = round(CX + HW * h); front = R * (1 - (1 - grow) ** 2)
        if h <= radius and grow and front >= HW * h - 10: cell(B, (t - act) % nb, 'W', x, img)
        else: cell(A, 0, 'W', x, img)
    frames.append(img.resize((W * 2, H * 2), Image.NEAREST))
frames[0].save(out + '-candidate.gif', save_all=True, append_images=frames[1:], duration=100, loop=0, disposal=2)
KEY = [act - 1, act, act + 1, act + 3, act + 5, act + 8]
sheet = Image.new('RGBA', (W * 2 * 2 + 16, (H * 2 + 8) * 3), 'white')
for i, k in enumerate(KEY): sheet.paste(frames[min(k, n - 1)], ((i % 2) * (W * 2 + 16), (i // 2) * (H * 2 + 8)))
sheet.save(out + '-E-candidate.png'); print('wrote', out, n, (W, H), 'R', round(R))
