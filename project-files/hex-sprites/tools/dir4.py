"""Four-facing preview: one rendered state in S, E, N, W side by side (gi, fade hair, brown eyes, fx layers), rootMotion
applied per facing, 4x nearest; writes <out>-SENW-candidate.png (all frames, one row per facing) and <out>-candidate.gif.
usage: dir4.py <animDir> <state> <out> [--then state:frames:repeats]"""
import json, sys, os
from PIL import Image
anim, st, out = sys.argv[1:4]
LAY = ['far-arm', 'body', 'male-gi', 'fade-hair', 'brown-eyes', 'arms', 'fx', 'impact-fx']
s = json.load(open(os.path.join(anim, st + '.json'))); n = s['frames']; C = 72
cols = []
for d in ('S', 'E', 'N', 'W'):
    row = s['directions'].index(d); rm = s['rootMotion'][d]; x = y = 0; seq = []
    for k in range(n):
        x += rm[k][0]; y += rm[k][1]
        c = Image.new('RGBA', (C, C), (0xc8, 0xcd, 0xd7, 255))
        for l in LAY:
            p = os.path.join(anim, st, l + '.png')
            if os.path.exists(p): c.alpha_composite(Image.open(p).convert('RGBA').crop((k * 64, row * 64, k * 64 + 64, row * 64 + 64)), (4 + x, 4 + y))
        seq.append(c.resize((C * 4, C * 4), Image.NEAREST))
    cols.append(seq)
G = 5
frames = []
for k in range(n):
    f = Image.new('RGBA', (4 * C * 4 + 3 * G, C * 4), 'white')
    for i in range(4): f.paste(cols[i][k], (i * (C * 4 + G), 0))
    frames.append(f)
sheet = Image.new('RGBA', (n * (C * 4 + G) - G, 4 * (C * 4 + G) - G), 'white')
for i in range(4):
    for k in range(n): sheet.paste(cols[i][k], (k * (C * 4 + G), i * (C * 4 + G)))
sheet.save(out + '-SENW-candidate.png')
frames[0].save(out + '-candidate.gif', save_all=True, append_images=frames[1:] + [frames[-1]] * 4, duration=int(1000 / s.get('fps', 12)), loop=0, disposal=2)
print('wrote', out)
