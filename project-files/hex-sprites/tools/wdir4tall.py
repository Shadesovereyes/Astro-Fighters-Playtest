"""Four-facing weapon preview: rendered state with one weapon item's layers in depth order, S/E/N/W rows, 4x.
usage: wdir4.py <animDir> <state> <item> <out> [--dirs SENW|EW] [--then state:frames]"""
import sys, os, glob, json
from PIL import Image
anim, st, item, out = sys.argv[1:5]
dirs = 'SENW'
if '--dirs' in sys.argv: dirs = sys.argv[sys.argv.index('--dirs') + 1]
s = json.load(open(os.path.join(anim, st + '.json'))); n = s['frames']
C = 96
def cell(state, d, k, x=0, y=0):
    sp = json.load(open(os.path.join(anim, state + '.json'))); row = sp['directions'].index(d)
    c = Image.new('RGBA', (128, 128), (0xc8, 0xcd, 0xd7, 255))
    def W(depth):
        for p in sorted(glob.glob(os.path.join(anim, state, f'main-{item}-{depth}.png'))):
            c.alpha_composite(Image.open(p).convert('RGBA').crop((k * 128, row * 128, k * 128 + 128, row * 128 + 128)), (x, y))
    def L(name):
        p = os.path.join(anim, state, name + '.png')
        if os.path.exists(p): c.alpha_composite(Image.open(p).convert('RGBA').crop((k * 64, row * 64, k * 64 + 64, row * 64 + 64)), (32 + x, 32 + y))
    W('behind'); W('trailBehind')
    for l in ('far-arm', 'body', 'male-gi'): L(l)
    W('front')
    for l in ('fade-hair', 'brown-eyes', 'arms'): L(l)
    W('aboveArm'); W('top'); W('trail')
    for l in ('fx', 'impact-fx'): L(l)
    return c.crop((16, 4, 112, 112)).resize((C * 4, 108 * 4), Image.NEAREST)
rows = []
for d in dirs:
    rm = s['rootMotion'][d]; x = y = 0; seq = []
    for k in range(n):
        x += rm[k][0]; y += rm[k][1]; seq.append(cell(st, d, k, x, y))
    rows.append(seq)
G = 5; W4 = C * 4; H4 = 108 * 4
sheet = Image.new('RGBA', (n * (W4 + G) - G, len(dirs) * (H4 + G) - G), 'white')
for i, seq in enumerate(rows):
    for k, im in enumerate(seq): sheet.paste(im, (k * (W4 + G), i * (H4 + G)))
sheet.save(out + '-' + dirs + '-candidate.png')
frames = []
for k in range(n):
    f = Image.new('RGBA', (len(dirs) * (W4 + G) - G, H4), 'white')
    for i in range(len(dirs)): f.paste(rows[i][k], (i * (W4 + G), 0))
    frames.append(f.resize((f.width // 2, f.height // 2), Image.NEAREST))
hold = [frames[-1]] * 4
frames[0].save(out + '-candidate.gif', save_all=True, append_images=frames[1:] + hold, duration=int(1000 / s.get('fps', 12)), loop=0, disposal=2)
print('wrote', out)
