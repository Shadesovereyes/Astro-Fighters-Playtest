"""Shockwave path preview: the E clip with the shockwave-tile eruption played on 3 floor tiles ahead in turn (tile i
starts at clip frame 6 + 2*(i-1)); hex-like faint floor ellipses mark the tiles. usage: pathprev.py <animDir> <out>"""
import sys, os, glob, json
from PIL import Image, ImageDraw
anim, out = sys.argv[1:3]; st = 'kanaboShockwave'
s = json.load(open(os.path.join(anim, st + '.json'))); n = s['frames']; row = s['directions'].index('E')
tile = Image.open(os.path.join(anim, st, 'shockwave-tile.png')).convert('RGBA'); TN = tile.width // 64
STEP, X0 = 44, 40   # tile spacing, first tile centre ahead of the fighter's cell centre
starts = [6, 8, 10]; total = max(n, starts[-1] + TN) + 3
W, H = 64 + X0 + STEP * 2 + 48, 96
def body(k, x):
    c = Image.new('RGBA', (W + 64, H + 64), (0, 0, 0, 0))
    def Wp(depth):
        for p in glob.glob(os.path.join(anim, st, f'main-kanabo-{depth}.png')):
            c.alpha_composite(Image.open(p).convert('RGBA').crop((k * 128, row * 128, k * 128 + 128, row * 128 + 128)), (x, 0))
    def L(name):
        p = os.path.join(anim, st, name + '.png')
        if os.path.exists(p): c.alpha_composite(Image.open(p).convert('RGBA').crop((k * 64, row * 64, k * 64 + 64, row * 64 + 64)), (x + 32, 32))
    Wp('behind')
    for l in ('far-arm', 'body', 'male-gi'): L(l)
    Wp('front')
    for l in ('fade-hair', 'brown-eyes', 'arms'): L(l)
    Wp('top'); Wp('trail'); L('fx')
    return c
frames = []
for t in range(total):
    k = min(t, n - 1); rx = sum(r[0] for r in s['rootMotion']['E'][:k + 1])
    f = Image.new('RGBA', (W + 64, H + 64), (0xc8, 0xcd, 0xd7, 255)); d = ImageDraw.Draw(f)
    for i in range(3):
        cx = 32 + 32 + X0 + STEP * i; d.ellipse((cx - 20, 32 + 60 - 4, cx + 20, 32 + 60 + 6), outline=(0xb0, 0xb6, 0xc2, 255))
    f.alpha_composite(body(k, rx))
    for i, s0 in enumerate(starts):
        j = t - s0
        if 0 <= j < TN: f.alpha_composite(tile.crop((j * 64, 0, j * 64 + 64, 64)), (32 + X0 + STEP * i, 32 + 63 - 60 - 0))
    frames.append(f.crop((16, 16, W + 48, H + 32)).resize(((W + 32) * 3, (H + 16) * 3), Image.NEAREST))
frames[0].save(out + '-candidate.gif', save_all=True, append_images=frames[1:], duration=100, loop=0, disposal=2)
G = 4; sheet = Image.new('RGBA', (frames[0].width, (frames[0].height + G) * total - G), 'white')
for i, fr in enumerate(frames): sheet.paste(fr, (0, i * (fr.height + G)))
sheet.save(out + '-E-candidate.png'); print('wrote', out, total)
