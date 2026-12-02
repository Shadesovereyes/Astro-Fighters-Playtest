"""Weapon state preview: one facing of a rendered state with one weapon item's layers in depth order
(behind, body, clothing, front, arms, aboveArm/top), 4x nearest. usage: wpreview.py <animDir> <state> <item> <dir> <frames> <out>"""
import sys, os, glob, json
from PIL import Image
anim, st, item, d, ks, out = sys.argv[1:7]
s = json.load(open(os.path.join(anim, st + '.json'))); row = s['directions'].index(d); ks = [int(k) for k in ks.split(',')]
def lay(name, k, big=False):
    p = os.path.join(anim, st, name + '.png')
    if not os.path.exists(p): return None
    F = 128 if big else 64
    return Image.open(p).convert('RGBA').crop((k * F, row * F, k * F + F, row * F + F))
cells = []
for k in ks:
    c = Image.new('RGBA', (128, 128), (0xc8, 0xcd, 0xd7, 255))
    def W(depth):
        for p in sorted(glob.glob(os.path.join(anim, st, f'main-{item}-{depth}.png'))):
            c.alpha_composite(Image.open(p).convert('RGBA').crop((k * 128, row * 128, k * 128 + 128, row * 128 + 128)))
    W('behind'); W('trailBehind')
    for l in ('far-arm', 'body', 'male-gi'):
        x = lay(l, k)
        if x: c.alpha_composite(x, (32, 32))
    W('front')
    for l in ('fade-hair', 'brown-eyes', 'arms'):
        x = lay(l, k)
        if x: c.alpha_composite(x, (32, 32))
    W('aboveArm'); W('top'); W('trail')
    cells.append(c.crop((16, 16, 112, 112)).resize((384, 384), Image.NEAREST))
o = Image.new('RGBA', (len(cells) * 389 - 5, 384), 'white')
for i, c in enumerate(cells): o.paste(c, (i * 389, 0))
o.save(out); print('wrote', out)
